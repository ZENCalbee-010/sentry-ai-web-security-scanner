"""
SENTRY — Redirect Safety Scanner (ตัวตรวจสอบ Redirect)
========================================================
ตรวจสอบความปลอดภัยของการ redirect
- FAIL    : redirect ไป HTTP (ไม่ปลอดภัย) หรือ open redirect
- WARNING : ติดตาม redirect ไม่ได้
- PASS    : ไม่มี redirect หรือ redirect ปลอดภัย

น้ำหนักคะแนน: FAIL = +15 คะแนน

ความเสี่ยง:
- Open Redirect : ผู้โจมตีใช้ redirect หลอกให้ user ไปหน้า phishing
- HTTP Redirect : ข้อมูลไม่ถูกเข้ารหัสระหว่าง redirect
"""

import requests


def scan_redirects(url: str) -> dict:
    """
    ติดตาม redirect chain และตรวจสอบความปลอดภัย
    """
    try:
        # allow_redirects=True เพื่อติดตาม redirect chain ทั้งหมด
        r = requests.get(
            url, timeout=5,
            allow_redirects=True,
            headers={"User-Agent": "Sentry/3.0"}
        )

        # ตรวจแต่ละ redirect ใน chain
        for resp in r.history:
            loc = resp.headers.get("Location", "")

            # redirect ไป HTTP ถือว่าอันตราย
            if loc.startswith("http://"):
                return {
                    "status": "FAIL",
                    "detail": f"Redirect ไปยัง HTTP ที่ไม่ปลอดภัย: {loc[:60]}"
                }

            # open redirect: location ที่ไม่ใช่ path สัมพัทธ์และไม่ใช่ HTTPS
            if loc and not loc.startswith(("https://", "/")):
                return {
                    "status": "FAIL",
                    "detail": f"อาจเป็น Open Redirect: {loc[:60]}"
                }

        # มี redirect แต่ปลอดภัย
        if r.history:
            return {
                "status": "PASS",
                "detail": f"พบ {len(r.history)} redirect — ปลอดภัยทั้งหมด"
            }

        # ไม่มี redirect เลย
        return {"status": "PASS", "detail": "ไม่พบ redirect"}

    except Exception as e:
        return {"status": "WARNING", "detail": f"ติดตาม redirect ไม่ได้: {str(e)[:60]}"}
