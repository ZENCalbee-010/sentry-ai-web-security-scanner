<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SENTRY — AI Module Diagram</title>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&family=Bebas+Neue&family=IBM+Plex+Sans:ital,wght@0,300;0,400;1,300&display=swap" rel="stylesheet">
<style>
:root {
  --bg:      #07080c;
  --bg2:     #0c0f18;
  --bg3:     #111520;
  --accent:  #7c6af7;
  --cyan:    #00d4ff;
  --green:   #00ff9d;
  --amber:   #ffb400;
  --red:     #ff4060;
  --pink:    #ff6eb4;
  --dim:     #1a1e30;
  --mid:     #2a2f4a;
  --text:    #c8cce8;
  --textdim: #484c6a;
  --white:   #eceeff;
  --mono: 'IBM Plex Mono', monospace;
  --sans: 'IBM Plex Sans', sans-serif;
  --display: 'Bebas Neue', sans-serif;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

body {
  background: var(--bg);
  font-family: var(--mono);
  color: var(--text);
  min-height: 100vh;
  overflow-x: hidden;
}

/* subtle dot grid */
body::before {
  content: '';
  position: fixed; inset: 0;
  background-image: radial-gradient(circle, rgba(124,106,247,0.08) 1px, transparent 1px);
  background-size: 28px 28px;
  pointer-events: none;
  z-index: 0;
}

.canvas {
  position: relative;
  z-index: 1;
  max-width: 780px;
  margin: 0 auto;
  padding: 36px 24px 64px;
}

/* ── HEADER ── */
.hdr {
  text-align: center;
  margin-bottom: 48px;
  animation: fadedown 0.7s cubic-bezier(.16,1,.3,1) both;
}
@keyframes fadedown {
  from { opacity:0; transform:translateY(-14px); }
  to   { opacity:1; transform:translateY(0); }
}
.hdr-eyebrow {
  font-size: 9px;
  letter-spacing: 0.4em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 8px;
}
.hdr-title {
  font-family: var(--display);
  font-size: 46px;
  letter-spacing: 0.15em;
  color: var(--white);
  line-height: 1;
}
.hdr-title span { color: var(--accent); }
.hdr-sub {
  font-size: 11px;
  color: var(--textdim);
  letter-spacing: 0.2em;
  margin-top: 6px;
}

/* ── PIPELINE ── */
.pipeline {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0;
}

/* ── PHASE LABEL ── */
.phase-label {
  font-size: 8px;
  letter-spacing: 0.4em;
  text-transform: uppercase;
  color: var(--textdim);
  margin: 20px 0 10px;
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  max-width: 620px;
  opacity: 0;
  animation: fadein 0.4s ease both;
}
.phase-label::before, .phase-label::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--dim);
}
.phase-label.phase-input  { color: var(--cyan);   }
.phase-label.phase-train  { color: var(--amber);  }
.phase-label.phase-infer  { color: var(--green);  }
.phase-label.phase-out    { color: var(--pink);   }

/* ── NODE ── */
.node {
  width: 100%;
  max-width: 620px;
  opacity: 0;
  transform: translateX(-10px);
  animation: slidein 0.5s cubic-bezier(.16,1,.3,1) both;
}
@keyframes slidein {
  from { opacity:0; transform:translateX(-10px); }
  to   { opacity:1; transform:translateX(0); }
}
@keyframes fadein {
  from { opacity:0; }
  to   { opacity:1; }
}

.node-inner {
  background: var(--bg2);
  border: 1px solid var(--dim);
  border-radius: 4px;
  padding: 0;
  overflow: hidden;
  cursor: pointer;
  transition: border-color 0.2s, box-shadow 0.2s;
  position: relative;
}
.node-inner:hover {
  box-shadow: 0 0 28px rgba(124,106,247,0.12);
}
.node-inner::before {
  content: '';
  position: absolute;
  left: 0; top: 0; bottom: 0;
  width: 3px;
  transition: background 0.3s;
}

