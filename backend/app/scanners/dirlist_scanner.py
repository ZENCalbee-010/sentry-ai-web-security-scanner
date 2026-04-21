"""
SENTRY — Directory Listing Scanner (ตัวตรวจสอบ Directory Listing)
==================================================================
ตรวจสอบว่า web server เปิด directory listing หรือไม่
- FAIL    : พบหน้า index of / directory listing
- PASS    : ไม่พบ directory listing

น้ำหนักคะแนน: FAIL = +15 คะแนน

ความเสี่ยง: ผู้โจมตีสามารถดูชื่อไฟล์ทั้งหมดใน directory
ทำให้รู้โครงสร้างของ server และหาไฟล์สำคัญได้ง่ายขึ้น
"""

import requests

# รายชื่อ path ที่นิยมเปิด directory listing ไว้โดยไม่ตั้งใจ
# หมายเหตุ: จำกัดไว้ 4 paths เพื่อลด worst-case time (4 × 3s = 12s)
PROBE_PATHS = [
    "/uploads/",
    "/files/",
    "/backup/",
    "/static/",
]


def scan_dirlist(url: str) -> dict:
    """
    ทดสอบ path ต่าง ๆ เพื่อหา directory listing

    วิธีตรวจ: มองหาคำ "Index of" หรือ "Directory listing"
    ใน HTML response ซึ่งเป็นสัญญาณของ Apache/Nginx directory listing

    timeout: 3s ต่อ path (worst-case 12s รวม)
    """
    base = url.rstrip("/")

    for path in PROBE_PATHS:
        try:
            r = requests.get(
                base + path,
                timeout=3,   # ลดจาก 5s เป็น 3s เพื่อลด latency
                headers={"User-Agent": "Sentry/3.0"}
            )
            content = r.text.lower()

            # ตรวจหาสัญญาณของ directory listing
            if "index of" in content or "directory listing" in content:
                return {
                    "status": "FAIL",
                    "detail": f"พบ directory listing ที่ path: {path}"
                }

        except Exception:
            # ถ้า path ไม่มีอยู่หรือ error ข้ามไป path ถัดไป
            continue

    return {
        "status": "PASS",
        "detail": "ไม่พบ directory listing"
    }
