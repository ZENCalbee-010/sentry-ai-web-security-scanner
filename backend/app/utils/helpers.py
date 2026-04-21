"""
SENTRY — Helper Functions (ฟังก์ชันช่วยเหลือทั่วไป)
=====================================================
รวม utility functions ที่ใช้ร่วมกันใน scanner หลาย ๆ ตัว
เพื่อลดการเขียนโค้ดซ้ำ (DRY — Don't Repeat Yourself)
"""

import requests
from urllib.parse import urlparse

# Header เริ่มต้นสำหรับทุก HTTP request
DEFAULT_HEADERS = {"User-Agent": "Sentry-Scanner/3.0"}


def safe_get(url: str, timeout: int = 5, allow_redirects: bool = True):
    """
    ส่ง HTTP GET request อย่างปลอดภัย

    จัดการ exception ทั้งหมด — คืน None แทนการ raise error
    เหมาะสำหรับกรณีที่ต้องการ optional response

    Args:
        url: URL ปลายทาง
        timeout: เวลารอสูงสุด (วินาที)
        allow_redirects: ติดตาม redirect หรือไม่

    Returns:
        Response object หรือ None ถ้าเกิด error
    """
    try:
        return requests.get(
            url,
            timeout=timeout,
            allow_redirects=allow_redirects,
            headers=DEFAULT_HEADERS,
        )
    except Exception:
        return None  # คืน None แทนการ raise error


def normalize_url(url: str) -> str:
    """
    ตรวจสอบและแก้ไข URL ให้มี scheme

    ถ้าไม่มี http/https นำหน้า จะเติม https:// ให้อัตโนมัติ

    Args:
        url: URL ที่อาจไม่มี scheme

    Returns:
        URL ที่มี scheme แล้ว และตัด trailing slash ออก
    """
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url.rstrip("/")


def get_response_headers(url: str) -> dict:
    """
    ดึง HTTP response headers และแปลงเป็น lowercase

    ทำให้เปรียบเทียบ header ได้โดยไม่ต้องสนใจ case
    เช่น "Content-Type" และ "content-type" เป็นอันเดียวกัน

    Returns:
        dict: headers ที่ key เป็น lowercase, หรือ {} ถ้าดึงไม่ได้
    """
    r = safe_get(url)
    if r is None:
        return {}
    return {k.lower(): v for k, v in r.headers.items()}


def is_valid_url(url: str) -> bool:
    """
    ตรวจสอบว่า URL ถูกต้องหรือไม่

    Args:
        url: URL ที่ต้องการตรวจสอบ

    Returns:
        bool: True ถ้า URL มี scheme และ domain ถูกต้อง
    """
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except Exception:
        return False