/* color themes per node type */
.node-inner.t-input  { border-color: rgba(0,212,255,0.2); }
.node-inner.t-input::before  { background: var(--cyan); }
.node-inner.t-encode { border-color: rgba(124,106,247,0.25); }
.node-inner.t-encode::before { background: var(--accent); }
.node-inner.t-vector { border-color: rgba(124,106,247,0.2); }
.node-inner.t-vector::before { background: var(--accent); }
.node-inner.t-data   { border-color: rgba(255,180,0,0.2); }
.node-inner.t-data::before   { background: var(--amber); }
.node-inner.t-split  { border-color: rgba(255,180,0,0.2); }
.node-inner.t-split::before  { background: var(--amber); }
.node-inner.t-train  { border-color: rgba(255,180,0,0.25); }
.node-inner.t-train::before  { background: var(--amber); }
.node-inner.t-model  { border-color: rgba(255,110,180,0.25); }
.node-inner.t-model::before  { background: var(--pink); }
.node-inner.t-pred   { border-color: rgba(0,255,157,0.2); }
.node-inner.t-pred::before   { background: var(--green); }
.node-inner.t-score  { border-color: rgba(0,255,157,0.25); }
.node-inner.t-score::before  { background: var(--green); }
.node-inner.t-level  { border-color: rgba(0,255,157,0.35); }
.node-inner.t-level::before  { background: var(--green); }

.node-inner.active {
  box-shadow: 0 0 36px rgba(124,106,247,0.2) !important;
}

