"""
SENTRY — Model Training Script (สคริปต์ฝึก AI Model)
======================================================
ใช้สำหรับ train Random Forest Classifier จาก dataset

วิธีรัน:
    cd backend
    python -m app.ai.train

ขั้นตอนการ train:
1. โหลด dataset จาก CSV
2. แบ่ง train/test 80/20 แบบ stratified
3. สร้างและ train Random Forest (100 trees)
4. แสดงผล accuracy และ feature importance
5. บันทึก model เป็น .pkl
"""

import csv
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, accuracy_score

from app.config import settings

# ลำดับ feature ต้องตรงกับลำดับใน dataset.csv
FEATURES = [
    "tls", "headers", "cookies", "http_methods",
    "redirect", "csrf", "csp", "directory_listing",
    "sca_vulnerabilities",
]


def load_dataset():
    """
    โหลด dataset จากไฟล์ CSV

    Returns:
        X: numpy array ของ features shape (n_samples, 9)
        y: numpy array ของ labels shape (n_samples,)
           0 = LOW RISK, 1 = HIGH RISK
    """
    X, y = [], []
    with open(settings.DATASET_PATH) as f:
        for row in csv.DictReader(f):
            # แปลงแต่ละแถวเป็น feature array
            X.append([int(row[c]) for c in FEATURES])
            # label: 0 = LOW, 1 = HIGH
            y.append(int(row["label"]))
    return np.array(X), np.array(y)


def train():
    """
    ฝึก Random Forest model และบันทึกเป็นไฟล์ .pkl
    """
    print("[TRAIN] กำลังโหลด dataset...")
    X, y = load_dataset()
    print(f"[TRAIN] โหลดสำเร็จ — {len(X)} samples, {len(FEATURES)} features")

    # แบ่ง dataset เป็น train/test แบบ stratified
    # stratify=y เพื่อรักษาสัดส่วน LOW/HIGH ในทั้งสอง set
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,    # ใช้ 20% สำหรับ test
        random_state=42,  # กำหนด seed เพื่อผลลัพธ์ที่ reproducible
        stratify=y
    )
    print(f"[TRAIN] Train: {len(X_train)} samples | Test: {len(X_test)} samples")

    # สร้าง Random Forest model
    clf = RandomForestClassifier(
        n_estimators=100,    # จำนวน decision trees
        max_depth=6,         # ความลึกสูงสุดของแต่ละ tree
        random_state=42,     # seed สำหรับ reproducibility
        class_weight="balanced",  # จัดการ class imbalance อัตโนมัติ
    )

    # ฝึก model
    print("[TRAIN] กำลัง train model...")
    clf.fit(X_train, y_train)

    # ประเมินผลบน test set
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    # Cross-validation 5 fold เพื่อประเมินความเสถียร
    cv = cross_val_score(clf, X, y, cv=5)

    print(f"[TRAIN] Accuracy  : {acc*100:.2f}%")
    print(f"[TRAIN] CV Score  : {cv.mean()*100:.2f}% ± {cv.std()*100:.2f}%")
    print("\n" + classification_report(y_test, y_pred, target_names=["LOW", "HIGH"]))

    # แสดง feature importance — บอกว่า feature ไหนมีผลต่อการทำนายมากที่สุด
    print("[TRAIN] Feature Importance (เรียงจากมากไปน้อย):")
    for name, imp in sorted(zip(FEATURES, clf.feature_importances_), key=lambda x: -x[1]):
        bar = "█" * int(imp * 40)
        print(f"  {name:<25} {bar} {imp:.4f}")

    # บันทึก model เป็นไฟล์ .pkl
    settings.MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(settings.MODEL_PATH, "wb") as f:
        pickle.dump(clf, f)
    print(f"\n[TRAIN] บันทึก model แล้ว → {settings.MODEL_PATH}")
    return clf


if __name__ == "__main__":
    train()
