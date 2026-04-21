# ═══════════════════════════════════════════
# SENTRY v1.0 — Python Dependencies
# ═══════════════════════════════════════════
# วิธีติดตั้ง:
#   pip install -r requirements.txt

# ── Web Framework ──────────────────────────
fastapi==0.111.0            # framework หลักสำหรับสร้าง REST API
uvicorn[standard]==0.29.0   # ASGI server สำหรับรัน FastAPI
pydantic==2.7.1             # validation และ type checking ข้อมูล
pydantic-settings==2.2.1    # จัดการ config จากไฟล์ .env

# ── HTTP Client ────────────────────────────
requests==2.31.0            # ส่ง HTTP request ไปยัง URL เป้าหมาย

# ── Machine Learning ───────────────────────
scikit-learn==1.4.2         # Random Forest Classifier หลัก
numpy==1.26.4               # จัดการ array สำหรับ ML pipeline

# ── Utilities ──────────────────────────────
python-multipart==0.0.9     # รองรับ multipart form data

# ── Testing ────────────────────────────────
pytest==8.2.0               # framework สำหรับเขียนและรัน unit test
httpx==0.27.0               # HTTP client สำหรับทดสอบ FastAPI endpoints
