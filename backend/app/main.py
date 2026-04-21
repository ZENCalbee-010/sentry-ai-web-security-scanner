"""
SENTRY — AI Web Security Scanner
=====================================
ไฟล์หลักสำหรับเริ่มต้นระบบ FastAPI
- สร้าง app instance
- โหลด AI model ตอน startup
- ลงทะเบียน routes และ middleware
- Rate limiting: สูงสุด 30 requests/นาที ต่อ IP
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from collections import deque
import time
import threading
import uvicorn

from app.config import settings
from app.routes.scan_routes import router as scan_router
from app.ai.model import load_model


# ── Rate Limiter (In-Memory) ─────────────────────────────────────────────────
# เก็บ timestamp ของ request แต่ละ IP ใน sliding window 60 วินาที
RATE_LIMIT_REQUESTS = 30   # จำนวน request สูงสุดต่อนาที
RATE_LIMIT_WINDOW   = 60   # ขนาด window (วินาที)
_ip_request_log: dict[str, deque] = {}  # {ip: deque[timestamp]}
_rate_limit_lock = threading.Lock()    # Lock เพื่อป้องกัน race condition จาก ThreadPoolExecutor


def _is_rate_limited(ip: str) -> bool:
    """
    ตรวจสอบว่า IP นี้เกิน rate limit หรือไม่
    ใช้ sliding window: นับเฉพาะ request ที่ยังอยู่ใน 60 วินาทีล่าสุด
    """
    now = time.time()
    with _rate_limit_lock:  # Thread-safe access
        if ip not in _ip_request_log:
            _ip_request_log[ip] = deque()

        window = _ip_request_log[ip]

        # ลบ timestamp เก่าที่หลุดจาก window ออก
        while window and now - window[0] > RATE_LIMIT_WINDOW:
            window.popleft()

        # ตรวจว่าเกิน limit หรือไม่
        if len(window) >= RATE_LIMIT_REQUESTS:
            return True

        # บันทึก request ปัจจุบัน
        window.append(now)
        return False


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    จัดการ lifecycle ของ app
    - โหลด AI model ก่อน app พร้อมรับ request
    - ทำ cleanup เมื่อ app ปิด
    """
    print("[SENTRY] กำลังโหลด AI model...")
    load_model()  # โหลด Random Forest model จากไฟล์ .pkl
    print("[SENTRY] ระบบพร้อมใช้งานแล้ว ✓")
    yield
    print("[SENTRY] ปิดระบบ...")


# สร้าง FastAPI instance พร้อมข้อมูล metadata
app = FastAPI(
    title=settings.APP_NAME,
    description="ระบบสแกนความปลอดภัยเว็บไซต์ด้วย AI (Random Forest)",
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

# ── Rate Limit Middleware ────────────────────────────────────────────────────
@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    """
    Middleware ตรวจ rate limit ก่อนทุก request
    ใช้กับ /api/* เท่านั้น (ไม่ block health check)
    """
    if request.url.path.startswith("/api/"):
        client_ip = request.client.host if request.client else "unknown"
        if _is_rate_limited(client_ip):
            return JSONResponse(
                status_code=429,
                content={
                    "detail": f"Rate limit exceeded — สูงสุด {RATE_LIMIT_REQUESTS} requests/นาที"
                },
                headers={
                    # CORS headers จำเป็นเพื่อให้ browser อ่าน error นี้ได้
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Headers": "*",
                    # บอก client ว่าต้องรอก่อนลองใหม่
                    "Retry-After": str(RATE_LIMIT_WINDOW),
                }
            )
    return await call_next(request)


# ตั้งค่า CORS เพื่อให้ frontend เรียก API ได้จากทุก origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# ลงทะเบียน router สำหรับ endpoint /api/scan
app.include_router(scan_router, prefix="/api")


@app.get("/")
def health_check():
    """ตรวจสอบว่า API ทำงานปกติหรือไม่"""
    return {
        "status": "online",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


# รัน server โดยตรงถ้าเรียกไฟล์นี้
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

