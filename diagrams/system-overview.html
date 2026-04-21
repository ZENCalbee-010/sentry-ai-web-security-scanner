<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SENTRY — System Architecture</title>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&family=Bebas+Neue&family=IBM+Plex+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<style>
:root {
  --bg:      #060a0f;
  --bg2:     #0b1219;
  --accent:  #00d4ff;
  --accent2: #00ff9d;
  --amber:   #ffb400;
  --red:     #ff4060;
  --dim:     #1a2a35;
  --mid:     #2a4a5a;
  --text:    #b8d8e8;
  --textdim: #4a7080;
  --white:   #e8f4f8;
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
  cursor: default;
}

/* grid bg */
body::before {
  content: '';
  position: fixed; inset: 0;
  background-image:
    linear-gradient(rgba(0,212,255,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0,212,255,0.03) 1px, transparent 1px);
  background-size: 32px 32px;
  pointer-events: none;
  z-index: 0;
}

.canvas {
  position: relative;
  z-index: 1;
  max-width: 860px;
  margin: 0 auto;
  padding: 40px 24px 60px;
}

/* ── HEADER ── */
.hdr {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 40px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--dim);
}
.hdr-title {
  font-family: var(--display);
  font-size: 42px;
  letter-spacing: 0.1em;
  color: var(--white);
  line-height: 1;
}
.hdr-title span { color: var(--accent); }
.hdr-sub {
  font-size: 10px;
  color: var(--textdim);
  letter-spacing: 0.3em;
  text-transform: uppercase;
  margin-top: 4px;
}
.hdr-meta {
  text-align: right;
  font-size: 9px;
  color: var(--textdim);
  letter-spacing: 0.15em;
  line-height: 2;
}

/* ── DIAGRAM ── */
.diagram {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0;
  position: relative;
}

/* ── NODE ── */
.node {
  position: relative;
  width: 100%;
  max-width: 560px;
  opacity: 0;
  transform: translateY(12px);
  transition: opacity 0.5s, transform 0.5s;
}
.node.visible { opacity: 1; transform: translateY(0); }

.node-box {
  background: var(--bg2);
  border: 1px solid var(--dim);
  border-radius: 3px;
  padding: 14px 22px;
  display: flex;
  align-items: center;
  gap: 16px;
  cursor: pointer;
  transition: border-color 0.25s, box-shadow 0.25s, background 0.25s;
  position: relative;
  overflow: hidden;
}
.node-box::before {
  content: '';
  position: absolute;
  left: 0; top: 0; bottom: 0;
  width: 3px;
  background: var(--accent);
  opacity: 0;
  transition: opacity 0.25s;
}
.node-box:hover { border-color: var(--accent); box-shadow: 0 0 20px rgba(0,212,255,0.1); background: #0d1820; }
.node-box:hover::before { opacity: 1; }
.node-box.active { border-color: var(--accent); box-shadow: 0 0 30px rgba(0,212,255,0.15); background: #0d1820; }
.node-box.active::before { opacity: 1; }

/* layer colors */
.node-box.layer-user   { border-color: rgba(0,255,157,0.3); }
.node-box.layer-user::before   { background: var(--accent2); }
.node-box.layer-front  { border-color: rgba(0,212,255,0.25); }
.node-box.layer-front::before  { background: var(--accent); }
.node-box.layer-api    { border-color: rgba(0,212,255,0.25); }
.node-box.layer-api::before    { background: var(--accent); }
.node-box.layer-scan   { border-color: rgba(255,180,0,0.25); }
.node-box.layer-scan::before   { background: var(--amber); }
.node-box.layer-norm   { border-color: rgba(0,212,255,0.2); }
.node-box.layer-norm::before   { background: var(--accent); }
.node-box.layer-ml     { border-color: rgba(0,255,157,0.3); }
.node-box.layer-ml::before     { background: var(--accent2); }
.node-box.layer-out    { border-color: rgba(0,255,157,0.4); }
.node-box.layer-out::before    { background: var(--accent2); }

.node-icon {
  font-size: 20px;
  width: 36px;
  text-align: center;
  flex-shrink: 0;
  filter: drop-shadow(0 0 6px rgba(0,212,255,0.4));
}
.node-content { flex: 1; }
.node-label {
  font-family: var(--display);
  font-size: 18px;
  letter-spacing: 0.12em;
  color: var(--white);
  line-height: 1;
}
.node-desc {
  font-size: 10px;
  color: var(--textdim);
  letter-spacing: 0.1em;
  margin-top: 3px;
  font-family: var(--sans);
  font-weight: 300;
}
.node-badge {
  font-size: 9px;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  padding: 3px 10px;
  border-radius: 2px;
  border: 1px solid;
  flex-shrink: 0;
}
.badge-layer { color: var(--accent); border-color: rgba(0,212,255,0.3); background: rgba(0,212,255,0.05); }
.badge-ai    { color: var(--accent2); border-color: rgba(0,255,157,0.3); background: rgba(0,255,157,0.05); }
.badge-out   { color: var(--amber); border-color: rgba(255,180,0,0.3); background: rgba(255,180,0,0.05); }

/* ── SCANNER CLUSTER ── */
.scanner-cluster {
  width: 100%;
  max-width: 560px;
  background: var(--bg2);
  border: 1px solid rgba(255,180,0,0.2);
  border-radius: 3px;
  padding: 16px 20px;
  opacity: 0;
  transform: translateY(12px);
  transition: opacity 0.5s, transform 0.5s;
  position: relative;
}
.scanner-cluster.visible { opacity: 1; transform: translateY(0); }
.scanner-cluster::before {
  content: '';
  position: absolute; left: 0; top: 0; bottom: 0;
  width: 3px;
  background: var(--amber);
}

.cluster-title {
  font-size: 9px;
  letter-spacing: 0.3em;
  color: var(--amber);
  text-transform: uppercase;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 8px;
}
.cluster-title::after {
  content: '';
  flex: 1;
  height: 1px;
  background: rgba(255,180,0,0.2);
}

.scanner-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
}

.scanner-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 12px;
  background: rgba(255,180,0,0.03);
  border: 1px solid rgba(255,180,0,0.12);
  border-radius: 2px;
  cursor: pointer;
  transition: all 0.2s;
}
.scanner-item:hover {
  background: rgba(255,180,0,0.08);
  border-color: rgba(255,180,0,0.35);
}
.scanner-item.lit {
  background: rgba(255,180,0,0.1);
  border-color: var(--amber);
  box-shadow: 0 0 10px rgba(255,180,0,0.15);
}
.si-dot {
  width: 6px; height: 6px;
  border-radius: 50%;
  background: var(--amber);
  opacity: 0.4;
  flex-shrink: 0;
  transition: opacity 0.2s, box-shadow 0.2s;
}
.scanner-item.lit .si-dot,
.scanner-item:hover .si-dot {
  opacity: 1;
  box-shadow: 0 0 6px var(--amber);
}
.si-name {
  font-size: 11px;
  color: var(--text);
  letter-spacing: 0.06em;
}

