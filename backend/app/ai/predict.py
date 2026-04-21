"""
SENTRY — Prediction Module (โมดูลทำนายความเสี่ยง)
==================================================
รับ feature vector แล้วทำนายด้วย Random Forest model
คืนค่า label (0/1), risk level 3 ระดับ และ confidence score

Risk Level จาก confidence_high:
  ≥ 0.65  → HIGH   (เสี่ยงสูง)
  0.35–0.64 → MEDIUM (เสี่ยงปานกลาง)
  < 0.35  → LOW    (ปลอดภัย)
"""

import numpy as np
from app.ai.model import get_model
from app.schemas.scan_result import MLPrediction


def _confidence_to_level(confidence_high: float) -> str:
    """
    แปลง confidence_high probability เป็น risk level 3 ระดับ
    ทำให้ ML output สอดคล้องกับ rule-based scoring (LOW/MEDIUM/HIGH)

    Thresholds:
      ≥ 0.65  → HIGH   (model มั่นใจสูงว่าเป็นอันตราย)
      0.35–0.64 → MEDIUM (model ไม่แน่ใจ — เสี่ยงปานกลาง)
      < 0.35  → LOW    (model มั่นใจว่าปลอดภัย)
    """
    if confidence_high >= 0.65:  return "HIGH"
    if confidence_high >= 0.35:  return "MEDIUM"
    return "LOW"


def predict_risk(features: np.ndarray) -> MLPrediction:
    """
    ทำนายระดับความเสี่ยงจาก feature vector

    Args:
        features: numpy array shape (1, 9)
                  [tls, headers, cookies, methods, redirect,
                   csrf, csp, dirlist, sca_count]

    Returns:
        MLPrediction: ผลการทำนายพร้อม confidence และ risk level 3 ระดับ

    กระบวนการ Random Forest:
    1. ส่ง feature เข้าทุก decision tree (100 ต้น)
    2. แต่ละ tree ออกเสียง: 0 (LOW) หรือ 1 (HIGH)
    3. นับเสียงข้างมาก → label สุดท้าย
    4. สัดส่วนเสียง = confidence_high
    5. แปลง confidence → LOW / MEDIUM / HIGH (3 ระดับ)
    """
    clf = get_model()

    # ดึง probability [P(LOW), P(HIGH)]
    proba  = clf.predict_proba(features)[0]
    c_low  = round(float(proba[0]), 3)
    c_high = round(float(proba[1]), 3)

    # แปลง confidence เป็น 3 ระดับ
    risk_level = _confidence_to_level(c_high)

    # ให้ label สอดคล้องกับ risk_level เสมอ (0=LOW, 1=MEDIUM/HIGH)
    # แทนการใช้ majority vote ผลลัพธ์โดยตรง เพื่อไม่ให้สับสนกับผู้ใช้
    label = 0 if risk_level == "LOW" else 1

    return MLPrediction(
        label=label,
        risk_level=risk_level,
        confidence_low=c_low,
        confidence_high=c_high,
    )

