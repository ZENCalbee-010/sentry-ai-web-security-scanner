# ═══════════════════════════════════════════
# SENTRY — Dockerfile (Backend)
# ═══════════════════════════════════════════
# สร้าง Docker image สำหรับ FastAPI + AI model

# ── Base Image ──────────────────────────────
# ใช้ Python 3.11-slim เพื่อขนาด image ที่เล็กสุด
FROM python:3.11-slim

# ── Working Directory ───────────────────────
# กำหนดโฟลเดอร์ทำงานภายใน container
WORKDIR /app

# ── Setup Environment ───────────────────────
# ติดตั้ง curl สำหรับ Docker Compose healthcheck
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# ── Install Dependencies ────────────────────
# คัดลอก requirements ก่อน source code
# เพื่อใช้ Docker layer cache (ติดตั้งใหม่เฉพาะเมื่อ requirements เปลี่ยน)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Copy Source Code ────────────────────────
# นำเข้า datasets และ models เพื่อให้สามารถใช้งานแบบ standalone ได้
COPY datasets ./datasets
COPY models ./models
COPY backend/app ./app

# กำหนด Path ให้ระบบใน Docker ทราบว่า root directory คือ /app
ENV SENTRY_BASE_DIR=/app

# ── Start Command ───────────────────────────
# รัน FastAPI ด้วย uvicorn
# --host 0.0.0.0 = รับ connection จากทุก IP (ไม่ใช่แค่ localhost)
# --port 8000   = port ที่ใช้งาน
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
