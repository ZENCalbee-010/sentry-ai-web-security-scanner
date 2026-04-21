"""
SENTRY — Pydantic Schemas (โครงสร้างข้อมูล)
=============================================
กำหนดรูปแบบข้อมูลสำหรับ request/response ของ API
ใช้ Pydantic เพื่อ validate ข้อมูลอัตโนมัติ
"""

from pydantic import BaseModel
from typing import Literal, Optional
from datetime import datetime


class ScannerResult(BaseModel):
    """ผลลัพธ์จาก scanner แต่ละตัว"""
    status: Literal["PASS", "FAIL", "WARNING"]  # สถานะการตรวจสอบ
    detail: Optional[str] = None                # รายละเอียดเพิ่มเติม


class ScanResults(BaseModel):
    """ผลลัพธ์รวมจากทุก scanner"""
    tls:               ScannerResult  # ผล TLS/HTTPS scanner
    headers:           ScannerResult  # ผล Security Headers scanner
    cookies:           ScannerResult  # ผล Cookie Policy scanner
    http_methods:      ScannerResult  # ผล HTTP Methods scanner
    redirect:          ScannerResult  # ผล Redirect Safety scanner
    csrf:              ScannerResult  # ผล CSRF Protection scanner
    csp:               ScannerResult  # ผล Content Security Policy scanner
    directory_listing: ScannerResult  # ผล Directory Listing scanner
    sca:               Optional[ScannerResult] = None  # ผล SCA scanner (status/detail)
    sca_vulnerabilities: int = 0      # จำนวนช่องโหว่ที่พบจาก SCA (0-4)



class MLPrediction(BaseModel):
    """ผลการทำนายจาก AI model"""
    label: int                                       # 0 = LOW RISK, 1 = HIGH RISK
    risk_level: Literal["LOW", "MEDIUM", "HIGH"]     # ระดับความเสี่ยงจาก ML (3 ระดับ)
    confidence_low:  float                           # ความมั่นใจว่าเป็น LOW (0.0-1.0)
    confidence_high: float                           # ความมั่นใจว่าเป็น HIGH (0.0-1.0)



class ScanResponse(BaseModel):
    """Response ครบถ้วนที่ส่งกลับให้ client"""
    url:             str                              # URL ที่สแกน
    scan_results:    ScanResults                      # ผลจากทุก scanner
    risk_score:      int                              # คะแนนความเสี่ยง (0-100)
    risk_level:      Literal["LOW", "MEDIUM", "HIGH"] # ระดับความเสี่ยงรวม
    ml_prediction:   MLPrediction                     # ผลการทำนาย AI
    scan_duration_s: float                            # เวลาที่ใช้สแกน (วินาที)
    timestamp:       datetime                         # เวลาที่สแกน
