/**
 * SENTRY — Frontend API Integration
 * ====================================
 * Override runScan() ให้เรียก FastAPI backend จริง
 * ถ้า backend ไม่พร้อม จะ fallback ไปใช้ simulate() อัตโนมัติ
 *
 * วิธีใช้งาน:
 * 1. เปิด backend: cd backend && uvicorn app.main:app --reload
 * 2. เปิด index.html ใน browser
 */

// ── URL ของ Backend API ─────────────────────────────────────────────────────
const API_BASE = "http://localhost:8000/api";

/**
 * เรียก FastAPI /api/scan endpoint
 * @param {string} url - URL เป้าหมายที่ต้องการสแกน
 * @returns {Promise<Object>} ผลลัพธ์จาก API
 * @throws {Error} ถ้า request ล้มเหลว
 */
async function scanWithAPI(url) {
  const response = await fetch(
    `${API_BASE}/scan?url=${encodeURIComponent(url)}`,
    { signal: AbortSignal.timeout(60000) }  // timeout 60s
  );
  if (!response.ok) {
    const err = await response.json().catch(() => ({}));
    throw new Error(err.detail || `HTTP ${response.status}`);
  }
  return response.json();
}

/**
 * แปลงผลจาก API (ScanResponse) ให้อยู่ในรูปแบบที่ UI ใช้ได้
 * @param {Object} apiData - ข้อมูลจาก API (ScanResponse schema)
 * @returns {Object} normalized data สำหรับ renderResults()
 */
function normalizeAPIData(apiData) {
  const scanData = {};
  const sr = apiData.scan_results;

  // แปลง ScannerResult {status, detail} → status string สำหรับแต่ละ scanner
  const keys = ['tls','headers','cookies','http_methods','redirect','csrf','csp','directory_listing','sca'];
  keys.forEach(k => {
    scanData[k] = sr[k]?.status || 'PASS';
  });

  // SCA vuln count (แยกจาก status)
  scanData.sca_vulnerabilities = sr.sca_vulnerabilities || 0;

  return {
    url:    apiData.url,
    scanData,
    score:  apiData.risk_score,
    lvl:    apiData.risk_level,
    conf: {
      low:  apiData.ml_prediction?.confidence_low  ?? 0.5,
      high: apiData.ml_prediction?.confidence_high ?? 0.5,
    },
    ts:     apiData.timestamp || new Date().toISOString(),
    source: 'api',
  };
}

/**
 * แสดง loading animation ขณะรอ API ตอบกลับ
 * - แสดง module ทุกตัวในสถานะ "running" (สีม่วง + ⚡)
 * - progress bar ค่อยๆ เพิ่มขึ้นถึง 85% แล้วหยุดรอ
 * @returns {number} interval ID สำหรับ clearInterval() ภายหลัง
 */
async function _showLoadingProgress() {
  const prog = document.getElementById('rtProgress');
  const fill = document.getElementById('rtFill');
  const mods = document.getElementById('rtModules');
  prog.classList.add('show');
  mods.innerHTML = RT_STEPS.map(s =>
    `<div class="rt-mod running" id="rtm-${s.key}"><span class="rt-icon">⚡</span>${s.label}</div>`
  ).join('');
  let pct = 0;
  return setInterval(() => {
    pct = Math.min(pct + 1.2, 85);
    fill.style.width = pct + '%';
  }, 150);
}

/**
 * อัปเดต progress bar ด้วยผลจริงหลัง API ตอบกลับ
 * - เปลี่ยน icon แต่ละ module ตามผลจริง (✅ / ❌)
 * - เติม progress bar จนครบ 100%
 * @param {Object} scanData - ผลจาก normalizeAPIData().scanData
 */
async function _finalizeProgress(scanData) {
  const fill = document.getElementById('rtFill');
  const prog = document.getElementById('rtProgress');
  fill.style.width = '90%';
  for (let i = 0; i < RT_STEPS.length; i++) {
    const s  = RT_STEPS[i];
    const el = document.getElementById('rtm-' + s.key);
    if (!el) continue;
    el.classList.remove('running');
    const st = scanData[s.key];
    el.classList.add(st === 'PASS' ? 'done' : 'fail');
    el.querySelector('.rt-icon').textContent = st === 'PASS' ? '✅' : (st === 'WARNING' ? '⚠️' : '❌');
    await new Promise(r => setTimeout(r, 80));
  }
  fill.style.width = '100%';
  await new Promise(r => setTimeout(r, 500));
  prog.classList.remove('show');
  fill.style.width = '0%';
}

// ── Override runScan — แทนที่ฟังก์ชันใน index.html ────────────────────────
/**
 * ฟังก์ชันหลักสำหรับ scan — ใช้ API จริง + fallback simulate()
 *
 * ขั้นตอน:
 * 1. Validate URL
 * 2. แสดง loading animation (ทุก module สถานะ "running")
 * 3. เรียก FastAPI /api/scan พร้อมกัน
 * 4a. ถ้าสำเร็จ: normalizeAPIData() → แสดงผลจริง
 * 4b. ถ้าล้มเหลว: fallback simulate() → แสดงผลจำลอง
 * 5. อัปเดต UI, บันทึก history
 */
async function runScan() {
  const input = document.getElementById('urlInput');
  const btn   = document.getElementById('scanBtn');
  const err   = document.getElementById('errLine');
  const url   = input.value.trim();

  // ── Validate URL ──────────────────────────────────────────────────────────
  if (!url || !/^https?:\/\/.+\..+/.test(url)) {
    err.classList.add('show');
    setTimeout(() => err.classList.remove('show'), 3000);
    return;
  }

  err.classList.remove('show');
  document.getElementById('results').classList.remove('show');
  btn.disabled = true;
  const origLabel = btn.textContent;
  btn.textContent = '⏳ Scanning…';

  // ── เริ่ม loading animation ───────────────────────────────────────────────
  const ticker = await _showLoadingProgress();

  let normalized;

  try {
    // ── เรียก FastAPI backend ─────────────────────────────────────────────
    const apiData = await scanWithAPI(url);
    clearInterval(ticker);
    normalized = normalizeAPIData(apiData);

  } catch (e) {
    // ── Fallback: simulate() เมื่อ backend ไม่พร้อม ───────────────────────
    clearInterval(ticker);
    console.warn('[SENTRY] Backend ไม่พร้อม — ใช้ simulate():', e.message);

    const scanData = simulate(url);
    normalized = {
      url,
      scanData,
      score:  calcScore(scanData),
      lvl:    level(calcScore(scanData)),
      conf:   mlConf(calcScore(scanData)),
      ts:     new Date().toISOString(),
      source: 'simulate',
    };
  }

  // ── แสดงผลจริงใน progress bar ────────────────────────────────────────────
  await _finalizeProgress(normalized.scanData);

  // ── บันทึก + render ──────────────────────────────────────────────────────
  lastScanData = { ...normalized };
  saveHistory(lastScanData);
  renderResults(lastScanData);

  document.getElementById('results').classList.add('show');
  document.getElementById('results').scrollIntoView({ behavior: 'smooth', block: 'start' });
  updateScanCount();

  btn.disabled    = false;
  btn.textContent = origLabel;
}
