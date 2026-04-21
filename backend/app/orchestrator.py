"""
SENTRY — ตัวควบคุมกระบวนการสแกนทั้งหมด (Orchestrator)
========================================================
ไฟล์นี้เป็นหัวใจของระบบ ทำหน้าที่:
1. รับ URL จาก API
2. เรียก scanner ทั้ง 9 ตัวพร้อมกัน (Parallel ด้วย ThreadPoolExecutor)
3. แปลงผลลัพธ์เป็น feature vector
4. ส่งเข้า AI model เพื่อทำนาย
5. คำนวณ risk score แบบ rule-based
6. ส่งผลลัพธ์กลับไปยัง API
"""

import time
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

# นำเข้า scanner ทั้ง 9 ตัว
from app.scanners.tls_scanner       import scan_tls
from app.scanners.headers_scanner   import scan_headers
from app.scanners.cookies_scanner   import scan_cookies
from app.scanners.methods_scanner   import scan_methods
from app.scanners.redirects_scanner import scan_redirects
from app.scanners.csrf_scanner      import scan_csrf
from app.scanners.csp_scanner       import scan_csp
from app.scanners.dirlist_scanner   import scan_dirlist
from app.scanners.sca_scanner       import scan_sca

# นำเข้าโมดูล AI
from app.ai.feature_extractor import build_feature_vector  # แปลงผลเป็น vector
from app.ai.predict           import predict_risk           # ทำนายด้วย ML
from app.ai.risk_level        import compute_score, get_risk_level  # คำนวณ score

# นำเข้า schemas สำหรับ response
from app.schemas.scan_result import ScanResults, ScannerResult, ScanResponse

# ── กำหนด scanner tasks ทั้ง 9 ตัว ──────────────────────────────────────────
# key = ชื่อ field ใน ScanResults, value = ฟังก์ชัน scanner
SCANNER_MAP = {
    "tls":               scan_tls,
    "headers":           scan_headers,
    "cookies":           scan_cookies,
    "http_methods":      scan_methods,
    "redirect":          scan_redirects,
    "csrf":              scan_csrf,
    "csp":               scan_csp,
    "directory_listing": scan_dirlist,
    "sca":               scan_sca,
}


def run_scan(url: str) -> ScanResponse:
    """
    ฟังก์ชันหลักสำหรับสแกน URL

    ขั้นตอน:
    ─────────────────────────────────────────────────────────
    URL → Scanner 9 ตัว (Parallel) → Feature Vector → AI Model → Risk Score → Response

    การรัน Parallel:
    - ใช้ ThreadPoolExecutor กับ 9 threads พร้อมกัน
    - เวลาสแกนจะเท่ากับ scanner ที่ช้าที่สุด (~5s) แทนที่จะเป็นผลรวม (~45s)
    """
    t0 = time.time()  # เริ่มจับเวลา

    # ── ขั้นตอนที่ 1: รันทุก scanner พร้อมกัน (Parallel) ────────────────────
    raw_results: dict[str, dict] = {}

    with ThreadPoolExecutor(max_workers=len(SCANNER_MAP)) as executor:
        # ส่ง task ทั้งหมดเข้า thread pool พร้อมกัน
        future_to_name = {
            executor.submit(fn, url): name
            for name, fn in SCANNER_MAP.items()
        }
        # รวบรวมผลลัพธ์เมื่อแต่ละ scanner เสร็จ
        for future in as_completed(future_to_name):
            name = future_to_name[future]
            try:
                raw_results[name] = future.result()
            except Exception as e:
                # ถ้า scanner crash ให้ใช้ WARNING แทน (ไม่ให้ระบบ crash ทั้งหมด)
                raw_results[name] = {
                    "status": "WARNING",
                    "detail": f"Scanner error: {str(e)[:60]}",
                }

    # ดึง SCA result แยกเพราะมี key พิเศษ vuln_count
    sca_result = raw_results.get("sca", {"status": "WARNING", "detail": "N/A", "vuln_count": 0})

    # ── ขั้นตอนที่ 2: รวมผลลัพธ์ทั้งหมดเป็น ScanResults ────────────────────
    raw = ScanResults(
        tls               = ScannerResult(**{k: v for k, v in raw_results["tls"].items()               if k in ("status", "detail")}),
        headers           = ScannerResult(**{k: v for k, v in raw_results["headers"].items()           if k in ("status", "detail")}),
        cookies           = ScannerResult(**{k: v for k, v in raw_results["cookies"].items()           if k in ("status", "detail")}),
        http_methods      = ScannerResult(**{k: v for k, v in raw_results["http_methods"].items()      if k in ("status", "detail")}),
        redirect          = ScannerResult(**{k: v for k, v in raw_results["redirect"].items()          if k in ("status", "detail")}),
        csrf              = ScannerResult(**{k: v for k, v in raw_results["csrf"].items()              if k in ("status", "detail")}),
        csp               = ScannerResult(**{k: v for k, v in raw_results["csp"].items()               if k in ("status", "detail")}),
        directory_listing = ScannerResult(**{k: v for k, v in raw_results["directory_listing"].items() if k in ("status", "detail")}),
        sca               = ScannerResult(
            status = sca_result.get("status", "WARNING"),
            detail = sca_result.get("detail", ""),
        ),
        sca_vulnerabilities = int(sca_result.get("vuln_count", 0)),
    )

    # ── ขั้นตอนที่ 3: สร้าง feature vector สำหรับ ML ─────────────────────
    # แปลง PASS→0, FAIL/WARNING→1 และรวม SCA count เป็น array 9 มิติ
    features = build_feature_vector(raw)

    # ── ขั้นตอนที่ 4: ทำนายด้วย AI model ─────────────────────────────────
    # Random Forest classifier ให้ label (0=LOW, 1=HIGH) และ confidence
    ml = predict_risk(features)

    # ── ขั้นตอนที่ 5: คำนวณ risk score แบบ rule-based ────────────────────
    # บวกคะแนนตามน้ำหนักของแต่ละ scanner ที่ FAIL/WARNING
    score = compute_score(raw)

    # ── ขั้นตอนที่ 6: กำหนด risk level จาก score ────────────────────────
    # <30 = LOW, 30-69 = MEDIUM, ≥70 = HIGH
    level = get_risk_level(score)

    # คำนวณเวลาที่ใช้สแกนทั้งหมด
    duration = round(time.time() - t0, 3)

    # ส่งผลลัพธ์ครบถ้วนกลับไป
    return ScanResponse(
        url=url,
        scan_results=raw,
        risk_score=score,
        risk_level=level,
        ml_prediction=ml,
        scan_duration_s=duration,
        timestamp=datetime.now(timezone.utc),
    )


