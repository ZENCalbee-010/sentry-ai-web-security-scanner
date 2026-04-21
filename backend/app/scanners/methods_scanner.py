"""
SENTRY — HTTP Methods Scanner (ตัวตรวจสอบ HTTP Methods)
=========================================================
ตรวจสอบว่า server เปิด HTTP methods อันตรายหรือไม่
- FAIL    : มี PUT, DELETE, TRACE, CONNECT, PATCH เปิดอยู่
- WARNING : ดึงข้อมูลไม่ได้ ไม่แน่ใจผล
- PASS    : ไม่มี methods อันตราย

น้ำหนักคะแนน: FAIL = +25 คะแนน

อันตรายของแต่ละ method:
- PUT/DELETE : แก้ไข/ลบไฟล์บน server ได้
- TRACE      : เปิดเผย request headers (ใช้โจมตี XST)
- CONNECT    : สร้าง tunnel ผ่าน proxy
"""

import requests

# รายชื่อ HTTP methods ที่ถือว่าอันตราย
DANGEROUS = ["PUT", "DELETE", "TRACE", "CONNECT", "PATCH"]


def scan_methods(url: str) -> dict:
    """
    ส่ง OPTIONS request เพื่อดูว่า server รองรับ methods อะไรบ้าง
    """
    try:
        # ส่ง OPTIONS request — server จะตอบกลับด้วย Allow header
        r = requests.options(url, timeout=5, headers={"User-Agent": "Sentry/3.0"})

        # ดึง Allow header และแปลงเป็น uppercase
        allowed = r.headers.get("Allow", "").upper()

        # ตรวจว่ามี methods อันตรายหรือไม่
        found = [m for m in DANGEROUS if m in allowed]

        if found:
            return {
                "status": "FAIL",
                "detail": f"พบ methods อันตราย: {', '.join(found)}"
            }

        return {
            "status": "PASS",
            "detail": "ไม่พบ HTTP methods อันตราย"
        }

    except Exception:
        # ถ้าดึงไม่ได้ ถือว่า WARNING ไม่ใช่ FAIL
        return {"status": "WARNING", "detail": "ไม่สามารถตรวจ HTTP methods ได้"}