/* ── ARROW ── */
.arrow-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
  max-width: 560px;
  padding: 2px 0;
  position: relative;
}
.arrow-line {
  width: 1px;
  height: 28px;
  background: linear-gradient(to bottom, var(--mid), var(--mid));
  position: relative;
}
.arrow-line::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  border-left: 5px solid transparent;
  border-right: 5px solid transparent;
  border-top: 7px solid var(--mid);
}
.arrow-label {
  font-size: 9px;
  color: var(--textdim);
  letter-spacing: 0.2em;
  text-transform: uppercase;
  margin-top: 3px;
  background: var(--bg);
  padding: 1px 8px;
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  left: calc(50% + 12px);
  white-space: nowrap;
}

/* animated flow dot */
.flow-dot {
  width: 6px; height: 6px;
  border-radius: 50%;
  background: var(--accent);
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
  top: 0;
  animation: flow 2s ease-in-out infinite;
  box-shadow: 0 0 6px var(--accent);
}
@keyframes flow {
  0%   { top: 0; opacity: 0; }
  20%  { opacity: 1; }
  80%  { opacity: 1; }
  100% { top: 100%; opacity: 0; }
}

/* ── TOOLTIP ── */
.tooltip {
  position: fixed;
  background: var(--bg2);
  border: 1px solid var(--accent);
  border-radius: 3px;
  padding: 12px 16px;
  font-size: 11px;
  color: var(--text);
  max-width: 260px;
  pointer-events: none;
  z-index: 100;
  opacity: 0;
  transition: opacity 0.15s;
  line-height: 1.7;
  box-shadow: 0 0 20px rgba(0,212,255,0.15);
}
.tooltip.show { opacity: 1; }
.tooltip-title {
  font-size: 10px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 6px;
  font-weight: 600;
}

/* ── LEGEND ── */
.legend {
  display: flex;
  gap: 24px;
  justify-content: center;
  margin-top: 36px;
  padding-top: 20px;
  border-top: 1px solid var(--dim);
  flex-wrap: wrap;
}
.leg-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 9px;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--textdim);
}
.leg-dot {
  width: 8px; height: 8px;
  border-radius: 50%;
}

/* ── ANIMATE BUTTON ── */
.replay-btn {
  display: block;
  margin: 24px auto 0;
  background: transparent;
  border: 1px solid var(--dim);
  color: var(--textdim);
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  padding: 8px 24px;
  border-radius: 2px;
  cursor: pointer;
  transition: all 0.2s;
}
.replay-btn:hover {
  border-color: var(--accent);
  color: var(--accent);
  box-shadow: 0 0 12px rgba(0,212,255,0.1);
}

/* ── PULSE on active ── */
@keyframes pulse-border {
  0%,100% { box-shadow: 0 0 0 0 rgba(0,212,255,0.3); }
  50%      { box-shadow: 0 0 0 6px rgba(0,212,255,0); }
}
.node-box.pulse { animation: pulse-border 1s ease-out; }

