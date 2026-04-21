<div align="center">
  <h1>🛡️ SENTRY v1.0 <br> AI-Powered Web Security Scanner</h1>
  <p><strong>ระบบสแกนและประเมินความปลอดภัยของเว็บไซต์ด้วยปัญญาประดิษฐ์ (AI/ML)</strong></p>

  <!-- Badges -->
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/FastAPI-0.100+-00a393.svg" alt="FastAPI">
  <img src="https://img.shields.io/badge/Machine%20Learning-Random%20Forest-orange.svg" alt="Machine Learning">
  <img src="https://img.shields.io/badge/Docker-Supported-2496ed.svg" alt="Docker">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</div>

---

## 📖 บทนำ (Introduction)

**SENTRY (Security Evaluation Network with Threat Recognition and Yield)** คือเครื่องมือสแกนความปลอดภัยเว็บแอปพลิเคชันรูปแบบ Passive Scanner ที่ผสานรวมกฎเกณฑ์ที่กำหนดไว้ 
(Heuristic Rules) เข้ากับโมเดลปัญญาประดิษฐ์ (Machine Learning) เพื่อวิเคราะห์ความเสี่ยงของเป้าหมาย 

โปรเจกต์นี้ถูกออกแบบมาเพื่อ **การประเมินช่องโหว่เบื้องต้น** โดยเน้นที่การใช้งานง่าย ความรวดเร็ว และการแสดงผลที่ชัดเจนสำหรับนักพัฒนาเว็บ (Web Developers) และผู้ดูแลระบบ (System Administrators)

---

## ✨ ฟีเจอร์หลักเด่นๆ (Key Features)

- 🧠 **AI-Powered Risk Scoring**: ประเมินระดับความเสี่ยง (LOW, MEDIUM, HIGH) อย่างแม่นยำด้วยโมเดล Machine Learning (Random Forest)
- 🔍 **8 Security Modules**: วิเคราะห์ครอบคลุมตั้งแต่ Transport Layer Security (TLS), Security Headers ไปจนถึง CSRF และ CSP
- ⚡ **Asynchronous Scanning**: สแกนพร้อมกันทุกโมดูลด้วยสถาปัตยกรรม Asynchronous ของ FastAPI (สแกนจบในหน่วยมิลลิวินาที)
- 📊 **Real-time Dashboard & PDF Export**: UI ทันสมัยแบบ Dark Mode พร้่อมระบบ Export รายงานเป็น PDF ระดับทางการ (5 บท)
- 🔄 **Scan History & Comparison**: เก็บประวัติการสแกนอัตโนมัติ (Local Storage) และสามารถเปรียบเทียบผลการสแกน 2 ครั้งแบบ Diff ได้
- 🐳 **Docker Ready**: พร้อมใช้งานทันทีด้วยคำสั่ง `docker-compose up`

---

## 🏗️ สถาปัตยกรรมระบบ (Architecture)

ระบบถูกออกแบบโดยแบ่งเป็น 3 ส่วนหลัก (3-Tier Architecture):

1. **Frontend (Presentation View)**
   - พัฒนาด้วย **Vanilla HTML/CSS/JS** มุ่งเน้นความเร็วและไม่ต้องพึ่งพา Framework ล่าช้า
   - Responsive UI รองรับหน้าจอทุกขนาดและรองรับ Dark Theme แบบสวยงาม
2. **Backend (API & Orchestration)**
   - พัฒนาด้วย **FastAPI (Python)** ทำหน้าที่เป็นตัวประสานงาน (Orchestrator) 
   - ดึงปลั๊กอิน Scanner ทั้ง 8 ตัวมาทำงานแบบคู่ขนานเพื่อความเร็วสูงสุด
3. **AI Module (Risk Classification)**
   - รับค่าความเสี่ยงเชิงตัวเลขจาก Scanner มาแปลงเป็น Features
   - โยนเข้าโมเดล **Random Forest** (Train ล่วงหน้า) เพื่อวินิจฉัยความเสี่ยงขั้นสุดท้ายและคำนวณ % ความมั่นใจ (Confidence Score)

---

## 🔍 โมดูลสแกนเนอร์ที่รองรับ (Scanner Modules)

ระบบมีปลั๊กอินตรวจสอบทั้งหมด 8 ตัว ครอบคลุมช่องโหว่พื้นฐาน (อ้างอิง OWASP บางส่วน):

