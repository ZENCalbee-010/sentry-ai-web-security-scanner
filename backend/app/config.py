"""
SENTRY — ไฟล์ตั้งค่าระบบ (Configuration)
==========================================
รวมค่าคงที่และการตั้งค่าต่าง ๆ ของระบบ
สามารถเปลี่ยนค่าได้ผ่านไฟล์ .env
"""

import os
from pydantic_settings import BaseSettings
from pathlib import Path

# กำหนด root directory ของโปรเจกต์
BASE_DIR_ENV = os.getenv("SENTRY_BASE_DIR")
BASE_DIR = Path(BASE_DIR_ENV) if BASE_DIR_ENV else Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    # ชื่อและเวอร์ชันของแอป
    APP_NAME: str = "SENTRY Security Scanner"
    APP_VERSION: str = "1.0.0"

    # origins ที่อนุญาตให้เรียก API ได้ (CORS)
    ALLOWED_ORIGINS: list = ["*"]

    # timeout สำหรับแต่ละ scanner (วินาที)
    SCAN_TIMEOUT: int = 5

    # จำนวน redirect สูงสุดที่ติดตาม
    MAX_REDIRECTS: int = 10

    # พาธของไฟล์ ML model ที่ train แล้ว
    MODEL_PATH: Path = BASE_DIR / "models" / "random_forest.pkl"

    # พาธของ dataset สำหรับ train model
    DATASET_PATH: Path = BASE_DIR / "datasets" / "training_data.csv"

    class Config:
        # โหลดค่าจากไฟล์ .env ถ้ามี
        env_file = ".env"


# สร้าง instance เดียวเพื่อใช้ทั้งระบบ
settings = Settings()
