"""
SENTRY — Logger (ระบบ Log)
===========================
ตั้งค่า logger มาตรฐานสำหรับทั้งระบบ
ใช้ Python logging module

รูปแบบ log:
    [2025-03-20 10:00:00] INFO app.main: ระบบพร้อมใช้งาน

วิธีใช้:
    from app.utils.logger import get_logger
    logger = get_logger(__name__)
    logger.info("สแกน URL: https://example.com")
"""

import logging
import sys


def get_logger(name: str) -> logging.Logger:
    """
    สร้างหรือดึง logger สำหรับ module ที่กำหนด

    Args:
        name: ชื่อ module ปกติใช้ __name__

    Returns:
        logging.Logger: logger ที่พร้อมใช้งาน

    ตัวอย่าง:
        logger = get_logger(__name__)
        logger.info("กำลังโหลด model...")
        logger.error("เกิดข้อผิดพลาด: ...")
    """
    logger = logging.getLogger(name)

    # ป้องกันการเพิ่ม handler ซ้ำถ้า logger มีอยู่แล้ว
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter(
            "[%(asctime)s] %(levelname)s %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        ))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)

    return logger