| ลำดับ | โมดูล | หลักการตรวจสอบ | เงื่อนไขที่ทำให้คะแนนลด (FAIL) |
|---|---|---|---|
| 1 | **TLS / HTTPS** | ตรวจสอบการรองรับ HTTPS | หากเว็บยังใช้ HTTP หรือไม่มี SSL Certificate |
| 2 | **Security Headers** | ตรวจหา Headers ป้องกันพื้นฐาน | ขาด `X-Frame-Options`, `X-XSS-Protection`, `HSTS` |
| 3 | **Cookies Policy** | เช็ค Flag ของ Cookies | ขาด `Secure`, `HttpOnly`, หรือ `SameSite` |
| 4 | **HTTP Methods** | ตรวจสอบ Verb ที่อันตราย | เปิดใช้ `PUT`, `DELETE`, `TRACE`, `OPTIONS` อย่างไม่ปลอดภัย |
| 5 | **Redirect Safety** | ค้นหา Open Redirect | พบการส่งต่อ URL ไปยังโดเมนอื่นแบบไม่มีข้อจำกัด |
| 6 | **CSRF Protection** | ตรวจหา Token หรือ SameSite | ไม่พบตัวแปรป้องกัน CSRF ໃນ Form / Request |
| 7 | **Content Security Policy** | ตรวจ `Content-Security-Policy` | ไม่มีการระบุ CSP เพื่อป้องกัน XSS และ Data Injection |
| 8 | **Directory Listing** | ตรวจจับเว็บเซิร์ฟเวอร์ตั้งค่าผิดพลาด | เผลอเปิดแสดงรายชื่อไฟล์/โฟลเดอร์ให้คนภายนอกรับรู้ |

---

## 🤖 โมเดลปัญญาประดิษฐ์ (AI Model)

หัวใจสำคัญในการประเมินความปลอดภัยของ SENTRY คือการวิเคราะห์ความเสี่ยงด้วยโมเดลแบบ **Random Forest Classifier**:

- **Algorithm**: Random Forest (Scikit-Learn)
- **Dataset**: ประกอบด้วย 500 รายการข้อมูลจำลอง (Synthetic Data) ที่มี 9 ฟีเจอร์ที่สัมพันธ์กับ Scanner ทั้ง 8 ตัว และมี Column ผลลัพธ์ (`label`)
- **Metric ผลลัพธ์**: 
  - **Accuracy (ความแม่นยำ)**: `~96.00%`
  - **Cross Validation Score**: `98.20% ± 1.17%`
- **Output**: การทำนายแบ่งออกเป็นสอง Class ได้แก่ ปกติ (Safe/Low Risk) และ อันตราย (High Risk) พร้อมตัวเลข % โอกาส (Confidence Probability)

> **หมายเหตุ:** หากเริ่มโปรเจกต์ใหม่และยังไม่มีโมเดล สามารถรันคำสั่ง `python -m app.ai.train` เพื่อให้ระบบสร้างไฟล์ `random_forest.pkl` ให้โดยอัตโนมัติ

---

## 🚀 วิธีการติดตั้งและรันใช้งาน (Installation)

คุณสามารถเลือกรันโปรเจกต์ได้ 2 วิธี: แบบ Local (เหมาะสำหรับพัฒนาต่อ) และแบบ Docker (เหมาะสำหรับตั้งค่าและใช้งานรวดเร็ว)

### ตัวเลือก A: รันแบบ Native Local (สำหรับ Developers)

**สิ่งที่ต้องมี:** Python 3.9 หรือสูงกว่า

1. **โคลนแพคเกจและติดตั้ง Dependencies**
   ```bash
   git clone <repository_url>
   cd "SENTRY AI-Powered Web Security Scanner"
   pip install -r requirements.txt
   ```

2. **เทรนโมเดล AI (จำเป็นสำหรับครั้งแรก)**
   ```bash
   cd backend
   python -m app.ai.train
   ```
   *(เมื่อสำเร็จ จะเห็นข้อความ Model trained & saved to models/random_forest.pkl)*

3. **เปิดเซิร์ฟเวอร์ Backend**
   ```bash
   # อยู่ในโฟลเดอร์ backend
   python -m app.main
   ```
   *เซิร์ฟเวอร์จะรันที่: `http://localhost:8000`*

4. **เปิด UI Frontend**
   - ชี้เบราว์เซอร์ไปที่ไฟล์ `frontend/index.html` ตรงๆ 
   - หรือใช้ Live Server extension บน VSCode เพื่อความสะดวก

### ตัวเลือก B: รันผ่าน Docker Compose (แนะนำ)

**สิ่งที่ต้องมี:** Docker และ Docker Compose

```bash
# รันโปรเจกต์ (Build ครั้งแรกหากจำเป็น)
docker-compose up --build -d

# ดู Logs
docker-compose logs -f
```

- **เว็บไซต์ (UI)** จะเข้าถึงได้ที่: `http://localhost:3000`
- **API (Backend)** จะเข้าถึงได้ที่: `http://localhost:8000`

---

## 🔌 คู่มือ API (API Reference)

### `GET /api/scan`

สแกนเป้าหมายตาม URL ที่ระบุ (จะส่งคืนผลลัพธ์การสแกนและผลประเมิน AI)

**Parameters:**
- `url` (string, required): ที่อยู่ของเว็บไซต์ที่ต้องการทดสอบ เช่น `https://example.com`

**cURL Example:**
```bash
curl -X 'GET' 'http://localhost:8000/api/scan?url=https://example.com' -H 'accept: application/json'
```