.node-head {
  padding: 14px 20px 12px 22px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.node-icon {
  font-size: 18px;
  width: 32px;
  text-align: center;
  flex-shrink: 0;
}
.node-title {
  font-family: var(--display);
  font-size: 20px;
  letter-spacing: 0.1em;
  color: var(--white);
  line-height: 1;
  flex: 1;
}
.node-chip {
  font-size: 8px;
  letter-spacing: 0.15em;
  padding: 3px 10px;
  border-radius: 20px;
  border: 1px solid;
  text-transform: uppercase;
  flex-shrink: 0;
}
.chip-cyan  { color: var(--cyan);  border-color: rgba(0,212,255,0.35);  background: rgba(0,212,255,0.06); }
.chip-purple{ color: var(--accent);border-color: rgba(124,106,247,0.4); background: rgba(124,106,247,0.07); }
.chip-amber { color: var(--amber); border-color: rgba(255,180,0,0.35);  background: rgba(255,180,0,0.06); }
.chip-pink  { color: var(--pink);  border-color: rgba(255,110,180,0.35);background: rgba(255,110,180,0.06); }
.chip-green { color: var(--green); border-color: rgba(0,255,157,0.35);  background: rgba(0,255,157,0.06); }

.node-body {
  padding: 0 20px 14px 22px;
  display: none;
}
.node-body.open { display: block; }
.node-desc {
  font-size: 11px;
  font-family: var(--sans);
  font-weight: 300;
  color: var(--textdim);
  line-height: 1.7;
  margin-bottom: 10px;
}

/* encode table */
.encode-table {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
.enc-pill {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 10px;
  padding: 4px 10px;
  background: var(--bg3);
  border: 1px solid var(--dim);
  border-radius: 2px;
}
.enc-from { color: var(--textdim); }
.enc-arrow { color: var(--accent); }
.enc-to { color: var(--white); font-weight: 500; }

/* feature vector */
.fvec {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
}
.fv-item {
  font-size: 9px;
  padding: 4px 8px;
  border-radius: 2px;
  background: var(--bg3);
  border: 1px solid var(--dim);
  color: var(--textdim);
  letter-spacing: 0.05em;
  transition: all 0.3s;
}
.fv-item.active-fv {
  color: var(--accent);
  border-color: rgba(124,106,247,0.4);
  background: rgba(124,106,247,0.08);
}

/* split bar */
.split-bar {
  display: flex;
  height: 12px;
  border-radius: 2px;
  overflow: hidden;
  gap: 2px;
  margin-top: 4px;
}
.split-train {
  background: var(--amber);
  opacity: 0.8;
  flex: 8;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 8px;
  color: var(--bg);
  font-weight: 600;
  letter-spacing: 0.1em;
}
.split-test {
  background: rgba(255,180,0,0.3);
  flex: 2;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 8px;
  color: var(--amber);
  letter-spacing: 0.1em;
}

/* tree visual */
.tree-row {
  display: flex;
  gap: 4px;
  margin-top: 6px;
  flex-wrap: wrap;
}
.tree-block {
  width: 20px; height: 20px;
  background: rgba(255,180,0,0.15);
  border: 1px solid rgba(255,180,0,0.3);
  border-radius: 2px;
  font-size: 7px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--amber);
  transition: background 0.3s;
}
.tree-block.lit {
  background: rgba(255,180,0,0.4);
  border-color: var(--amber);
}

/* model stats */
.stats-row {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}
.stat-box {
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.stat-val {
  font-family: var(--display);
  font-size: 24px;
  color: var(--pink);
  line-height: 1;
}
.stat-key {
  font-size: 8px;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--textdim);
}

/* risk level gauge */
.risk-gauge {
  display: flex;
  gap: 8px;
  margin-top: 4px;
}
.gauge-seg {
  flex: 1;
  height: 28px;
  border-radius: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 9px;
  letter-spacing: 0.15em;
  font-weight: 500;
  border: 1px solid;
  transition: all 0.3s;
}
.gs-low    { background: rgba(0,255,157,0.08);  border-color: rgba(0,255,157,0.3);  color: var(--green); }
.gs-med    { background: rgba(255,180,0,0.08);  border-color: rgba(255,180,0,0.3);  color: var(--amber); }
.gs-high   { background: rgba(255,64,96,0.08);  border-color: rgba(255,64,96,0.3);  color: var(--red);   }
.gs-low.lit  { background: rgba(0,255,157,0.2);  box-shadow: 0 0 12px rgba(0,255,157,0.2); }
.gs-med.lit  { background: rgba(255,180,0,0.2);  box-shadow: 0 0 12px rgba(255,180,0,0.2); }
.gs-high.lit { background: rgba(255,64,96,0.2);  box-shadow: 0 0 12px rgba(255,64,96,0.2); }

/* ── ARROW ── */
.arrow {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
  max-width: 620px;
  position: relative;
  height: 36px;
  opacity: 0;
  animation: fadein 0.4s ease both;
}
.arrow-stem {
  width: 1px;
  flex: 1;
  background: var(--mid);
  position: relative;
  overflow: visible;
}
.arrow-head {
  width: 0; height: 0;
  border-left: 5px solid transparent;
  border-right: 5px solid transparent;
  border-top: 7px solid var(--mid);
}
.arrow-tag {
  position: absolute;
  left: calc(50% + 10px);
  top: 50%;
  transform: translateY(-50%);
  font-size: 9px;
  letter-spacing: 0.15em;
  color: var(--textdim);
  background: var(--bg);
  padding: 0 6px;
  white-space: nowrap;
  text-transform: uppercase;
}
.flow {
  position: absolute;
  top: 0; left: 50%;
  transform: translateX(-50%);
  width: 5px; height: 5px;
  border-radius: 50%;
  background: var(--accent);
  box-shadow: 0 0 6px var(--accent);
  animation: flowdown 1.8s ease-in-out infinite;
}
@keyframes flowdown {
  0%   { top:0%;   opacity:0; }
  15%  { opacity:1; }
  85%  { opacity:1; }
  100% { top:100%; opacity:0; }
}

/* ── FOOTER ── */
.footer {
  margin-top: 48px;
  padding-top: 16px;
  border-top: 1px solid var(--dim);
  display: flex;
  justify-content: space-between;
  font-size: 9px;
  letter-spacing: 0.15em;
  color: var(--textdim);
  text-transform: uppercase;
}

/* ── REPLAY BTN ── */
.ctrl {
  text-align: center;
  margin-top: 32px;
}
.replay-btn {
  background: transparent;
  border: 1px solid var(--dim);
  color: var(--textdim);
  font-family: var(--mono);
  font-size: 9px;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  padding: 8px 28px;
  border-radius: 2px;
  cursor: pointer;
  transition: all 0.2s;
  margin: 0 6px;
}
.replay-btn:hover {
  border-color: var(--accent);
  color: var(--accent);
  box-shadow: 0 0 12px rgba(124,106,247,0.15);
}
</style>
</head>
<body>
<div class="canvas">
  <div style="position: absolute; right: 24px; top: 12px; z-index: 10;">
    <button class="replay-btn" style="margin:0; padding:6px 14px;" onclick="toggleLang()" data-i18n="btn-lang">ไทย &rarr;</button>
  </div>

  <!-- HEADER -->
  <div class="hdr">
    <div class="hdr-eyebrow" data-i18n="hdr-eyebrow">// AI Pipeline Architecture</div>
    <div class="hdr-title" data-i18n="hdr-title">AI MODULE <span>DIAGRAM</span></div>
    <div class="hdr-sub" data-i18n="hdr-sub">Random Forest · Encoding → Training → Inference · Click nodes to expand</div>
  </div>

  <!-- PIPELINE -->
  <div class="pipeline" id="pipeline"></div>

  <div class="ctrl">
    <button class="replay-btn" onclick="replayAll()" data-i18n="btn-replay">↺ Replay Animation</button>
    <button class="replay-btn" onclick="expandAll()" data-i18n="btn-expand">⊞ Expand All</button>
    <button class="replay-btn" onclick="collapseAll()" data-i18n="btn-collapse">⊟ Collapse All</button>
  </div>

  <div class="footer">
    <span data-i18n="ftr-1">SENTRY AI Module · v1.0</span>
    <span data-i18n="ftr-2">RandomForestClassifier · sklearn</span>
  </div>

</div>

<script>
const langData = {
  en: {
    "hdr-eyebrow": "// AI Pipeline Architecture",
    "hdr-title": "AI MODULE <span>DIAGRAM</span>",
    "hdr-sub": "Random Forest · Encoding → Training → Inference · Click nodes to expand",
    "btn-replay": "↺ Replay Animation",
    "btn-expand": "⊞ Expand All",
    "btn-collapse": "⊟ Collapse All",
    "btn-lang": "ไทย &rarr;",
    "ftr-1": "SENTRY AI Module · v1.0",
    "ftr-2": "RandomForestClassifier · sklearn",
    
    // Phases
    "phase-input": "INPUT PHASE",
    "phase-train": "TRAINING PHASE",
    "phase-infer": "INFERENCE PHASE",
    "phase-out": "OUTPUT PHASE",

    // Arrows
    "a0": "encode",
    "a1": "feature vector [9d]",
    "a2": "load dataset",
    "a3": "80/20 stratified",
    "a4": "fit(X_train, y_train)",
    "a5": "pickle.dump()",
    "a6": "predict(X_new)",
    "a7": "score()",
    "a8": "classify()",

    "n0-title": "Raw Scan Results",
    "n0-desc": "Results from 8 Scanner modules as status string before encoding process",
    
    "n1-title": "Encoding Layer",
    "n1-desc": "Transforms categorical status to numerical values for ML model processing",
    "n1-enc1-from": "PASS", "n1-enc1-to": "0",
    "n1-enc2-from": "FAIL", "n1-enc2-to": "1",
    "n1-enc3-from": "WARNING", "n1-enc3-to": "1",
    "n1-enc4-from": "SCA count", "n1-enc4-to": "0–4",
    
    "n2-title": "Feature Vector",
    "n2-desc": "9-dimensional input array comprising 8 binary features + SCA count",
    
    "n3-title": "Dataset (CSV)",
    "n3-desc": "security_dataset.csv — 500 rows · 9 features · binary label (0=LOW, 1=HIGH) · 40%/60% distribution",
    
    "n4-title": "Train / Test Split",
    "n4-desc": "Splits dataset using stratified split to maintain label proportions in training and test sets",
    "n4-s1": "TRAIN 80%", "n4-s2": "TEST 20%",
    "n4-s3": "400 samples", "n4-s4": "100 samples · stratified",
    
    "n5-title": "Random Forest Training",
    "n5-desc": "Builds an ensemble of decision trees using bootstrap sampling · Each tree sees a random subset of features",
    
    "n6-title": "Saved Model (.pkl)",
    "n6-desc": "Model serialization via pickle — loads once at startup for immediate inference without retraining",
    "n6-k1": "Accuracy", "n6-k2": "CV Score", "n6-k3": "Estimators", "n6-k4": "Features",
    
    "n7-title": "Prediction Phase",
    "n7-desc": "Accepts feature vector from new scan → all trees vote → majority vote → label + probability",
    
    "n8-title": "Risk Score Calculation",
    "n8-desc": "Rule-based scoring combined with ML confidence: TLS FAIL+30, Headers FAIL+20, ... max 100 points",
    
    "n9-title": "Risk Level Classification",
    "n9-desc": "Categorizes risk into 3 levels based on system specification thresholds",
    "n9-g1": "LOW  &lt;30", "n9-g2": "MEDIUM 30–69", "n9-g3": "HIGH ≥70"
  },
  th: {
    "hdr-eyebrow": "// สถาปัตยกรรมไปป์ไลน์ AI",
    "hdr-title": "โมดูลระบบ AI <span>(AI MODULE)</span>",
    "hdr-sub": "Random Forest · แปลงข้อมูล → ฝึกสอน → วิเคราะห์ · คลิกที่โหนดเพื่อดูรายละเอียด",
    "btn-replay": "↺ เล่นอนิเมชันซ้ำ",
    "btn-expand": "⊞ ขยายทั้งหมด",
    "btn-collapse": "⊟ ย่อทั้งหมด",
    "btn-lang": "&larr; EN",
    "ftr-1": "โมดูล AI สำหรับ SENTRY · v1.0",
    "ftr-2": "RandomForestClassifier · sklearn",
    
    // Phases
    "phase-input": "ขั้นตอนรับข้อมูล",
    "phase-train": "ขั้นตอนฝึกสอนโมเดล",
    "phase-infer": "ขั้นตอนการทำนายผล",
    "phase-out": "ขั้นตอนประเมินผลลัพธ์",

    // Arrows
    "a0": "encode ฟอร์แมต",
    "a1": "เตรียม feature vector [9d]",
    "a2": "ดึง dataset เรียนรู้",
    "a3": "แบ่งสัดส่วน 80/20",
    "a4": "ฟิตโมเดล fit(X_train, y_train)",
    "a5": "บันทึก pickle.dump()",
    "a6": "พยากรณ์ predict(X_new)",
    "a7": "รวบรวมคะแนน score()",
    "a8": "จัดเกรด classify()",

    "n0-title": "ข้อมูลสแกนเบื้องต้น",
    "n0-desc": "ผลลัพธ์ดิบจาก Scanner ทั้ง 8 ตัว ในรูปแบบข้อความดิบ (String) ก่อนเข้าสู่กระบวนการเตรียมข้อมูลตาราง",
    
    "n1-title": "เลเยอร์แปลงข้อมูล (Encoding)",
    "n1-desc": "ปรับเปลี่ยนสถานะสแกนเนอร์ให้เป็นตัวเลข เพื่อให้โมเดลคณิตศาสตร์ ML นำไปคำนวณและประมวลผลต่อได้",
    "n1-enc1-from": "ผ่าน", "n1-enc1-to": "0",
    "n1-enc2-from": "ไม่ผ่าน", "n1-enc2-to": "1",
    "n1-enc3-from": "คำเตือน", "n1-enc3-to": "1",
    "n1-enc4-from": "จำนวนซอฟต์แวร์เสี่ยง", "n1-enc4-to": "0–4",
    
    "n2-title": "ชุดเวกเตอร์ข้อมูล (Feature Vector)",
    "n2-desc": "กลุ่มตัวเลขสร้างอาร์เรย์ 9 มิติ ประกอบไปด้วยคะแนนความเสี่ยงสแกนเนอร์ 8 ตัว + จำนวนชุดตรวจซอฟต์แวร์",
    
    "n3-title": "ชุดข้อมูลเรียนรู้ (Dataset)",
    "n3-desc": "ไฟล์จัดเก็บแม่แบบ security_dataset.csv — มี 500 กรณีการวิเคราะห์ · ประกอบไว้ 9 ประเภทผล · รูปแบบป้ายกำกับประมวลสำเร็จ 0=LOW, 1=HIGH",
    
    "n4-title": "แบ่งส่วน ข้อมูลเรียนและทดสอบ",
    "n4-desc": "กระจายชุดข้อมูลด้วยฟังก์ชัน Stratified Split เพื่อช่วยคงระดับสัดส่วนของตัวอย่างให้สมดุลเสมอระหว่างห้องเรียนและห้องทดสอบ",
    "n4-s1": "ชุดการเรียนรู้ (TRAIN) 80%", "n4-s2": "ชุดทดสอบ (TEST) 20%",
    "n4-s3": "400 ชุดตัวอย่าง", "n4-s4": "100 ชุดตัวอย่าง · แบ่งเฉลี่ยสมดุล",
    
    "n5-title": "ฝึกสอนด้วย Random Forest",
    "n5-desc": "สร้างกลุ่มทีมจำลองต้นไม้ตัดสินใจ (Decision Trees) จำนวนมหาศาลผ่านกระบวนการ Bootstrap แตกกิ่งเพื่อทายผลแบบไม่จำเจ",
    
    "n6-title": "จัดเก็บความรู้เชิงโมเดลถาวร (.pkl)",
    "n6-desc": "อัดข้อมูลความสำเร็จจากโมเดลลงไฟล์ Pickle — โหลดเข้าระบบ API ครั้งเดียว ใช้งานทำนายได้รวดเร็วทันใจตลอดเวลา",
    "n6-k1": "ความแม่นยำสูง", "n6-k2": "คะแนนเฉลี่ย CV", "n6-k3": "ปริมาณต้นไม้โหวต", "n6-k4": "ชนิดฟีเจอร์",
    
    "n7-title": "กระบวนการประมวลการทำนายผล",
    "n7-desc": "นำคะแนนเวกเตอร์สดๆเทียบเข้าไปในต้นไม้ทุกต้น ทำการลงคะแนน (majority vote) ร่วมกัน → ส่งข้อมูลผลลัพธ์สุดท้ายพร้อมเปอร์เซ็นต์",
    
    "n8-title": "คำนวณความเสี่ยงขั้นสุดท้าย (Risk Calculation)",
    "n8-desc": "นำเกณฑ์กฎ Rule Base บวกเข้าไปตีบวกค่าด้วย : เช่นระบบ TLS ตกให้บวก +30, ระบบขอบ Headers ตกปรับ +20 (ให้เต็ม Max 100)",
    
    "n9-title": "จำแนกเกรดความเสี่ยงสุดท้ายบนบอร์ดหน้าต่าง",
    "n9-desc": "แบ่งเกรดคะแนนความเสี่ยงให้เป็น 3 เฉดสีสากล โดยอ้างอิงตามเกณฑ์ตัดผ่าน Threshold ข้อกำหนดขั้นสูงของแพลตฟอร์มที่ระบุเอาไว้",
    "n9-g1": "ต่ำ (LOW) &lt;30", "n9-g2": "ปานกลาง (MEDIUM) 30–69", "n9-g3": "อันตรายลิบลิ่ว (HIGH) ≥70"
  }
};

let currentLang = 'en';

window.toggleLang = function() {
  currentLang = currentLang === 'en' ? 'th' : 'en';
  renderLang();
};

function renderLang() {
  const texts = langData[currentLang];
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (texts[key]) el.innerHTML = texts[key];
  });
}

