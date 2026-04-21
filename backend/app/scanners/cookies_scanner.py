"""
SENTRY — Cookie Policy Scanner (ตัวตรวจสอบ Cookie)
====================================================
ตรวจสอบ attribute ของ cookie ว่าปลอดภัยหรือไม่
- FAIL    : ขาด Secure หรือ HttpOnly
- WARNING : ขาดแค่ SameSite
- PASS    : มีครบทุก attribute

น้ำหนักคะแนน: FAIL = +20, WARNING = +10
"""

import requests


def _has_httponly(cookie) -> bool:
    """
    ตรวจว่า cookie มี HttpOnly flag หรือไม่
    ใช้ cookie._rest dict ซึ่งเก็บ non-standard attributes เช่น HttpOnly, SameSite
    (เชื่อถือได้กว่าการ str(cookie) ที่ขึ้นกับ format ของ library)
    """
    rest = getattr(cookie, "_rest", {}) or {}
    # บาง server ส่งเป็น "HttpOnly" หรือ "httponly"
    return any(k.lower() == "httponly" for k in rest)


def _has_samesite(cookie) -> bool:
    """ตรวจว่า cookie มี SameSite attribute หรือไม่"""
    rest = getattr(cookie, "_rest", {}) or {}
    return any(k.lower() == "samesite" for k in rest)


def scan_cookies(url: str) -> dict:
    """
    ตรวจสอบ cookie attributes ใน response

    Attributes ที่ตรวจสอบ:
    - Secure   : cookie ส่งได้เฉพาะ HTTPS
    - HttpOnly : JavaScript ไม่สามารถอ่าน cookie ได้ (ป้องกัน XSS)
    - SameSite : ป้องกัน CSRF โดยจำกัดการส่ง cookie ข้าม origin
    """
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "Sentry/3.0"})

        issues   = []  # ปัญหาร้ายแรง (FAIL)
        warnings = []  # ปัญหาเล็กน้อย (WARNING)

        for cookie in r.cookies:
            # ตรวจ Secure flag (attribute มาตรฐานใน requests library)
            if not cookie.secure:
                issues.append(f"{cookie.name}: ขาด Secure flag")

            # ตรวจ HttpOnly flag ผ่าน _rest dict (เชื่อถือได้)
            if not _has_httponly(cookie):
                issues.append(f"{cookie.name}: ขาด HttpOnly flag")

            # ตรวจ SameSite attribute ผ่าน _rest dict
            if not _has_samesite(cookie):
                warnings.append(f"{cookie.name}: ขาด SameSite attribute")

        # มีปัญหาร้ายแรง → FAIL
        if issues:
            return {"status": "FAIL", "detail": "; ".join(issues[:3])}

        # มีแค่คำเตือน → WARNING
        if warnings:
            return {"status": "WARNING", "detail": "; ".join(warnings[:3])}

        return {"status": "PASS", "detail": "Cookie attributes ปลอดภัยครบถ้วน"}

    except Exception as e:
        return {"status": "WARNING", "detail": f"ตรวจ cookie ไม่ได้: {str(e)[:60]}"}

