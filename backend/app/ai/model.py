"""
SENTRY — Model Loader (ตัวโหลด AI Model)
==========================================
จัดการการโหลด Random Forest model แบบ Singleton
- โหลดครั้งเดียวตอน startup
- ใช้ซ้ำได้ทุก request โดยไม่ต้องโหลดใหม่
- ถ้าไม่มีไฟล์ .pkl จะ train ใหม่อัตโนมัติ
"""

import pickle
from sklearn.ensemble import RandomForestClassifier
from app.config import settings

# ตัวแปร global สำหรับเก็บ model instance (Singleton pattern)
_model: RandomForestClassifier | None = None


def load_model() -> RandomForestClassifier:
    """
    โหลด model จากไฟล์ .pkl

    ถ้าไม่มีไฟล์ .pkl จะ train model ใหม่จาก dataset อัตโนมัติ
    """
    global _model

    # ถ้าโหลดไปแล้ว ใช้ instance เดิมได้เลย (Singleton)
    if _model is not None:
        return _model

    # ถ้ายังไม่มีไฟล์ model ให้ train ใหม่
    if not settings.MODEL_PATH.exists():
        print("[MODEL] ไม่พบไฟล์ model.pkl — กำลัง train ใหม่...")
        from app.ai.train import train
        _model = train()
        return _model

    # โหลด model จากไฟล์ .pkl
    with open(settings.MODEL_PATH, "rb") as f:
        _model = pickle.load(f)
    print(f"[MODEL] โหลด model สำเร็จจาก {settings.MODEL_PATH}")
    return _model


def get_model() -> RandomForestClassifier:
    """
    ดึง model instance ที่โหลดไว้แล้ว
    เรียกใช้ในส่วน inference เพื่อไม่ต้องโหลดซ้ำ
    """
    if _model is None:
        return load_model()
    return _model
