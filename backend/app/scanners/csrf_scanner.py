"""
SENTRY — CSRF Protection Scanner (ตัวตรวจสอบ CSRF)
====================================================
ตรวจสอบการป้องกัน Cross-Site Request Forgery (CSRF)
- FAIL    : ไม่พบ CSRF token และไม่มี SameSite policy
- WARNING : พบบางส่วน แต่ไม่ครบ
- PASS    : มีการป้องกัน CSRF

น้ำหนักคะแนน: FAIL = +20 คะแนน

หมายเหตุ: การตรวจสอบนี้เป็น heuristic-based
   ตรวจสอบ 3 จุด: HTML source, response headers และ SameSite cookie
"""

import requests

# คำที่บ่งบอกว่ามี CSRF token ใน HTML
CSRF_TOKENS = [
    "csrf",
    "_token",
    "xsrf",
    "authenticity_token",
    "csrfmiddlewaretoken",  # Django
]

# HTTP response headers ที่บ่งบอกว่ามี CSRF protection (พบใน SPA/API)
CSRF_HEADERS = [
    "x-xsrf-token",       # Angular, Axios
    "x-csrf-token",       # Rails, Laravel
    "x-csrf",             # generic
    "x-request-token",    # custom implementations
]


def scan_csrf(url: str) -> dict:
    """
    ตรวจสอบ CSRF protection แบบ heuristic (3 วิธี):
    1. มองหา CSRF token ใน HTML source
    2. ตรวจ CSRF-related response headers (ครอบคลุม SPA/API frameworks)
    3. ตรวจ SameSite attribute บน cookie
    """
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "Sentry/3.0"})
        content = r.text.lower()
        resp_headers = {k.lower(): v for k, v in r.headers.items()}

        # 1. ตรวจว่ามี CSRF token ใน HTML หรือไม่
        has_token = any(token in content for token in CSRF_TOKENS)

        # 2. ตรวจ CSRF-related response headers (สำหรับ SPA/API)
        has_header = any(h in resp_headers for h in CSRF_HEADERS)

        # 3. ตรวจว่า cookie มี SameSite attribute หรือไม่
        has_samesite = "samesite" in str(r.cookies).lower()

        if has_token or has_header or has_samesite:
            protection = []
            if has_token:    protection.append("CSRF token ใน HTML")
            if has_header:   protection.append("CSRF response header")
            if has_samesite: protection.append("SameSite cookie")
            return {
                "status": "PASS",
                "detail": f"พบการป้องกัน CSRF: {', '.join(protection)}"
            }

        return {
            "status": "FAIL",
            "detail": "ไม่พบ CSRF token, CSRF header หรือ SameSite policy"
        }

    except Exception as e:
        return {"status": "WARNING", "detail": f"ตรวจ CSRF ไม่ได้: {str(e)[:60]}"}

