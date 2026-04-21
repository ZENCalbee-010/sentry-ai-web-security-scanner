"""
SENTRY — Scan Routes (เส้นทาง API สำหรับสแกน)
===============================================
กำหนด endpoint ของระบบสแกน

Endpoints:
    GET /api/scan?url=https://example.com
        → รับ URL แล้วสแกนและคืนผลลัพธ์ครบถ้วน

ตัวอย่างการเรียก:
    curl "http://localhost:8000/api/scan?url=https://example.com"

Security:
    - ตรวจสอบ SSRF: block private/internal IP addresses
    - ตรวจสอบ URL scheme: ต้องเป็น http:// หรือ https:// เท่านั้น
"""

import ipaddress
import socket
from urllib.parse import urlparse

from fastapi import APIRouter, Query, HTTPException
from app.orchestrator import run_scan
from app.schemas.scan_result import ScanResponse

# สร้าง router instance
router = APIRouter()

# ── SSRF Protection: รายการ IP ranges ที่ห้ามเข้าถึง ──────────────────────
_BLOCKED_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),        # Private Class A
    ipaddress.ip_network("172.16.0.0/12"),      # Private Class B
    ipaddress.ip_network("192.168.0.0/16"),     # Private Class C
    ipaddress.ip_network("127.0.0.0/8"),        # Loopback
    ipaddress.ip_network("169.254.0.0/16"),     # Link-local
    ipaddress.ip_network("0.0.0.0/8"),          # This network
    ipaddress.ip_network("::1/128"),            # IPv6 loopback
    ipaddress.ip_network("fc00::/7"),           # IPv6 unique local
]

_BLOCKED_HOSTNAMES = {"localhost", "metadata.google.internal"}


def _is_ssrf_target(url: str) -> bool:
    """
    ตรวจสอบว่า URL ชี้ไปยัง internal / private address หรือไม่

    ป้องกัน SSRF (Server-Side Request Forgery) โดย:
    1. Block hostnames ที่รู้จัก (localhost, metadata server)
    2. Resolve hostname → IP แล้วตรวจ private ranges

    Returns:
        True  = URL อันตราย (ควร reject)
        False = URL ผ่านการตรวจสอบ
    """
    try:
        parsed = urlparse(url)
        host = (parsed.hostname or "").lower()

        if not host:
            return True  # ไม่มี host → อันตราย

        # Block hostnames ที่รู้จัก
        if host in _BLOCKED_HOSTNAMES:
            return True

        # Resolve hostname → IP address
        try:
            resolved_ip = socket.gethostbyname(host)
            ip = ipaddress.ip_address(resolved_ip)
        except (socket.gaierror, ValueError):
            # ถ้า resolve ไม่ได้ ให้ผ่าน (scanner จะ handle error เอง)
            return False

        # ตรวจ IP กับ blocked networks
        return any(ip in net for net in _BLOCKED_NETWORKS)

    except Exception:
        return False  # กรณี edge case ให้ผ่าน


@router.get(
    "/scan",
    response_model=ScanResponse,
    summary="สแกนความปลอดภัยของเว็บไซต์",
    description="รับ URL แล้วรัน scanner 9 ตัว + AI model และคืนผลลัพธ์พร้อม risk score"
)
def scan_endpoint(
    url: str = Query(..., description="URL ที่ต้องการสแกน เช่น https://example.com")
):
    """
    Endpoint หลักสำหรับสแกนเว็บไซต์

    Args:
        url: URL เป้าหมาย (ต้องขึ้นต้นด้วย http:// หรือ https://)

    Returns:
        ScanResponse: ผลการสแกนครบถ้วนพร้อม risk score และ ML prediction

    Raises:
        HTTPException 400: ถ้า URL ไม่ถูกต้องหรือชี้ไป internal address
    """
    # ── ตรวจสอบ URL scheme ──────────────────────────────────────────────────
    if not url.startswith(("http://", "https://")):
        raise HTTPException(
            status_code=400,
            detail="URL ไม่ถูกต้อง — ต้องขึ้นต้นด้วย http:// หรือ https://"
        )

    # ── SSRF Protection ─────────────────────────────────────────────────────
    if _is_ssrf_target(url):
        raise HTTPException(
            status_code=400,
            detail="URL ไม่ได้รับอนุญาต — ไม่สามารถสแกน internal/private addresses ได้"
        )

    # ── ส่งต่อไป orchestrator ────────────────────────────────────────────────
    return run_scan(url)
