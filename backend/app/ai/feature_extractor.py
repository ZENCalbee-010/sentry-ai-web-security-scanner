"""
SENTRY — Feature Extractor (ตัวแปลงผลสแกนเป็น Feature Vector)
===============================================================
แปลงผลลัพธ์จาก scanner เป็น numerical array
เพื่อส่งเข้า ML model

การแปลงค่า (Encoding):
- PASS    → 0  (ปลอดภัย)
- FAIL    → 1  (ไม่ปลอดภัย)
- WARNING → 1  (ไม่ปลอดภัย)

Feature Vector มี 9 มิติ:
[tls, headers, cookies, http_methods, redirect, csrf, csp, directory_listing, sca_count]
"""

import numpy as np
from app.schemas.scan_result import ScanResults

# mapping status → ตัวเลข
STATUS_MAP = {"PASS": 0, "FAIL": 1, "WARNING": 1}

# ลำดับ feature (เพื่อ documentation เท่านั้น — ต้องตรงกับ dataset ที่ train)
# ลำดับจริงถูก hardcode ใน build_feature_vector() ด้านล่าง
FEATURE_ORDER = [
    "tls", "headers", "cookies", "http_methods",
    "redirect", "csrf", "csp", "directory_listing",
    "sca_vulnerabilities",
]


def build_feature_vector(results: ScanResults) -> np.ndarray:
    """
    สร้าง feature vector จากผลลัพธ์ทุก scanner

    Args:
        results: ScanResults object ที่มีผลจากทุก scanner

    Returns:
        np.ndarray: shape (1, 9) — array 2D สำหรับส่งเข้า sklearn model

    ตัวอย่าง:
        PASS, FAIL, PASS, PASS, PASS, FAIL, FAIL, PASS, SCA=2
        → [[0, 1, 0, 0, 0, 1, 1, 0, 2]]
    """
    vector = [
        STATUS_MAP.get(results.tls.status,               0),  # TLS
        STATUS_MAP.get(results.headers.status,           0),  # Headers
        STATUS_MAP.get(results.cookies.status,           0),  # Cookies
        STATUS_MAP.get(results.http_methods.status,      0),  # HTTP Methods
        STATUS_MAP.get(results.redirect.status,          0),  # Redirect
        STATUS_MAP.get(results.csrf.status,              0),  # CSRF
        STATUS_MAP.get(results.csp.status,               0),  # CSP
        STATUS_MAP.get(results.directory_listing.status, 0),  # Directory Listing
        int(results.sca_vulnerabilities),                     # SCA count (0-4)
    ]
    # แปลงเป็น 2D array shape (1, 9) ที่ sklearn ต้องการ
    return np.array([vector])