const NODES = [
  {
    phaseKey: 'phase-input', phaseClass: 'phase-input',
    type: 't-input', icon: '📡', chip: 'INPUT', chipClass: 'chip-cyan',
    extra: null, arrowTagKey: null,
  },
  {
    phaseKey: null,
    type: 't-encode', icon: '🔢', chip: 'TRANSFORM', chipClass: 'chip-purple',
    extra: 'encode', arrowTagKey: 'a0',
  },
  {
    phaseKey: null,
    type: 't-vector', icon: '📐', chip: 'VECTOR', chipClass: 'chip-purple',
    extra: 'vector', arrowTagKey: 'a1',
  },
  {
    phaseKey: 'phase-train', phaseClass: 'phase-train',
    type: 't-data', icon: '🗄', chip: 'DATA', chipClass: 'chip-amber',
    extra: null, arrowTagKey: 'a2',
  },
  {
    phaseKey: null,
    type: 't-split', icon: '✂️', chip: 'SPLIT', chipClass: 'chip-amber',
    extra: 'split', arrowTagKey: 'a3',
  },
  {
    phaseKey: null,
    type: 't-train', icon: '🌲', chip: 'TRAIN', chipClass: 'chip-amber',
    extra: 'trees', arrowTagKey: 'a4',
  },
  {
    phaseKey: null,
    type: 't-model', icon: '💾', chip: 'MODEL', chipClass: 'chip-pink',
    extra: 'stats', arrowTagKey: 'a5',
  },
  {
    phaseKey: 'phase-infer', phaseClass: 'phase-infer',
    type: 't-pred', icon: '🔮', chip: 'PREDICT', chipClass: 'chip-green',
    extra: null, arrowTagKey: 'a6',
  },
  {
    phaseKey: 'phase-out', phaseClass: 'phase-out',
    type: 't-score', icon: '📊', chip: 'SCORING', chipClass: 'chip-green',
    extra: null, arrowTagKey: 'a7',
  },
  {
    phaseKey: null,
    type: 't-level', icon: '🚦', chip: 'OUTPUT', chipClass: 'chip-green',
    extra: 'gauge', arrowTagKey: 'a8',
  },
];

