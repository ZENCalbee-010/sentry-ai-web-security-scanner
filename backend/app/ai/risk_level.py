"""
SENTRY — Rule-Based Risk Scoring (การคำนวณ Risk Score แบบ Rule-Based)
======================================================================
คำนวณ risk score จากน้ำหนักของแต่ละ scanner
แยกจาก ML model เพื่อให้ผลลัพธ์โปร่งใสและอธิบายได้

น้ำหนักคะแนน (ตาม spec):
┌──────────────────────┬────────┬─────────┐
│ Scanner              │ FAIL   │ WARNING │
├──────────────────────┼────────┼─────────┤
│ TLS/HTTPS            │ +30    │ —       │
│ Security Headers     │ +20    │ —       │
│ Cookie Policy        │ +20    │ +10     │
│ HTTP Methods         │ +25    │ —       │
│ Redirect Safety      │ +15    │ —       │
│ CSRF Protection      │ +20    │ —       │
│ Content Security     │ +15    │ —       │
│ Directory Listing    │ +15    │ —       │
│ SCA (per vuln)       │ +2     │ —       │
└──────────────────────┴────────┴─────────┘

Risk Level:
- < 30  → LOW
- 30-69 → MEDIUM
- ≥ 70  → HIGH
"""

from app.schemas.scan_result import ScanResults

# น้ำหนักคะแนนของแต่ละ scanner
WEIGHTS = {
    "tls":               {"FAIL": 30},
    "headers":           {"FAIL": 20},
    "cookies":           {"WARNING": 10, "FAIL": 20},
    "http_methods":      {"FAIL": 25},
    "redirect":          {"FAIL": 15},
    "csrf":              {"FAIL": 20},
    "csp":               {"FAIL": 15},
    "directory_listing": {"FAIL": 15},
}


def compute_score(results: ScanResults) -> int:
    """
    คำนวณ risk score รวมจากผลทุก scanner

    Args:
        results: ScanResults จาก orchestrator

    Returns:
        int: คะแนน 0-100 (จำกัดสูงสุดที่ 100)
    """
    score = 0

    # บวกคะแนนจากแต่ละ scanner ตามน้ำหนัก
    score += WEIGHTS["tls"].get(results.tls.status, 0)
    score += WEIGHTS["headers"].get(results.headers.status, 0)
    score += WEIGHTS["cookies"].get(results.cookies.status, 0)
    score += WEIGHTS["http_methods"].get(results.http_methods.status, 0)
    score += WEIGHTS["redirect"].get(results.redirect.status, 0)
    score += WEIGHTS["csrf"].get(results.csrf.status, 0)
    score += WEIGHTS["csp"].get(results.csp.status, 0)
    score += WEIGHTS["directory_listing"].get(results.directory_listing.status, 0)

    # บวกคะแนนจาก SCA vulnerabilities (ต่อ 1 ช่องโหว่ = +2 คะแนน)
    score += results.sca_vulnerabilities * 2

    # จำกัดคะแนนสูงสุดที่ 100
    return min(100, score)


def get_risk_level(score: int) -> str:
    """
    แปลง risk score เป็น risk level

    Args:
        score: คะแนน 0-100

    Returns:
        str: "LOW", "MEDIUM", หรือ "HIGH"
    """
    if score < 30:  return "LOW"     # ปลอดภัย
    if score < 70:  return "MEDIUM"  # มีความเสี่ยง ควรแก้ไข
    return "HIGH"                     # เสี่ยงสูง แก้ไขด่วน