/* ── MODAL ── */
.modal-overlay {
  position: fixed; inset: 0;
  background: rgba(6, 10, 15, 0.85);
  backdrop-filter: blur(5px);
  z-index: 1000;
  display: flex; align-items: center; justify-content: center;
  opacity: 0; pointer-events: none;
  transition: opacity 0.3s ease;
}
.modal-overlay.show { opacity: 1; pointer-events: auto; }
.modal-content {
  background: var(--bg2);
  border: 1px solid var(--accent);
  border-radius: 4px;
  width: 90%; max-width: 540px;
  max-height: 85vh; overflow-y: auto;
  position: relative;
  transform: translateY(20px);
  transition: transform 0.3s ease;
  box-shadow: 0 10px 40px rgba(0,0,0,0.5), 0 0 20px rgba(0,212,255,0.1);
}
.modal-overlay.show .modal-content { transform: translateY(0); }
.modal-close {
  position: absolute; top: 16px; right: 20px;
  background: transparent; border: none;
  color: var(--textdim); font-size: 28px; line-height: 1;
  cursor: pointer; transition: color 0.2s;
  font-family: var(--sans);
}
.modal-close:hover { color: var(--white); }
.modal-header { padding: 24px 32px 16px; border-bottom: 1px solid var(--dim); }
.modal-badge { font-size: 10px; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 8px; font-weight: 600; }
.modal-title { font-family: var(--display); font-size: 32px; letter-spacing: 0.05em; color: var(--white); line-height: 1.1; }
.modal-body { padding: 0 32px 32px; font-size: 14px; color: var(--text); line-height: 1.7; font-family: var(--sans); }
.modal-body h4 { color: var(--white); margin: 24px 0 12px; font-size: 16px; font-family: var(--mono); letter-spacing: 0.05em; font-weight: 500; text-transform: uppercase; }
.modal-body p { margin-bottom: 16px; }
.modal-body ul { margin-left: 20px; margin-bottom: 16px; color: var(--textdim); }
.modal-body li { margin-bottom: 6px; }
.modal-body code { background: rgba(255,255,255,0.05); padding: 2px 6px; border-radius: 2px; font-family: var(--mono); font-size: 13px; color: var(--white); }
</style>
</head>
<body>
<div class="canvas">

  <!-- HEADER -->
  <div class="hdr">
    <div>
      <div class="hdr-title">SENT<span>RY</span></div>
      <div class="hdr-sub" data-i18n="hdr-sub">System Architecture · v1.0</div>
    </div>
    <div class="hdr-meta">
      <div><button class="lang-btn" id="langBtn" onclick="toggleLang()" data-i18n="btn-lang" style="background:transparent; border:1px solid var(--accent); color:var(--accent); padding:2px 8px; border-radius:2px; font-size:9px; font-family:var(--mono); text-transform:uppercase; cursor:pointer; margin-bottom:4px; transition:0.2s;">ไทย</button></div>
      <div data-i18n="hdr-meta-1">Random Forest Classifier</div>
      <div data-i18n="hdr-meta-2">8 Security Modules</div>
      <div data-i18n="hdr-meta-3">FastAPI Backend</div>
    </div>
  </div>

  <!-- DIAGRAM -->
  <div class="diagram" id="diagram">

    <!-- 1. USER -->
    <div class="node" data-tip="user">
      <div class="node-box layer-user" onclick="pulse(this)">
        <div class="node-icon">👤</div>
        <div class="node-content">
          <div class="node-label" data-i18n="user-label">User / Browser</div>
          <div class="node-desc" data-i18n="user-desc">Client · Initiates scan request via URL input</div>
        </div>
        <div class="node-badge badge-layer" data-i18n="bdg-client">CLIENT</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot"></div></div>
    </div>

    <!-- 2. FRONTEND -->
    <div class="node" data-tip="frontend">
      <div class="node-box layer-front" onclick="pulse(this)">
        <div class="node-icon">🖥</div>
        <div class="node-content">
          <div class="node-label" data-i18n="front-label">Frontend</div>
          <div class="node-desc" data-i18n="front-desc">HTML · CSS · JavaScript — Renders results & UI</div>
        </div>
        <div class="node-badge badge-layer" data-i18n="bdg-pres">PRESENTATION</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot"></div></div>
      <div class="arrow-label">GET /scan?url=...</div>
    </div>

    <!-- 3. FASTAPI -->
    <div class="node" data-tip="api">
      <div class="node-box layer-api" onclick="pulse(this)">
        <div class="node-icon">⚡</div>
        <div class="node-content">
          <div class="node-label" data-i18n="api-label">FastAPI Backend</div>
          <div class="node-desc" data-i18n="api-desc">Python · REST API · Request router & orchestrator</div>
        </div>
        <div class="node-badge badge-layer" data-i18n="bdg-api">API</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot"></div></div>
      <div class="arrow-label">run_all_scanners()</div>
    </div>

    <!-- 4. SCANNERS -->
    <div class="scanner-cluster" data-tip="scanners">
      <div class="cluster-title" data-i18n="scan-title">Security Scanner Modules</div>
      <div class="scanner-grid" id="scannerGrid">
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">TLS / HTTPS</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">Security Headers</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">Cookie Policy</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">HTTP Methods</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">Redirect Safety</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">CSRF Protection</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name">Content Sec. Policy</div></div>
        <div class="scanner-item" onclick="litScanner(this, event)"><div class="si-dot"></div><div class="si-name" data-i18n="scan-dir">Directory Listing</div></div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot"></div></div>
      <div class="arrow-label">PASS / FAIL / WARNING</div>
    </div>

    <!-- 5. NORMALIZATION -->
    <div class="node" data-tip="norm">
      <div class="node-box layer-norm" onclick="pulse(this)">
        <div class="node-icon">⚙️</div>
        <div class="node-content">
          <div class="node-label" data-i18n="norm-label">Result Normalization</div>
          <div class="node-desc" data-i18n="norm-desc">PASS → 0 · FAIL / WARNING → 1 · SCA count 0–4</div>
        </div>
        <div class="node-badge badge-layer" data-i18n="bdg-trans">TRANSFORM</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot"></div></div>
      <div class="arrow-label">[0,1,0,1,0,1,1,0,2]</div>
    </div>

    <!-- 6. FEATURE VECTOR -->
    <div class="node" data-tip="feature">
      <div class="node-box layer-norm" onclick="pulse(this)">
        <div class="node-icon">📐</div>
        <div class="node-content">
          <div class="node-label" data-i18n="feat-label">Feature Vector Builder</div>
          <div class="node-desc" data-i18n="feat-desc">9-dimensional input array for ML model</div>
        </div>
        <div class="node-badge badge-layer" data-i18n="bdg-pipe">PIPELINE</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot" style="background:var(--accent2);box-shadow:0 0 6px var(--accent2)"></div></div>
      <div class="arrow-label">predict()</div>
    </div>

    <!-- 7. AI MODEL -->
    <div class="node" data-tip="ml">
      <div class="node-box layer-ml" onclick="pulse(this)">
        <div class="node-icon">🤖</div>
        <div class="node-content">
          <div class="node-label" data-i18n="ml-label">AI Model — Random Forest</div>
          <div class="node-desc" data-i18n="ml-desc">100 estimators · max_depth=6 · Accuracy 96%</div>
        </div>
        <div class="node-badge badge-ai" data-i18n="bdg-ai">ML</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot" style="background:var(--accent2);box-shadow:0 0 6px var(--accent2)"></div></div>
    </div>

    <!-- 8. RISK OUTPUT -->
    <div class="node" data-tip="risk">
      <div class="node-box layer-out" onclick="pulse(this)">
        <div class="node-icon">📊</div>
        <div class="node-content">
          <div class="node-label" data-i18n="risk-label">Risk Score + Risk Level</div>
          <div class="node-desc" data-i18n="risk-desc">Score 0–100 · LOW / MEDIUM / HIGH classification</div>
        </div>
        <div class="node-badge badge-out" data-i18n="bdg-out">OUTPUT</div>
      </div>
    </div>

    <div class="arrow-wrap">
      <div class="arrow-line"><div class="flow-dot"></div></div>
      <div class="arrow-label">JSON Response</div>
    </div>

    <!-- 9. DISPLAY -->
    <div class="node" data-tip="display">
      <div class="node-box layer-front" onclick="pulse(this)">
        <div class="node-icon">🖥</div>
        <div class="node-content">
          <div class="node-label" data-i18n="disp-label">Frontend Display UI</div>
          <div class="node-desc" data-i18n="disp-desc">Renders scanner results, risk level, and AI insights</div>
        </div>
        <div class="node-badge badge-layer" data-i18n="bdg-pres">PRESENTATION</div>
      </div>
    </div>

  </div> <!-- /diagram -->

  <!-- ── LEGEND ── -->
  <div class="legend">
    <div class="leg-item"><div class="leg-dot" style="background:var(--accent)"></div> <span data-i18n="leg-core">Core Workflow</span></div>
    <div class="leg-item"><div class="leg-dot" style="background:var(--amber)"></div> <span data-i18n="leg-scan">Scanning Modules</span></div>
    <div class="leg-item"><div class="leg-dot" style="background:var(--accent2)"></div> <span data-i18n="leg-ai">AI/ML Engine</span></div>
  </div>

  <button class="replay-btn" id="replayBtn" data-i18n="btn-replay">Replay Animation</button>

