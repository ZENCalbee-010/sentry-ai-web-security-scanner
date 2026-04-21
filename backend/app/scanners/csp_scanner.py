"""
SENTRY — Content Security Policy Scanner (ตัวตรวจสอบ CSP)
===========================================================
ตรวจสอบ Content-Security-Policy header
- FAIL    : ไม่มี CSP header เลย
- WARNING : มี CSP แต่มี directive อันตราย
- PASS    : มี CSP และ configure ถูกต้อง

น้ำหนักคะแนน: FAIL = +15 คะแนน

CSP ป้องกัน:
- XSS (Cross-Site Scripting)
- Data injection attacks
- Clickjacking (ร่วมกับ X-Frame-Options)
"""

import requests


def scan_csp(url: str) -> dict:
    """
    ตรวจสอบ Content-Security-Policy header

    Directives อันตรายที่ตรวจสอบ:
    - 'unsafe-inline' : อนุญาต inline script/style (เสี่ยง XSS)
    - 'unsafe-eval'   : อนุญาต eval() (เสี่ยงมาก)
    """
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "Sentry/3.0"})

        # แปลง headers เป็น lowercase
        h = {k.lower(): v for k, v in r.headers.items()}

        # ตรวจว่ามี CSP header หรือไม่
        if "content-security-policy" not in h:
            return {
                "status": "FAIL",
                "detail": "ไม่มี Content-Security-Policy header"
            }

        csp = h["content-security-policy"]

        # ตรวจหา directive อันตราย
        dangerous = []
        if "'unsafe-inline'" in csp: dangerous.append("'unsafe-inline'")
        if "'unsafe-eval'"   in csp: dangerous.append("'unsafe-eval'")

        if dangerous:
            return {
                "status": "WARNING",
                "detail": f"CSP มี directive อันตราย: {', '.join(dangerous)}"
            }

        return {
            "status": "PASS",
            "detail": "มี Content-Security-Policy header ที่ปลอดภัย"
        }

    except Exception as e:
        return {"status": "FAIL", "detail": f"ดึง CSP header ไม่ได้: {str(e)[:60]}"}
