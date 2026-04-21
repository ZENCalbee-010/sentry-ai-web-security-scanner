"""
SENTRY — Security Headers Scanner (ตัวตรวจสอบ HTTP Headers)
=============================================================
ตรวจสอบ security headers ที่จำเป็นใน HTTP response
- FAIL  : ขาด header สำคัญอย่างน้อย 1 ตัว
- PASS  : มีครบทุก header ที่กำหนด

น้ำหนักคะแนน: FAIL = +20 คะแนน
"""

import requests

# รายชื่อ headers ที่ควรมีในทุกเว็บไซต์
REQUIRED_HEADERS = [
    "x-frame-options",           # ป้องกัน Clickjacking
    "x-xss-protection",          # ป้องกัน XSS ใน browser เก่า
    "strict-transport-security", # บังคับใช้ HTTPS (HSTS)
]


def scan_headers(url: str) -> dict:
    """
    ตรวจสอบ security headers ใน HTTP response

    Args:
        url: URL ที่ต้องการตรวจสอบ

    Returns:
        dict: {"status": ..., "detail": ...}
    """
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "Sentry/3.0"})

        # แปลง headers เป็น lowercase เพื่อเปรียบเทียบ
        h = {k.lower(): v for k, v in r.headers.items()}

        # หา headers ที่ขาดหายไป
        missing = [hdr for hdr in REQUIRED_HEADERS if hdr not in h]

        if missing:
            return {
                "status": "FAIL",
                "detail": f"ขาด header: {', '.join(missing)}"
            }

        return {
            "status": "PASS",
            "detail": "มี security headers ครบถ้วน"
        }

    except Exception as e:
        return {"status": "FAIL", "detail": f"ดึง headers ไม่ได้: {str(e)[:60]}"}
