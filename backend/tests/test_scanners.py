"""
SENTRY — Unit Tests (การทดสอบหน่วย)
=====================================
ทดสอบ scanner แต่ละตัวและ risk scoring logic

วิธีรัน:
    cd backend
    pytest tests/ -v

ครอบคลุม:
- TLS Scanner: ตรวจ HTTP vs HTTPS
- Headers Scanner: ตรวจ missing headers
- CSP Scanner: ตรวจ CSP header
- Risk Scoring: ตรวจการคำนวณคะแนน
- Risk Level: ตรวจการแบ่งระดับ LOW/MEDIUM/HIGH
- SCA Scanner: ตรวจ vulnerable library detection
- CSRF Scanner: ตรวจ HTML token + response headers
- Cookie Scanner: ตรวจ HttpOnly ผ่าน _rest dict
- ML Prediction: ตรวจ 3-class confidence-based output
"""

import pytest
from unittest.mock import patch, MagicMock

from app.scanners.tls_scanner       import scan_tls
from app.scanners.headers_scanner   import scan_headers
from app.scanners.csp_scanner       import scan_csp
from app.ai.risk_level              import compute_score, get_risk_level
from app.schemas.scan_result        import ScanResults, ScannerResult


# ══════════════════════════════════════════
# TLS Scanner Tests
# ══════════════════════════════════════════

def test_tls_fail_เมื่อใช้_http():
    """URL ที่ใช้ HTTP ต้อง FAIL"""
    result = scan_tls("http://example.com")
    assert result["status"] == "FAIL"


def test_tls_pass_เมื่อใช้_https():
    """URL ที่ใช้ HTTPS และเชื่อมต่อได้ต้อง PASS"""
    with patch("app.scanners.tls_scanner.requests.get") as mock_get:
        mock_get.return_value = MagicMock(status_code=200)
        result = scan_tls("https://example.com")
        assert result["status"] == "PASS"


# ══════════════════════════════════════════
# Headers Scanner Tests
# ══════════════════════════════════════════

def test_headers_fail_เมื่อขาด_security_headers():
    """ถ้าไม่มี security headers ต้อง FAIL"""
    mock_resp = MagicMock()
    mock_resp.headers = {"Content-Type": "text/html"}  # ไม่มี security headers
    with patch("app.scanners.headers_scanner.requests.get", return_value=mock_resp):
        result = scan_headers("https://example.com")
        assert result["status"] == "FAIL"


def test_headers_pass_เมื่อมีครบ():
    """ถ้ามี security headers ครบต้อง PASS"""
    mock_resp = MagicMock()
    mock_resp.headers = {
        "X-Frame-Options": "DENY",
        "X-XSS-Protection": "1; mode=block",
        "Strict-Transport-Security": "max-age=31536000",
    }
    with patch("app.scanners.headers_scanner.requests.get", return_value=mock_resp):
        result = scan_headers("https://example.com")
        assert result["status"] == "PASS"


# ══════════════════════════════════════════
# CSP Scanner Tests
# ══════════════════════════════════════════

def test_csp_fail_เมื่อไม่มี_header():
    """ถ้าไม่มี CSP header ต้อง FAIL"""
    mock_resp = MagicMock()
    mock_resp.headers = {"Content-Type": "text/html"}
    with patch("app.scanners.csp_scanner.requests.get", return_value=mock_resp):
        result = scan_csp("https://example.com")
        assert result["status"] == "FAIL"


def test_csp_warning_เมื่อมี_unsafe_directive():
    """CSP ที่มี unsafe-inline ต้อง WARNING"""
    mock_resp = MagicMock()
    mock_resp.headers = {
        "Content-Security-Policy": "default-src 'self'; script-src 'unsafe-inline'"
    }
    with patch("app.scanners.csp_scanner.requests.get", return_value=mock_resp):
        result = scan_csp("https://example.com")
        assert result["status"] == "WARNING"


# ══════════════════════════════════════════
# Risk Scoring Tests
# ══════════════════════════════════════════