const EXTRA = {
  encode: () => `
    <div class="encode-table">
      <div class="enc-pill"><span class="enc-from" data-i18n="n1-enc1-from"></span><span class="enc-arrow">→</span><span class="enc-to" data-i18n="n1-enc1-to"></span></div>
      <div class="enc-pill"><span class="enc-from" data-i18n="n1-enc2-from"></span><span class="enc-arrow">→</span><span class="enc-to" data-i18n="n1-enc2-to"></span></div>
      <div class="enc-pill"><span class="enc-from" data-i18n="n1-enc3-from"></span><span class="enc-arrow">→</span><span class="enc-to" data-i18n="n1-enc3-to"></span></div>
      <div class="enc-pill"><span class="enc-from" data-i18n="n1-enc4-from"></span><span class="enc-arrow">→</span><span class="enc-to" data-i18n="n1-enc4-to"></span></div>
    </div>`,

  vector: () => {
    const fields = ['tls','headers','cookies','http_methods','redirect','csrf','csp','dir_listing','sca_vulns'];
    return `<div class="fvec" id="fvec">${fields.map((f,i)=>`<div class="fv-item" id="fv${i}">${f}</div>`).join('')}</div>`;
  },

  split: () => `
    <div class="split-bar">
      <div class="split-train" data-i18n="n4-s1"></div>
      <div class="split-test" data-i18n="n4-s2"></div>
    </div>
    <div style="display:flex;justify-content:space-between;margin-top:4px;font-size:9px;color:var(--textdim)">
      <span data-i18n="n4-s3"></span><span data-i18n="n4-s4"></span>
    </div>`,

  trees: () => {
    let html = '<div class="tree-row" id="treeRow">';
    for(let i=0;i<20;i++) html += `<div class="tree-block" id="tb${i}">T${i+1}</div>`;
    html += '</div><div style="font-size:9px;color:var(--textdim);margin-top:6px">100 estimators · max_depth=6 · random_state=42</div>';
    return html;
  },

  stats: () => `
    <div class="stats-row">
      <div class="stat-box"><div class="stat-val">96%</div><div class="stat-key" data-i18n="n6-k1"></div></div>
      <div class="stat-box"><div class="stat-val">98.2%</div><div class="stat-key" data-i18n="n6-k2"></div></div>
      <div class="stat-box"><div class="stat-val">100</div><div class="stat-key" data-i18n="n6-k3"></div></div>
      <div class="stat-box"><div class="stat-val">9</div><div class="stat-key" data-i18n="n6-k4"></div></div>
    </div>`,

  gauge: () => `
    <div class="risk-gauge" id="riskGauge">
      <div class="gauge-seg gs-low"  onclick="litGauge('low', event)" data-i18n="n9-g1"></div>
      <div class="gauge-seg gs-med"  onclick="litGauge('med', event)" data-i18n="n9-g2"></div>
      <div class="gauge-seg gs-high" onclick="litGauge('high', event)" data-i18n="n9-g3"></div>
    </div>`,
};

