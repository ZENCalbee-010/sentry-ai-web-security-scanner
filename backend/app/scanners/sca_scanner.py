"""
SENTRY — SCA Scanner (ตัวตรวจสอบ Vulnerable Dependencies)
===========================================================
SCA = Software Composition Analysis
ตรวจจับ vulnerable library versions จาก HTTP response ของเว็บเป้าหมาย
(Passive SCA — ไม่ต้องเข้าถึง source code ของเป้าหมาย)

สิ่งที่ตรวจสอบ:
  Client-side libraries (จาก HTML source):
    - jQuery < 3.0.0    → CVE-2015-9251, CVE-2019-11358 (XSS, prototype pollution)
    - Bootstrap < 4.0.0 → CVE-2016-10735 (XSS via data-target)
    - AngularJS 1.x     → End of Life ตั้งแต่ 31 Dec 2021
    - Moment.js         → Deprecated (ReDoS CVE-2022-24785)

  Server-side software (จาก HTTP response headers):
    - PHP < 7.4         → หมดอายุ support (จาก X-Powered-By header)
    - Apache < 2.4      → จาก Server header
    - nginx < 1.18      → จาก Server header

น้ำหนักคะแนน: แต่ละช่องโหว่ที่พบ = +2 คะแนน (สูงสุด 4 ช่องโหว่)
"""

import re
import requests


# ─── Pattern สำหรับตรวจ JavaScript libraries ใน HTML ────────────────────────

# ตัวอย่าง patterns ที่ตรวจจับ:
# <script src="jquery-1.12.4.min.js">
# jquery/1.11.3/jquery.min.js
# jQuery v2.2.4
JS_PATTERNS = [
    {
        "name": "jQuery",
        "pattern": re.compile(
            r'jquery[/-](\d+)\.(\d+)\.?\d*', re.IGNORECASE
        ),
        "check": lambda major, minor: int(major) < 3,
        "cve": "CVE-2019-11358 (XSS/Prototype Pollution)",
    },
    {
        "name": "Bootstrap",
        "pattern": re.compile(
            r'bootstrap[/-](\d+)\.(\d+)\.?\d*', re.IGNORECASE
        ),
        "check": lambda major, minor: int(major) < 4,
        "cve": "CVE-2016-10735 (XSS)",
    },
    {
        "name": "AngularJS",
        "pattern": re.compile(
            r'angular(?:js)?[/-](\d+)\.(\d+)\.?\d*', re.IGNORECASE
        ),
        "check": lambda major, minor: int(major) == 1,
        "cve": "End of Life (ธ.ค. 2021)",
    },
    {
        "name": "Moment.js",
        "pattern": re.compile(
            # ต้องมี quote, slash, หรือ space นำหน้าเพื่อ match src/path จริงเท่านั้น
            # ป้องกัน false positive จาก text ที่มีคำว่า "moment" ทั่วไป
            r"""(?:['"/\s])moment(?:\.min)?\.js""", re.IGNORECASE
        ),
        "check": lambda major, minor: True,   # ทุก version ถือว่า deprecated
        "cve": "CVE-2022-24785 (ReDoS) — Moment.js is officially deprecated",
    },
]

# ─── Pattern สำหรับตรวจ Server-side software จาก Headers ──────────────────

HEADER_PATTERNS = [
    {
        "header": "x-powered-by",
        "name": "PHP",
        "pattern": re.compile(r'PHP/(\d+)\.(\d+)', re.IGNORECASE),
        # PHP < 7.4 ถือว่าหมดอายุ support
        "check": lambda major, minor: int(major) < 7 or (int(major) == 7 and int(minor) < 4),
        "cve": "PHP version เก่า (หมดอายุ security support)",
    },
    {
        "header": "server",
        "name": "Apache",
        "pattern": re.compile(r'Apache/(\d+)\.(\d+)', re.IGNORECASE),
        # Apache < 2.4 ถือว่าเก่า
        "check": lambda major, minor: int(major) < 2 or (int(major) == 2 and int(minor) < 4),
        "cve": "Apache version เก่า (หมดอายุ security support)",
    },
    {
        "header": "server",
        "name": "nginx",
        "pattern": re.compile(r'nginx/(\d+)\.(\d+)', re.IGNORECASE),
        # nginx < 1.18 ถือว่าเก่า (รวม 0.x ที่เก่ามาก)
        "check": lambda major, minor: int(major) < 1 or (int(major) == 1 and int(minor) < 18),
        "cve": "nginx version เก่า (หมดอายุ security support)",
    },
]

# จำนวนช่องโหว่สูงสุดที่รายงาน (ตาม schema ที่กำหนดไว้)
MAX_VULN_COUNT = 4


def scan_sca(url: str) -> dict:
    """
    ตรวจจับ vulnerable libraries และ server software จาก HTTP response

    Args:
        url: URL ของเว็บที่ต้องการสแกน

    Returns:
        dict: {
            "vuln_count": int (0-4),    — จำนวนช่องโหว่ที่พบ
            "status":     str,           — "PASS" / "FAIL" / "WARNING"
            "detail":     str            — รายละเอียด
        }
    """
    try:
        r = requests.get(
            url,
            timeout=5,
            headers={"User-Agent": "Sentry/3.0"},
            allow_redirects=True,
        )
        html    = r.text.lower()           # HTML body (lowercase สำหรับ case-insensitive matching)
        headers = {k.lower(): v for k, v in r.headers.items()}  # HTTP headers

        found = []   # รายชื่อช่องโหว่ที่พบ

        # ── ตรวจ JavaScript libraries ใน HTML ──────────────────────────────
        for lib in JS_PATTERNS:
            match = lib["pattern"].search(html)
            if match:
                groups = match.groups()
                # Moment.js ไม่มี version number → ถือว่า vulnerable ทันที
                if len(groups) >= 2:
                    major, minor = groups[0], groups[1]
                else:
                    major, minor = "1", "0"

                if lib["check"](major, minor):
                    found.append(f"{lib['name']} ({lib['cve']})")

            # จำกัดสูงสุด MAX_VULN_COUNT
            if len(found) >= MAX_VULN_COUNT:
                break

        # ── ตรวจ Server-side software จาก Headers ──────────────────────────
        if len(found) < MAX_VULN_COUNT:
            for srv in HEADER_PATTERNS:
                header_val = headers.get(srv["header"], "")
                match = srv["pattern"].search(header_val)
                if match:
                    major, minor = match.group(1), match.group(2)
                    if srv["check"](major, minor):
                        found.append(f"{srv['name']} ({srv['cve']})")

                if len(found) >= MAX_VULN_COUNT:
                    break

        # ── สรุปผล ───────────────────────────────────────────────────────────
        count = min(len(found), MAX_VULN_COUNT)

        if count == 0:
            return {
                "vuln_count": 0,
                "status":     "PASS",
                "detail":     "ไม่พบ vulnerable libraries หรือ outdated server software",
            }

        level  = "FAIL" if count >= 2 else "WARNING"
        detail = f"พบ {count} ช่องโหว่: " + " | ".join(found[:MAX_VULN_COUNT])
        return {
            "vuln_count": count,
            "status":     level,
            "detail":     detail,
        }

    except Exception as e:
        return {
            "vuln_count": 0,
            "status":     "WARNING",
            "detail":     f"ตรวจ SCA ไม่ได้: {str(e)[:80]}",
        }