def make_results(**overrides) -> ScanResults:
    """helper: สร้าง ScanResults สำหรับ test โดยค่าเริ่มต้นเป็น PASS ทั้งหมด"""
    defaults = dict(
        tls=ScannerResult(status="PASS"),
        headers=ScannerResult(status="PASS"),
        cookies=ScannerResult(status="PASS"),
        http_methods=ScannerResult(status="PASS"),
        redirect=ScannerResult(status="PASS"),
        csrf=ScannerResult(status="PASS"),
        csp=ScannerResult(status="PASS"),
        directory_listing=ScannerResult(status="PASS"),
        sca_vulnerabilities=0,
    )
    defaults.update(overrides)
    return ScanResults(**defaults)


def test_score_เป็น_0_เมื่อทุกตัว_pass():
    """ถ้า PASS ทั้งหมด คะแนนต้องเป็น 0"""
    r = make_results()
    assert compute_score(r) == 0


def test_score_เพิ่ม_30_เมื่อ_tls_fail():
    """TLS FAIL ต้องได้ +30 คะแนน"""
    r = make_results(tls=ScannerResult(status="FAIL"))
    assert compute_score(r) == 30


def test_score_ไม่เกิน_100():
    """คะแนนต้องไม่เกิน 100 แม้ FAIL ทุกตัว"""
    r = make_results(
        tls=ScannerResult(status="FAIL"),
        headers=ScannerResult(status="FAIL"),
        cookies=ScannerResult(status="FAIL"),
        http_methods=ScannerResult(status="FAIL"),
        redirect=ScannerResult(status="FAIL"),
        csrf=ScannerResult(status="FAIL"),
        csp=ScannerResult(status="FAIL"),
        directory_listing=ScannerResult(status="FAIL"),
        sca_vulnerabilities=4,
    )
    assert compute_score(r) == 100


def test_risk_level_low():    assert get_risk_level(0)  == "LOW"
def test_risk_level_medium(): assert get_risk_level(30) == "MEDIUM"
def test_risk_level_high():   assert get_risk_level(70) == "HIGH"
def test_risk_level_กลาง_medium(): assert get_risk_level(50) == "MEDIUM"
def test_risk_level_ขอบล่าง_medium(): assert get_risk_level(29) == "LOW"
def test_risk_level_ขอบบน_medium(): assert get_risk_level(69) == "MEDIUM"


# ══════════════════════════════════════════
# SCA Scanner Tests
# ══════════════════════════════════════════

def test_sca_pass_เมื่อไม่มี_library():
    """HTML ที่ไม่มี JS library เลยต้อง PASS และ vuln_count=0"""
    from app.scanners.sca_scanner import scan_sca
    mock_resp = MagicMock()
    mock_resp.text = "<html><body>Hello</body></html>"
    mock_resp.headers = {}
    with patch("app.scanners.sca_scanner.requests.get", return_value=mock_resp):
        result = scan_sca("https://example.com")
    assert result["status"] == "PASS"
    assert result["vuln_count"] == 0


def test_sca_fail_เมื่อพบ_jquery_เก่า():
    """HTML ที่มี jQuery 1.x ต้องตรวจเจอและ vuln_count >= 1"""
    from app.scanners.sca_scanner import scan_sca
    mock_resp = MagicMock()
    mock_resp.text = '<script src="jquery-1.12.4.min.js"></script>'
    mock_resp.headers = {}
    with patch("app.scanners.sca_scanner.requests.get", return_value=mock_resp):
        result = scan_sca("https://example.com")
    assert result["vuln_count"] >= 1
    assert result["status"] in ("FAIL", "WARNING")


def test_sca_vuln_count_ไม่เกิน_4():
    """vuln_count ต้องไม่เกิน MAX_VULN_COUNT=4 แม้ตรวจเจอหลายตัว"""
    from app.scanners.sca_scanner import scan_sca
    mock_resp = MagicMock()
    mock_resp.text = (
        '<script src="jquery-1.12.js"></script>'
        '<script src="bootstrap-3.0.js"></script>'
        '<script src="angular-1.6.js"></script>'
        '<script src="moment.min.js"></script>'
    )
    mock_resp.headers = {"X-Powered-By": "PHP/5.6.40", "Server": "Apache/2.2.14"}
    with patch("app.scanners.sca_scanner.requests.get", return_value=mock_resp):
        result = scan_sca("https://example.com")
    assert result["vuln_count"] <= 4