window.litGauge = function(which, e) {
  if (e) e.stopPropagation();
  document.querySelectorAll('.gauge-seg').forEach(g => g.classList.remove('lit'));
  const map = {low:'.gs-low',med:'.gs-med',high:'.gs-high'};
  document.querySelector(map[which])?.classList.add('lit');
}

// Build pipeline
function buildPipeline() {
  const container = document.getElementById('pipeline');
  container.innerHTML = '';
  const texts = langData[currentLang];

  NODES.forEach((n, i) => {
    const delay = i * 80;

    if (n.phaseKey) {
      const pl = document.createElement('div');
      pl.className = `phase-label ${n.phaseClass}`;
      pl.style.animationDelay = delay + 'ms';
      pl.setAttribute('data-i18n', n.phaseKey);
      pl.innerHTML = texts[n.phaseKey];
      container.appendChild(pl);
    }

    if (i > 0) {
      const aw = document.createElement('div');
      aw.className = 'arrow';
      aw.style.animationDelay = delay + 'ms';
      aw.innerHTML = `
        <div class="arrow-stem">
          <div class="flow"></div>
          ${n.arrowTagKey ? `<div class="arrow-tag" data-i18n="${n.arrowTagKey}">${texts[n.arrowTagKey]}</div>` : ''}
        </div>
        <div class="arrow-head"></div>`;
      container.appendChild(aw);
    }

    const nd = document.createElement('div');
    nd.className = 'node';
    nd.style.animationDelay = delay + 'ms';
    nd.id = 'node' + i;

    const extraHTML = n.extra && EXTRA[n.extra] ? EXTRA[n.extra]() : '';

    nd.innerHTML = `
      <div class="node-inner ${n.type}" onclick="toggleNode(${i})">
        <div class="node-head">
          <div class="node-icon">${n.icon}</div>
          <div class="node-title" data-i18n="n${i}-title">${texts['n'+i+'-title']}</div>
          <div class="node-chip ${n.chipClass}">${n.chip}</div>
        </div>
        <div class="node-body" id="body${i}">
          <div class="node-desc" data-i18n="n${i}-desc">${texts['n'+i+'-desc']}</div>
          ${extraHTML}
        </div>
      </div>`;
    container.appendChild(nd);
  });

  // Add lang values to nested elements inside extraHTML
  renderLang();

  // animate trees after render
  setTimeout(() => {
    for(let i=0;i<20;i++){
      const tb = document.getElementById('tb'+i);
      if(tb) setTimeout(()=>tb.classList.add('lit'), i*50);
    }
  }, 2000);

  // animate fvec
  setTimeout(() => {
    for(let i=0;i<9;i++){
      const fv = document.getElementById('fv'+i);
      if(fv) setTimeout(()=>fv.classList.add('active-fv'), i*100);
    }
  }, 1200);
}

window.toggleNode = function(i) {
  const body = document.getElementById('body' + i);
  const inner = body?.closest('.node-inner');
  if (!body) return;
  const isOpen = body.classList.contains('open');
  body.classList.toggle('open', !isOpen);
  inner?.classList.toggle('active', !isOpen);
}

window.expandAll = function() {
  NODES.forEach((_, i) => {
    const body = document.getElementById('body' + i);
    const inner = body?.closest('.node-inner');
    body?.classList.add('open');
    inner?.classList.add('active');
  });
}

window.collapseAll = function() {
  NODES.forEach((_, i) => {
    const body = document.getElementById('body' + i);
    const inner = body?.closest('.node-inner');
    body?.classList.remove('open');
    inner?.classList.remove('active');
  });
}

window.replayAll = function() {
  buildPipeline();
}

buildPipeline();
</script>
</body>
</html>
