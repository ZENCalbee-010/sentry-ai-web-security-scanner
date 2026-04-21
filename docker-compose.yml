# ═══════════════════════════════════════════
# SENTRY v1.0 — Docker Compose
# ═══════════════════════════════════════════
# วิธีรัน:
#   docker-compose up --build
#
# วิธีหยุด:
#   docker-compose down
#
# ดู logs:
#   docker-compose logs -f backend

version: "3.9"

services:

  # ── Backend: FastAPI + AI Model ────────────────────────────────────
  backend:
    build:
      context: .
      dockerfile: backend/Dockerfile
    container_name: sentry-backend
    ports:
      - "8000:8000"           # API เข้าถึงได้ที่ http://localhost:8000
    volumes:
      - ./datasets:/app/datasets   # dataset สำหรับ train model
      - ./models:/app/models       # เก็บ model.pkl ไว้นอก container
    environment:
      - PYTHONUNBUFFERED=1         # แสดง log ทันทีไม่มี buffer
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/"]
      interval: 30s
      timeout: 10s
      retries: 3

  # ── Frontend: Nginx Static Server ──────────────────────────────────
  frontend:
    image: nginx:alpine
    container_name: sentry-frontend
    ports:
      - "3000:80"             # UI เข้าถึงได้ที่ http://localhost:3000
    volumes:
      - ./frontend:/usr/share/nginx/html:ro   # read-only
    depends_on:
      - backend               # รอ backend พร้อมก่อน
    restart: unless-stopped