**Response Example (HTTP 200 OK):**
```json
{
  "url": "https://example.com",
  "scan_results": {
    "tls": { "status": "PASS", "detail": "HTTPS เชื่อมต่อสำเร็จ..." },
    "headers": { "status": "FAIL", "detail": "ขาด header บางประการ" }
    // ... โมดูลอื่นๆ
  },
  "risk_score": 65,
  "risk_level": "MEDIUM",
  "ml_prediction": {
    "label": 1,
    "risk_level": "HIGH",
    "confidence_low": 0.25,
    "confidence_high": 0.75
  },
  "scan_duration_s": 1.45,
  "timestamp": "2026-04-16T10:00:00Z"
}
```

> สามารถดู **Swagger UI** แบบอินเทอร์แอคทีฟได้ที่: `http://localhost:8000/docs`

---

## 📂 โครงสร้างโปรเจกต์เชิงลึก (Project Structure)

```text
SENTRY-v1/
├── backend/                  # โฟลเดอร์ของฝั่งเซิร์ฟเวอร์ (API)
│   ├── app/                  
│   │   ├── main.py           # ตัวจัดการแอปพลิเคชัน FastAPI 
│   │   ├── config.py         # คลาสตั้งค่า Environment/Paths ต่างๆ
│   │   ├── orchestrator.py   # จัดการรัน 8 โมดูลพร้อมๆ กัน (Core Logic)
│   │   ├── scanners/         # โมดูลปลั๊กอิน (tls_scanner, csrf_scanner, ฯลฯ)
│   │   ├── ai/               # ส่วนจัดเตรียม Feature และเชื่อมต่อ Model AI
│   │   └── routes/           # ไฟล์กำหนดเส้นทาง API (Endpoints)
│   ├── tests/                # Test Cases ทังหมด
│   └── Dockerfile            # Docker configuration ของฝั่ง Backend
│
├── frontend/                 # ฝั่ง User Interface สวยงาม
│   ├── index.html            # หน้าจอ Dashboard หลัก (Single Page)
│   ├── script.js             # Logic การเชื่อมต่อข้อมูล, ทำ PDF, จัดการ DOM
│   └── style.css             # การออกแบบดีไซน์ต่างๆ (CSS Variables)
│
├── datasets/                 # ไฟล์ข้อมูล CSV สำหรับไว้เทรนโมเดล AI
├── models/                   # โฟลเดอร์เก็บ Model .pkl เมื่อเทรนเสร็จ
├── diagrams/                 # ไฟล์ HTML แผนผังสถาปัตยกรรม (Architecture View)
├── docs/                     # เอกสารรายงานประกอบโปรเจกต์
├── docker-compose.yml        # ตัวเชื่อมห่วงโซ่ Backend และ Nginx Frontend
└── requirements.txt          # Python Libraries ที่จำเป็นในการรันระบบ
```

---

## 🧪 การทดสอบ (Testing)

ระบบมีการเตรียมชุด Unit Tests สำหรับฝั่ง Backend ไว้ด้วย `pytest` สามารถรันได้ดังนี้เพื่อความมั่นใจก่อน Deploy:

```bash
cd backend
pytest tests/ -v
```

ผลลัพธ์ควรจะ **PASS** ทั้งหมด 14 Test Cases ซึ่งตรวจสอบ Logic ของแต่ละสแกนเนอร์ว่าให้ค่าที่ถูกต้องหรือไม่ตลอดจนทดสอบ API Endpoint.

---

## ⚠️ ข้อจำกัดและคำเตือนการใช้งาน (Disclaimer)

1. **Passive Scanner Only**: SENTRY ไม่ได้ส่ง Payload ที่เป็นอันตราย หรือทำ SQL Injection เชิงรุกเข้าสู่เว็บไซต์ ทว่าตรวจสอบตัวแปรและการตั้งค่าต่างๆ เบื้องต้นเท่านั้นไม่รบกวนประสิทธิภาพเป้าหมาย
2. **AI Dataset Synthetic Base**: โมเดลปัญญาประดิษฐ์ถูก Train จากชุดข้อมูลจำลอง (Synthetic Dataset) อาจก่อให้เกิด False Positive บ้างเล็กน้อย การนำไปใช้เชิงพาณิชย์หรือทางการแพทย์ระดับสูงต้องผ่านการปรับจูน Dataset ก่อน
3. **การใช้งานอย่างมีความรับผิดชอบ**: เครื่องมือนี้สร้างขึ้นเพื่อทดสอบเว็บแอปพลิเคชันที่คุณเป็น **เจ้าของ** หรือ **ได้รับอนุญาตอย่างชัดเจน** เท่านั้น ผู้พัฒนาโปรเจกต์ไม่มีส่วนรับผิดชอบต่อการนำไปใช้อย่างผิดกฎหมาย

---
<div align="center">
  <p>สร้างสรรค์สำหรับการวิจัยและการศึกษาระบบความปลอดภัยทางไซเบอร์ v1.0<br>
  <strong>&copy; 2026 SENTRY Project</strong></p>
</div>