# ══════════════════════════════════════════
# CSRF Scanner Tests (ครอบคลุม response headers)
# ══════════════════════════════════════════

def test_csrf_pass_เมื่อมี_token_ใน_html():
    """HTML ที่มี csrfmiddlewaretoken ต้อง PASS"""
    from app.scanners.csrf_scanner import scan_csrf
    mock_resp = MagicMock()
    mock_resp.text = '<input name="csrfmiddlewaretoken" value="abc123">'
    mock_resp.headers = {}
    mock_resp.cookies = MagicMock()
    mock_resp.cookies.__str__ = lambda self: ""
    with patch("app.scanners.csrf_scanner.requests.get", return_value=mock_resp):
        result = scan_csrf("https://example.com")
    assert result["status"] == "PASS"
    assert "CSRF token ใน HTML" in result["detail"]


def test_csrf_pass_เมื่อมี_header():
    """Response ที่มี X-XSRF-TOKEN header ต้อง PASS (ครอบคลุม SPA/Angular)"""
    from app.scanners.csrf_scanner import scan_csrf
    mock_resp = MagicMock()
    mock_resp.text = "<html></html>"
    mock_resp.headers = {"X-XSRF-TOKEN": "some-token-value"}
    mock_resp.cookies = MagicMock()
    mock_resp.cookies.__str__ = lambda self: ""
    with patch("app.scanners.csrf_scanner.requests.get", return_value=mock_resp):
        result = scan_csrf("https://example.com")
    assert result["status"] == "PASS"
    assert "CSRF response header" in result["detail"]


def test_csrf_fail_เมื่อไม่มีทั้งสาม():
    """HTML ที่ไม่มี token, header, หรือ samesite ต้อง FAIL"""
    from app.scanners.csrf_scanner import scan_csrf
    mock_resp = MagicMock()
    mock_resp.text = "<html><body>plain page</body></html>"
    mock_resp.headers = {}
    mock_resp.cookies = MagicMock()
    mock_resp.cookies.__str__ = lambda self: ""
    with patch("app.scanners.csrf_scanner.requests.get", return_value=mock_resp):
        result = scan_csrf("https://example.com")
    assert result["status"] == "FAIL"


# ══════════════════════════════════════════
# Cookie Scanner Tests (_rest dict)
# ══════════════════════════════════════════

def test_cookie_httponly_ผ่าน_rest():
    """ตรวจ HttpOnly ผ่าน cookie._rest dict"""
    from app.scanners.cookies_scanner import _has_httponly, _has_samesite
    mock_cookie = MagicMock()
    mock_cookie._rest = {"HttpOnly": None, "SameSite": "Strict"}
    assert _has_httponly(mock_cookie) is True
    assert _has_samesite(mock_cookie) is True


def test_cookie_httponly_ไม่มี():
    """Cookie ที่ไม่มี HttpOnly ใน _rest ต้องคืน False"""
    from app.scanners.cookies_scanner import _has_httponly
    mock_cookie = MagicMock()
    mock_cookie._rest = {}
    assert _has_httponly(mock_cookie) is False


# ══════════════════════════════════════════
# ML Prediction 3-Class Tests
# ══════════════════════════════════════════

def test_ml_confidence_high_เป็น_HIGH():
    """confidence_high >= 0.65 ต้องได้ risk_level=HIGH และ label=1"""
    from app.ai.predict import _confidence_to_level
    assert _confidence_to_level(0.65) == "HIGH"
    assert _confidence_to_level(0.90) == "HIGH"


def test_ml_confidence_medium():
    """confidence_high ระหว่าง 0.35–0.64 ต้องได้ MEDIUM"""
    from app.ai.predict import _confidence_to_level
    assert _confidence_to_level(0.35) == "MEDIUM"
    assert _confidence_to_level(0.50) == "MEDIUM"
    assert _confidence_to_level(0.64) == "MEDIUM"


def test_ml_confidence_low_เป็น_LOW():
    """confidence_high < 0.35 ต้องได้ LOW และ label=0"""
    from app.ai.predict import _confidence_to_level
    assert _confidence_to_level(0.0)  == "LOW"
    assert _confidence_to_level(0.34) == "LOW"