</div>

<!-- ── MODAL ── -->
<div class="modal-overlay" id="modalOverlay">
  <div class="modal-content">
    <button class="modal-close" id="modalClose">&times;</button>
    <div class="modal-header">
      <div class="modal-badge" id="modalBadge">LAYER</div>
      <h2 class="modal-title" id="modalTitle">Title</h2>
    </div>
    <div class="modal-body" id="modalBody"></div>
  </div>
</div>

<!-- ── TOOLTIP ── -->
<div class="tooltip" id="tooltip">
  <div class="tooltip-title" id="ttTitle"></div>
  <div id="ttDesc"></div>
</div>

<script>
  const langData = {
    en: {
      "hdr-sub": "System Architecture · v1.0",
      "hdr-meta-1": "Random Forest Classifier",
      "hdr-meta-2": "8 Security Modules",
      "hdr-meta-3": "FastAPI Backend",
      "user-label": "User / Browser",
      "user-desc": "Client · Initiates scan request via URL input",
      "bdg-client": "CLIENT",
      "front-label": "Frontend",
      "front-desc": "HTML · CSS · JavaScript — Renders results & UI",
      "bdg-pres": "PRESENTATION",
      "api-label": "FastAPI Backend",
      "api-desc": "Python · REST API · Request router & orchestrator",
      "bdg-api": "API",
      "scan-title": "Security Scanner Modules",
      "scan-dir": "Directory Listing",
      "norm-label": "Result Normalization",
      "norm-desc": "PASS → 0 · FAIL / WARNING → 1 · SCA count 0–4",
      "bdg-trans": "TRANSFORM",
      "feat-label": "Feature Vector Builder",
      "feat-desc": "9-dimensional input array for ML model",
      "bdg-pipe": "PIPELINE",
      "ml-label": "AI Model — Random Forest",
      "ml-desc": "100 estimators · max_depth=6 · Accuracy 96%",
      "bdg-ai": "ML",
      "risk-label": "Risk Score + Risk Level",
      "risk-desc": "Score 0–100 · LOW / MEDIUM / HIGH classification",
      "bdg-out": "OUTPUT",
      "disp-label": "Frontend Display UI",
      "disp-desc": "Renders scanner results, risk level, and AI insights",
      "leg-core": "Core Workflow",
      "leg-scan": "Scanning Modules",
      "leg-ai": "AI/ML Engine",
      "btn-replay": "Replay Animation",
      "btn-lang": "ไทย &rarr;",
      
      // Tips
      "tip-user-title": "USER LAYER", "tip-user-desc": "The end-user or security analyst interacting with the SENTRY web interface to initiate a security scan.",
      "tip-front-title": "PRESENTATION LAYER", "tip-front-desc": "The HTML/CSS/JS frontend that displays the dashboard, manages state, and visualizes the scan results.",
      "tip-api-title": "API GATEWAY", "tip-api-desc": "The FastAPI application that receives requests, validates input, and orchestrates the various security scanning modules.",
      "tip-scanners-title": "SECURITY MODULES", "tip-scanners-desc": "8 specialized modules that perform active testing against the target URL, checking configurations and known vulnerabilities.",
      "tip-norm-title": "DATA ENGINEERING", "tip-norm-desc": "Converts the raw pass/fail/warning results from the scanners into numerical format (e.g., 0 for PASS, 1 for FAIL) for machine learning consumption.",
      "tip-feature-title": "PIPELINE LAYER", "tip-feature-desc": "Assembles the normalized data into a fixed-length 9-dimensional feature vector required by the ML model.",
      "tip-ml-title": "AI/ML MODEL", "tip-ml-desc": "A trained Random Forest Classifier that analyzes the feature vector to determine complex risk patterns across multiple vulnerabilities.",
      "tip-risk-title": "OUTPUT LAYER", "tip-risk-desc": "The final prediction including a probability score (0-100) and a categorical severity level (LOW, MEDIUM, HIGH).",
      "tip-display-title": "USER INTERFACE", "tip-display-desc": "The final step where raw data and AI insights are rendered into readable UI and actionable results on the dashboard.",
      
      // Details Modal
      "mod-user-badge": "CLIENT LAYER", "mod-user-title": "User / Browser", "mod-user-body": "<p>The entry point of the SENTRY system. End-users (Security Analysts, Developers, System Administrators) interact with the platform through a streamlined modern web interface.</p><h4>Responsibilities</h4><ul><li>Input the target URL to be scanned.</li><li>Review high-level dashboards and risk levels.</li><li>Drill down into specific vulnerabilities and remediation steps.</li></ul><p>This layer ensures that complex security data is accessible without requiring deep command-line expertise.</p>",
      "mod-frontend-badge": "PRESENTATION LAYER", "mod-frontend-title": "Frontend Interface", "mod-frontend-body": "<p>The presentation layer built using Next.js/React or Vanilla JS, tailored for displaying security analytics in real-time.</p><h4>Key Features</h4><ul><li><strong>State Management:</strong> Maintains the status of ongoing scans (Pending, Scanning, Completed).</li><li><strong>Visualization:</strong> Renders graphs, risk score dials, and vulnerability lists.</li><li><strong>Responsiveness:</strong> Adapts to different screen sizes for accessibility on the go.</li></ul><p>Communicates asynchronously with the backend via REST endpoints to fetch data seamlessly without page reloads.</p>",
      "mod-api-badge": "API GATEWAY", "mod-api-title": "FastAPI Backend", "mod-api-body": "<p>The core orchestration layer of the system. Built on Python's FastAPI framework, providing a high-performance asynchronous REST API.</p><h4>Core Functions</h4><ul><li><strong>Routing:</strong> Receives <code>GET /scan?url=...</code> requests and delegates them to internal processors.</li><li><strong>Validation:</strong> Ensures inputs are valid, well-formed URLs, mitigating SSRF and injection risks.</li><li><strong>Orchestration:</strong> Triggers the parallel execution of 8 security scanning modules for optimal performance.</li><li><strong>Integration:</strong> Passes raw data through normalization and into the ML Pipeline.</li></ul>",
      "mod-scanners-badge": "SECURITY MODULES", "mod-scanners-title": "Active Scanning Cluster", "mod-scanners-body": "<p>A cluster of 8 highly specialized heuristic security scanning modules that perform active testing against the target environment.</p><h4>Modules Breakdown</h4><ul><li><strong>TLS/HTTPS:</strong> Checks certificate validity, TLS versions, and mixed content.</li><li><strong>Security Headers:</strong> Looks for HSTS, X-Frame-Options, X-Content-Type-Options.</li><li><strong>Cookie Policy:</strong> Inspects Secure, HttpOnly, and SameSite attributes.</li><li><strong>HTTP Methods:</strong> Tests for dangerous allowed methods (PUT, DELETE, TRACE).</li><li><strong>Redirect Safety:</strong> Checks for Open Redirect vulnerabilities.</li><li><strong>CSRF Protection:</strong> Analyzes tokens and anti-forgery mechanisms.</li><li><strong>Content Security Policy:</strong> Evaluates CSP robustness against XSS.</li><li><strong>Directory Listing:</strong> Scans for exposed directory indexes.</li></ul><p>Output from these modules is binary or categorical (PASS, FAIL, WARNING).</p>",
      "mod-norm-badge": "DATA ENGINEERING", "mod-norm-title": "Result Normalization", "mod-norm-body": "<p>Machine Learning models cannot natively process raw string outputs like \"PASS\" or \"FAIL\". The normalizer translates security scan results into strict numerical data.</p><h4>Transformation Logic</h4><ul><li><code>PASS</code> &rarr; 0 (No Risk)</li><li><code>FAIL</code> or <code>WARNING</code> &rarr; 1 (Risk Present)</li><li>Complex metrics (like SCA package counts) are mapped to continuous integer formats.</li></ul><p>This strict formatting acts as a data pipeline sanitization step, preventing malformed data from crashing the AI Engine.</p>",
      "mod-feature-badge": "PIPELINE LAYER", "mod-feature-title": "Feature Vector Builder", "mod-feature-body": "<p>Constructs the highly specific input array required by the Artificial Intelligence model.</p><h4>Feature Composition</h4><p>The normalized values are structured into an exact 9-dimensional vector, where each index corresponds directly to a specific scanner's output.</p><ul><li>Example: <code>[1, 0, 1, 0, 1, 1, 0, 0, 2]</code></li></ul><p>Consistency in this layer is critical; if the order of features changes, the Random Forest model will misinterpret the data, leading to completely incorrect risk probabilities.</p>",
      "mod-ml-badge": "AI/ML MODEL", "mod-ml-title": "Random Forest Classifier", "mod-ml-body": "<p>The brain of SENTRY. A state-of-the-art ensemble learning algorithm trained on thousands of combinations of web vulnerabilities.</p><h4>Model Architecture</h4><ul><li><strong>Algorithm:</strong> Random Forest Classifier (Scikit-Learn).</li><li><strong>Hyperparameters:</strong> 100 decision trees (estimators), maximum depth of 6 to prevent overfitting.</li><li><strong>Accuracy:</strong> ~96% on validation sets.</li></ul><p>Instead of relying on simple addition to calculate risk, the model intelligently weighs combinations. For example, a missing CSP might be a medium risk on its own, but when combined with exposed CSRF endpoints, the predicted risk score increases exponentially.</p>",
      "mod-risk-badge": "OUTPUT LAYER", "mod-risk-title": "Risk Score & Level Generation", "mod-risk-body": "<p>Translates the mathematical output of the AI model into human-actionable intelligence.</p><h4>Output Metrics</h4><ul><li><strong>Probability Score:</strong> Extracts the <code>predict_proba()</code> confidence index from the model to yield a percentage (0-100%).</li><li><strong>Risk Level:</strong> Categorizes the score into actionable tiers (e.g., 0-39% LOW, 40-74% MEDIUM, 75-100% HIGH).</li></ul><p>This final risk package is bundled into a JSON response along with the raw scanner data to be transmitted back to the frontend.</p>",
      "mod-display-badge": "USER INTERFACE", "mod-display-title": "Results Rendering", "mod-display-body": "<p>The final destination of the data flow. The raw data and AI risk predictions are injected into the frontend interface.</p><h4>UI Components</h4><ul><li><strong>Visual Cues:</strong> Color coding (Green/Amber/Red) driven by the AI's final risk classification.</li><li><strong>Remediation Advice:</strong> Maps failed scanners to predefined, actionable advice that developers can immediately use to patch vulnerabilities.</li></ul><p>Provides a clear, print-ready, or exportable final report directly from the interface.</p>"
    },
    th: {
      "hdr-sub": "สถาปัตยกรรมระบบ · v1.0",
      "hdr-meta-1": "โมเดล Random Forest Classifier",
      "hdr-meta-2": "8 โมดูลตรวจสอบช่องโหว่",
      "hdr-meta-3": "FastAPI แบ็คเอนด์",
      "user-label": "ผู้ใช้งาน / เบราว์เซอร์",
      "user-desc": "ไคลเอนต์ · เริ่มส่งคำสั่งสแกนผ่านองค์ประกอบ URL",
      "bdg-client": "ผู้ใช้งาน",
      "front-label": "ระบบแสดงผลส่วนหน้า",
      "front-desc": "HTML · CSS · JS — เรนเดอร์ผลลัพธ์ผ่านหน้าจอ",
      "bdg-pres": "หน้าจอแสดงผล",
      "api-label": "FastAPI แบ็คเอนด์",
      "api-desc": "Python · REST API · รับและแจกจ่ายงานสแกน (Orchestrator)",
      "bdg-api": "API เกตเวย์",
      "scan-title": "โมดูลตรวจสอบความปลอดภัย",
      "scan-dir": "รายการไฟล์เซิร์ฟเวอร์",
      "norm-label": "ปรับมาตรฐานข้อมูล (Normalization)",
      "norm-desc": "ผ่าน → 0 · ไม่ผ่าน/เตือน → 1 · จำนวน SCA เริ่ม 0–4",
      "bdg-trans": "แปลงข้อมูล",
      "feat-label": "การสร้างฟีเจอร์-เวกเตอร์",
      "feat-desc": "ข้อมูลอาเรย์ 9 มิติเพื่อนำเข้าสู่โมเดล AI",
      "bdg-pipe": "ไปป์ไลน์ชุดข้อมูล",
      "ml-label": "ระบบปัญญาประดิษฐ์ AI",
      "ml-desc": "โมเดล Random Forest · แม่นยำ 96% · ลึก 6 ชั้น ต้นไม้ 100",
      "bdg-ai": "ระบบเรียนรู้ (ML)",
      "risk-label": "คำนวณคะแนน + ระดับความเสี่ยง",
      "risk-desc": "คะแนน 0–100 · จัดกลุ่ม ต่ำ / ปานกลาง / สูง",
      "bdg-out": "ผลลัพธ์ขั้นสุดท้าย",
      "disp-label": "UI แดชบอร์ดสรุปผล",
      "disp-desc": "รายงานคะแนน, ความเสี่ยงจาก AI, และวิธีแก้ระบบ",
      "leg-core": "ขั้นตอนทำงานหลัก",
      "leg-scan": "โมดูลแสกนเชิงรุก",
      "leg-ai": "ระบบประมวลผลด้วย AI",
      "btn-replay": "เล่นอนิเมชันซ้ำ",
      "btn-lang": "&larr; EN",

      // Tips
      "tip-user-title": "ระดับผู้ใช้งาน", "tip-user-desc": "ผู้ใช้งานด้านความปลอดภัย หรือนักพัฒนา กำหนด URL ที่หน้าแดชบอร์ดเพื่อให้ SENTRY ทำการประเมินเป้าหมาย",
      "tip-front-title": "ระดับส่วนหน้าการใช้งาน", "tip-front-desc": "แอปพลิเคชันรูปแบบ HTML/CSS/JS สำหรับรายงานสถานะและช่องโหว่ความเสี่ยง",
      "tip-api-title": "จุดรับส่ง API", "tip-api-desc": "รอยต่อที่ใช้เชื่อมคำสั่งของผู้ใช้งาน แล้วแปลงไปเป็นหน้าที่ให้โมดูลสแกนเนอร์จัดการทำต่อไป",
      "tip-scanners-title": "โมดูลทดสอบความเสี่ยง", "tip-scanners-desc": "ทดสอบด้วยเทคนิค Active Testing ลงบนเซิร์ฟเวอร์ปลายทางตรงๆ เช่น ทดสอบใบรับรอง SSL หรือ Session Cookie แยกกันอิสระ 8 จุดด่าน",
      "tip-norm-title": "การเตรียมข้อมูล", "tip-norm-desc": "ประมวลผลคำว่า PASS และ FAIL ให้ออกมาเป็นตัวเลขสากล (0,1) เพื่อส่งให้ระบบ AI นำไปอ่านใช้งานได้อย่างไม่ผิดปกติ",
      "tip-feature-title": "การจัดการเวกเตอร์ข้อมูล", "tip-feature-desc": "จัดแจงตัวเลขผลลัพธ์ทั้งมวลประกอบร่างเป็นอาร์เรย์ (Array) แบบ 9 ตำแหน่ง เป็นการวางรูปแบบโมเดลตั้งต้น",
      "tip-ml-title": "เซิร์ฟเวอร์กลไกคาดเดา", "tip-ml-desc": "ปัญญาประดิษฐ์สไตล์ Random Forest ซึ่งจะทำการหาข้อความเกี่ยวพันหรือ Correlation ของแต่ละช่องโหว่ที่ค้นพบ",
      "tip-risk-title": "ประมวลระดับความเสี่ยง", "tip-risk-desc": "ผันตัวเลขของ AI มาเป็นระดับความน่าจะเป็นแบบ 0 ถึง 100 เปอร์เซ็นต์ พร้อมป้ายกำกับ HIGH หรือ LOW",
      "tip-display-title": "ส่งผลลัพธ์ขึ้นจอภาพ", "tip-display-desc": "แพ็คข้อมูลผลประเมิน พร้อมข้อแนะนำกระบวนการซ่อมแซมส่งไปยัง UI แบบ Real Time เป็นอันสิ้นสุด",

      // Details Modal
      "mod-user-badge": "ระดับไคลเอนต์ปลายทาง", "mod-user-title": "ผู้ใช้งาน", "mod-user-body": "<p>จุดเริ่มต้นของระบบ SENTRY ให้ผู้ใช้ทำคำสั่งได้ตรงๆ จากเบราว์เซอร์</p><h4>หน้าที่หลัก</h4><ul><li>ป้อนเป้าหมาย (Target)</li><li>รอรายงานประมวลผลแบบละเอียด</li><li>อ่านคำอธิบายเพื่อแก้ไข Source code จริงของระบบ</li></ul><p>ถูกออกแบบไม่ให้ต้องอาศัย Command-line ใดๆ ผู้ใช้ทั่วไปเข้าถึงได้อย่างเรียบง่าย</p>",
      "mod-frontend-badge": "การนำเสนอข้อมูลหน้าเว็ป", "mod-frontend-title": "หน้าแสดงผล Frontend", "mod-frontend-body": "<p>ใช้แพลตฟอร์มการสร้างระบบอินเทอร์เฟสร่วมสมัย</p><h4>องค์ประกอบตัวชูโรง</h4><ul><li><strong>State Management:</strong> รีเฟรชสถานะได้ไม่ต้องโหลดหน้าจอใหม่</li><li><strong>Visuals:</strong> ใช้พล็อตวงกลมและหน้าปัดเข็มเพื่อชี้ระดับ</li><li><strong>Responsive:</strong> สรุปได้สวยแม้จะดูในแท็บเล็ตเล็กๆ</li></ul>",
      "mod-api-badge": "ตัวประสานข้อมูล (Gateway)", "mod-api-title": "FastAPI แบ็คเอนด์", "mod-api-body": "<p>เป็น Backend ของ Python ที่รองรับความเร็วระดับสุดยอด</p><h4>ฟังก์ชันหลักการจัดการ</h4><ul><li><strong>เส้นทางเชื่อม (Routing):</strong> ตอบสนอง API เมื่อเว็บสั่งให้แสกน <code>GET /scan</code></li><li><strong>กรองความปลอดภัย (Validation):</strong> ตัว URL ค้องถูกต้อง และไม่ทำการยิงเซิร์ฟเวอร์ Local แบบมั่วๆ</li><li><strong>แสกนเนอร์ (Orchestrator):</strong> สั่ง โมดูล 8 ตัว ทะยานออกไปเก็บค่าอย่างทันการพร้อมเพรียงกัน</li></ul>",
      "mod-scanners-badge": "ทีมล่าช่องโหว่ทางไกล", "mod-scanners-title": "กรุ๊ปโมดูลสแกนเนอร์", "mod-scanners-body": "<p>เซ็ตของโมดูลย่อยที่รับผิดชอบตรวจสอบแต่ละรูปแบบอย่างเจาะลึกเฉพาะเจาะจงลงไป</p><h4>8 ตัวสแกนเนอร์ทำอะไร?</h4><ul><li><strong>TLS/HTTPS:</strong> ดักจับ SSL ที่มั่วๆ</li><li><strong>Security Headers:</strong> เช็คช่องเปิดทางโครงสร้าง HSTS และ Frame-Options ถ่ายโอนหน้าจอ</li><li><strong>Cookie Policy:</strong> มองหาความรัดกุมของ Token เซสชัน</li><li><strong>HTTP Methods:</strong> คอยหาความเสี่ยงในการอนุญาตเปิด Method ร้ายแรงเช่น PUT เป็นต้น</li><li><strong>CSRF & CSP:</strong> เจาะลึกการป้องกัน XSS หรือช่องโหว่ Injection</li><li><strong>Directory Listing:</strong> ไฟล์หลุดไหลออกทางโฟลเดอร์ Web Root</li></ul>",
      "mod-norm-badge": "สร้างมาตรฐานบิตข้อมูล", "mod-norm-title": "แปลงค่า Normalization", "mod-norm-body": "<p>สมองของ Machine learning รับตัวอย่างข้อมูลอักษรไม่เก่ง จุดนี้เปลี่ยนอักษรให้เป็นสูตรตัวเลข</p><h4>สูตรการปรับตั้งค่า</h4><ul><li><code>ถ้าการแสกน ผ่าน ปลอดภัย</code> &rarr; ค่าจะถูกเปลี่ยนเป็น 0 ทันที</li><li><code>ถ้าการแสกนเตือนแดง ล้มเหลว</code> &rarr; แปลงเป็นค่า 1 (เพื่อความเสี่ยงให้ AI เห็นชัดๆ)</li></ul>",
      "mod-feature-badge": "ท่อส่งผ่านข้อมูล", "mod-feature-title": "ตั้งค่า Feature Vector", "mod-feature-body": "<p>รวบรวมตัวแปลที่ Normalization หมดแล้ว จัดรูปแบบลงถาดส่งต่อ</p><h4>ผลงาน</h4><p>สมมุติเอาต์พุต: <code>[1, 0, 1, 0, 1, 1, 0, 0, 2]</code></p><p>ทุกๆ แกนมิติและตัวเลขจะถูกล็อกเป้าเข้ากันพอดี หากเรียงผิดพลาด การคำนวณทั้งหมดจะเกิดหายนะและแสดงความเสี่ยงแบบเละเทะ</p>",
      "mod-ml-badge": "ส่วนมันสมองกลาง", "mod-ml-title": "พนักงานวิเคราะห์ฟังก์ชัน Random Forest", "mod-ml-body": "<p>Machine Learning Algorithm แบบฉบับคัดสรร ซึ่งผ่านการฝึกกับช่องโหว่นับหมื่นรูปแบบ</p><h4>เจาะสเปกโมเดล</h4><ul><li><strong>ประเภท:</strong> Random Forest Classifier (Scikit-Learn)</li><li><strong>กำหนดความลึก ต้นไม้:</strong> 100 กิ่งต้น / เลความลึกระดับ 6 ขีดจำกัด เพื่อกัน Overfitting</li><li><strong>อัตราความเสถียร:</strong> ~96% ไม่พลาดง่ายๆ</li></ul><p>ความสามารถพิเศษคือ มันสามารถตีค่าช่องโหว่ 3-4 จุดเล็กๆ รวมกันให้กลายเป็น 1 ช่องโหว่วิกฤติระดับ HIGH ได้ หากมันเกี่ยวพันกันและนำเข้าสู่กัน</p>",
      "mod-risk-badge": "ผลตกผลึก", "mod-risk-title": "สรุประดับความเสี่ยงจาก AI", "mod-risk-body": "<p>ตีความสิ่งที่ AI พูดว่า \"อันตราย!!\" คายกลับมาเป็นภาษาคนที่ชัดเจน</p><ul><li>ตีค่า Probability แบบอัตราส่วนคะแนนจากเปอร์เซน 1-100% เต็ม</li><li>ทำการตั้งกรอบเกรดแบ่งฝั่ง ว่าอันไหนจัดเป็น สีเขียว ปานกลาง หรือว่าต้องสั่งทีมงานแก้ทันทีแบบ สีแดง HIGH</li></ul>",
      "mod-display-badge": "จอแสดงสรุปจบ", "mod-display-title": "รายงานแพ็คเกจส่วนหน้า", "mod-display-body": "<p>สุดท้ายส่งค่า JSON มหาศาลไปยังผู้รับ สรุปทุกสกินผ่านหน้าจอ Browser</p><p>หากเป้าหมายอันตราย แพลตฟอร์มนี้จะมีคำแนะนำ (Remediation Actions) ให้แก้ Code ไปในตัวแบบทันที สั่งปริ้นออกมากางดูแก้ปัญหาได้ทันเวลา</p>"
    }
  };

  const badgeColors = { user: "var(--accent2)", frontend: "var(--accent)", api: "var(--accent)", scanners: "var(--amber)", norm: "var(--accent)", feature: "var(--accent)", ml: "var(--accent2)", risk: "var(--amber)", display: "var(--accent)" };

  let currentLang = 'en';

  const nodes = document.querySelectorAll('.node, .scanner-cluster');
  const tooltip = document.getElementById('tooltip');
  const ttTitle = document.getElementById('ttTitle');
  const ttDesc = document.getElementById('ttDesc');
  const replayBtn = document.getElementById('replayBtn');
  
  // Modal Elements
  const modalOverlay = document.getElementById('modalOverlay');
  const modalClose = document.getElementById('modalClose');
  const modalBadge = document.getElementById('modalBadge');
  const modalTitle = document.getElementById('modalTitle');
  const modalBody = document.getElementById('modalBody');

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

    if (modalOverlay.classList.contains('show')) {
      const activeTipId = modalOverlay.getAttribute('data-active-tip');
      if (activeTipId) {
        modalBadge.textContent = texts["mod-" + activeTipId + "-badge"];
        modalTitle.textContent = texts["mod-" + activeTipId + "-title"];
        modalBody.innerHTML = texts["mod-" + activeTipId + "-body"];
      }
    }
    
    // Quick tip hide when language toggle to prevent out of sync hover tip
    tooltip.classList.remove('show');
  }

  // Logic: Tooltip & Modal Clicking
  nodes.forEach(node => {
    node.addEventListener('mouseenter', (e) => {
      const tipId = node.getAttribute('data-tip');
      const texts = langData[currentLang];
      if (texts["tip-" + tipId + "-title"]) {
        ttTitle.textContent = texts["tip-" + tipId + "-title"];
        ttDesc.textContent = texts["tip-" + tipId + "-desc"];
        tooltip.classList.add('show');
      }
    });

    node.addEventListener('mousemove', (e) => {
      let x = e.clientX + 16;
      let y = e.clientY + 16;
      const rect = tooltip.getBoundingClientRect();
      if (x + rect.width > window.innerWidth) x = e.clientX - rect.width - 16;
      if (y + rect.height > window.innerHeight) y = e.clientY - rect.height - 16;
      tooltip.style.left = x + 'px';
      tooltip.style.top = y + 'px';
    });

    node.addEventListener('mouseleave', () => {
      tooltip.classList.remove('show');
    });

    node.addEventListener('click', (e) => {
      const tipId = node.getAttribute('data-tip');
      const texts = langData[currentLang];
      if (texts["mod-" + tipId + "-title"]) {
        modalBadge.textContent = texts["mod-" + tipId + "-badge"];
        modalBadge.style.color = badgeColors[tipId] || "var(--accent)";
        modalTitle.textContent = texts["mod-" + tipId + "-title"];
        modalBody.innerHTML = texts["mod-" + tipId + "-body"];
        
        modalOverlay.setAttribute('data-active-tip', tipId);
        tooltip.classList.remove('show');
        modalOverlay.classList.add('show');
      }
    });
  });

  modalClose.addEventListener('click', () => {
    modalOverlay.classList.remove('show');
  });

  modalOverlay.addEventListener('click', (e) => {
    if (e.target === modalOverlay) {
      modalOverlay.classList.remove('show');
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modalOverlay.classList.contains('show')) {
      modalOverlay.classList.remove('show');
    }
  });

  function animateFlow() {
    nodes.forEach(n => n.classList.remove('visible'));
    let delay = 0;
    nodes.forEach((n) => {
      setTimeout(() => { n.classList.add('visible'); }, delay);
      delay += 250;
    });
  }

  window.pulse = function(el) {
    el.classList.remove('pulse');
    void el.offsetWidth;
    el.classList.add('pulse');
    document.querySelectorAll('.node-box').forEach(b => b.classList.remove('active'));
    el.classList.add('active');
  };

  window.litScanner = function(el, event) {
    if (event) event.stopPropagation();
    el.classList.toggle('lit');
  };

  replayBtn.addEventListener('click', animateFlow);

  setTimeout(animateFlow, 400);

</script>
</body>
</html>