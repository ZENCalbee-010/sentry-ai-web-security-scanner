"""
SENTRY — TLS/HTTPS Scanner (ตัวตรวจสอบ TLS)
=============================================
ตรวจสอบว่าเว็บไซต์ใช้ HTTPS หรือไม่
- FAIL  : ใช้ HTTP (ไม่มีการเข้ารหัส)
- PASS  : ใช้ HTTPS และเชื่อมต่อได้สำเร็จ

น้ำหนักคะแนน: FAIL = +30 คะแนน (ร้ายแรงที่สุด)
"""

import requests
from urllib.parse import urlparse


def scan_tls(url: str) -> dict:
    """
    ตรวจสอบการใช้งาน TLS/HTTPS

    Args:
        url: URL ที่ต้องการตรวจสอบ

    Returns:
        dict: {"status": "PASS"/"FAIL", "detail": "รายละเอียด"}
    """
    parsed = urlparse(url)

    # ตรวจว่าเป็น HTTPS หรือไม่
    if parsed.scheme != "https":
        return {
            "status": "FAIL",
            "detail": "เว็บไซต์ไม่ได้ใช้ HTTPS — ข้อมูลส่งโดยไม่มีการเข้ารหัส"
        }

    # ลองเชื่อมต่อจริงเพื่อยืนยัน TLS certificate
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "Sentry/3.0"})
        return {
            "status": "PASS",
            "detail": f"HTTPS เชื่อมต่อสำเร็จ (HTTP {r.status_code})"
        }
    except requests.exceptions.SSLError:
        # certificate มีปัญหา เช่น หมดอายุ หรือ self-signed → FAIL (security issue)
        return {"status": "FAIL", "detail": "SSL Certificate มีปัญหา"}
    except requests.exceptions.ConnectionError as e:
        # เชื่อมต่อไม่ได้ (DNS ล้มเหลว, port ปิด) → WARNING ไม่ใช่ FAIL
        # (ไม่ใช่ปัญหา TLS จริง ไม่ควรเพิ่ม +30 คะแนน)
        return {"status": "WARNING", "detail": f"เชื่อมต่อไม่ได้: {str(e)[:60]}"}
    except Exception as e:
        return {"status": "WARNING", "detail": f"ตรวจ TLS ไม่ได้: {str(e)[:60]}"}
