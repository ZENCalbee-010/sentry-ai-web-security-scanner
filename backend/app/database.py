"""
SENTRY — Database Module (โมดูลฐานข้อมูล)
==========================================
ไฟล์นี้สำรองไว้สำหรับการเชื่อมต่อฐานข้อมูลในอนาคต

แผนการพัฒนา (Future):
- เก็บประวัติการสแกนใน SQLite/PostgreSQL
- ค้นหาผลการสแกนย้อนหลังได้
- เปรียบเทียบผลระหว่างวันได้

ตัวอย่าง schema ที่วางแผนไว้:
    CREATE TABLE scan_history (
        id          INTEGER PRIMARY KEY,
        url         TEXT NOT NULL,
        risk_score  INTEGER,
        risk_level  TEXT,
        scan_data   JSON,
        created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
"""

# TODO: เพิ่ม SQLAlchemy หรือ SQLite connection ในอนาคต
