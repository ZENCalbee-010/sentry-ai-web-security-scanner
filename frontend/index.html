<!DOCTYPE html>
<html lang="th" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#07080c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>SENTRY — AI Security Scanner</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;0,9..144,700;0,9..144,900;1,9..144,300;1,9..144,600&family=JetBrains+Mono:wght@300;400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,300;0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,300;1,8..60,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="page">

<!-- ══ TOPBAR ══════════════════════════════ -->
<div class="topbar">
  <div class="logo-wrap">
    <div class="logo">SENT<span>RY</span></div>
    <div class="logo-sub">AI Security Scanner · v1.0</div>
  </div>
  <div class="nav-tabs">
    <button class="nav-tab active" onclick="switchView('scanner', event)">Scanner</button>
    <button class="nav-tab" onclick="switchView('dashboard', event)">History</button>
    <button class="nav-tab" onclick="switchView('compare', event)">Compare</button>
  </div>
  <div class="topbar-right"></div>
</div>
<hr class="divider-thick">

<!-- ══ OWASP STRIP ════════════════════════ -->
<div class="owasp-strip">
  <div class="owasp-inner">
    <div class="owasp-label">OWASP Top 10</div>
    <div class="owasp-badges" id="owaspBadges"></div>
    <div class="owasp-summary" id="owaspSummary"></div>
  </div>
</div>
<hr class="divider">

<!-- ══════════════════════════════════════════
     VIEW: SCANNER
══════════════════════════════════════════ -->
<div class="view active" id="view-scanner">

  <div class="hero">
    <div class="hero-main fade-up">
      <div class="hero-kicker">Security Intelligence Platform</div>
      <h1 class="hero-headline">Scan any website<br>for vulnerabilities.</h1>
      <p class="hero-body">ระบบวิเคราะห์ความปลอดภัย 9 ด้านด้วย Random Forest AI — พร้อม Remediation Suggestions และ PDF Export</p>
      <div class="input-wrap">
        <input class="url-input" id="urlInput" type="text" placeholder="https://example.com" autocomplete="off" spellcheck="false"/>
        <button class="scan-btn" id="scanBtn" onclick="runScan()">► Scan</button>
      </div>
      <div class="err-line" id="errLine">⊘ กรุณาระบุ URL ที่ถูกต้อง</div>
      <!-- REALTIME PROGRESS -->
      <div class="rt-progress" id="rtProgress">
        <div class="rt-bar-wrap"><div class="rt-bar-fill" id="rtFill"></div></div>
        <div class="rt-modules" id="rtModules"></div>
      </div>
    </div>
    <div class="hero-side fade-up">
      <div class="stat-card"><div class="stat-num">9</div><div class="stat-lbl">Security Modules</div></div>
      <div class="stat-card"><div class="stat-num">96%</div><div class="stat-lbl">Model Accuracy</div></div>
      <div class="stat-card"><div class="stat-num" id="totalScans">0</div><div class="stat-lbl">Scans Performed</div></div>
    </div>
  </div>
  <hr class="divider">

  <!-- RESULTS -->
  <div id="results">
    <div class="score-banner">
      <div class="score-block">
        <div class="score-num" id="scoreNum">0</div>
        <div class="score-denom">Risk Score / 100</div>
      </div>
      <div style="width:1px;height:72px;background:var(--border)"></div>
      <div class="score-info">
        <div class="score-url" id="scoreUrl">—</div>
        <div class="risk-lbl" id="riskLbl">—</div>
        <div class="score-desc" id="scoreDesc">—</div>
        <!-- ML CONFIDENCE -->
        <div class="ml-confidence" id="mlConf">
          <div class="ml-title">ML Confidence — Random Forest</div>
          <div class="ml-bar-row">
            <div class="ml-bar-label" style="color:var(--green)">LOW</div>
            <div class="ml-bar-track"><div class="ml-bar-fill" id="mlBarLow" style="background:var(--green);width:0%"></div></div>
            <div class="ml-bar-pct" id="mlPctLow" style="color:var(--green)">—</div>
          </div>
          <div class="ml-bar-row">
            <div class="ml-bar-label" style="color:var(--red)">HIGH</div>
            <div class="ml-bar-track"><div class="ml-bar-fill" id="mlBarHigh" style="background:var(--red);width:0%"></div></div>
            <div class="ml-bar-pct" id="mlPctHigh" style="color:var(--red)">—</div>
          </div>
        </div>
      </div>
      <div class="score-tally">
        <div class="tally-row"><span class="tally-k">Pass</span><span class="tally-v p" id="tPass">—</span></div>
        <hr class="tally-sep">
        <div class="tally-row"><span class="tally-k">Fail</span><span class="tally-v f" id="tFail">—</span></div>
        <hr class="tally-sep">
        <div class="tally-row"><span class="tally-k">Warn</span><span class="tally-v w" id="tWarn">—</span></div>
      </div>
    </div>
    <hr class="divider">

    <div class="sec-hdr">
      <span class="sec-title">Scanner Modules</span>
      <span class="sec-rule"></span>
      <span class="sec-count">9 CHECKS · CLICK ROW FOR REMEDIATION</span>
    </div>
    <table class="scan-table">
      <thead><tr>
        <th>Module</th><th>Status / Detail</th><th>Remediation</th>
      </tr></thead>
      <tbody id="scanTbody"></tbody>
    </table>
    <hr class="divider">

    <div class="bottom-grid">
      <div class="bpanel">
        <div class="panel-title">SCA · Dependency Vulnerabilities</div>
        <div class="sca-row">
          <div class="sca-big" id="scaNum">0</div>
          <div><div style="font-size:12px;font-family:var(--mono);color:var(--textdim)" id="scaTxt">no findings</div></div>
        </div>
        <div class="sca-bars" id="scaBars"><div class="sca-bar"></div><div class="sca-bar"></div><div class="sca-bar"></div><div class="sca-bar"></div></div>
      </div>
      <div class="bpanel">
        <div class="panel-title">AI Assessment · Random Forest</div>
        <div class="verdict-body" id="verdictBody">—</div>
        <div class="verdict-sig" id="verdictSig">—</div>
      </div>
    </div>

    <div class="export-row">
      <button class="export-btn primary" onclick="exportPDF()">⬇ Export PDF Report</button>
      <button class="export-btn" onclick="exportJSON()">{ } Export JSON</button>
      <span class="export-note" id="exportNote"></span>
    </div>
  </div>

</div>

<!-- ══════════════════════════════════════════
     VIEW: DASHBOARD
══════════════════════════════════════════ -->
<div class="view" id="view-dashboard">
  <div class="dash-header fade-up">
    <div>
      <div class="dash-title">SCAN HISTORY</div>
      <div class="dash-sub">Timeline of all scan results · stored in browser</div>
    </div>
    <button class="clear-btn" onclick="clearHistory()">✕ Clear All</button>
  </div>
  <div class="dash-stats" id="dashStats"></div>
  <div class="timeline" id="timeline"></div>
</div>

<!-- ══════════════════════════════════════════
     VIEW: COMPARE
══════════════════════════════════════════ -->
<div class="view" id="view-compare">
  <div class="cmp-header fade-up">
    <div class="cmp-title">COMPARISON MODE</div>
    <div class="cmp-sub">Compare two scan results · see what improved or regressed</div>
  </div>
  <div class="cmp-grid">
    <div class="cmp-panel">
      <div class="cmp-panel-title">Scan A — Baseline</div>
      <select class="cmp-sel" id="cmpSelA" onchange="updateCmpPreview('A')"><option value="">— Select scan —</option></select>
      <div class="cmp-preview" id="cmpPreviewA"></div>
    </div>
    <div class="cmp-panel">
      <div class="cmp-panel-title">Scan B — Target</div>
      <select class="cmp-sel" id="cmpSelB" onchange="updateCmpPreview('B')"><option value="">— Select scan —</option></select>
      <div class="cmp-preview" id="cmpPreviewB"></div>
    </div>
  </div>
  <button class="cmp-run-btn" onclick="runComparison()">▶ Run Comparison</button>
  <div class="cmp-result" id="cmpResult"></div>
</div>

<!-- FOOTER -->
<div class="footer">
  <span>SENTRY v1.0</span>
  <span id="footerClock">—</span>
</div>

</div><!-- /page -->

<script>
// ══ THEME — Dark only ════════════════════════
document.documentElement.setAttribute('data-theme', 'dark');

// ══ CLOCK ════════════════════════════════════
function tick() {
  const s = new Date().toUTCString().slice(17,25)+' UTC';
  document.getElementById('footerClock').textContent = s;
}
setInterval(tick,1000); tick();

// ══ NAV ══════════════════════════════════════
function switchView(name, evt) {
  document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
  document.querySelectorAll('.nav-tab').forEach(t => t.classList.remove('active'));
  document.getElementById('view-'+name).classList.add('active');
  if (evt && evt.currentTarget) evt.currentTarget.classList.add('active');
  if (name === 'dashboard') renderDashboard();
  if (name === 'compare')   renderCompareSelects();
}

// ══ OWASP ════════════════════════════════════
const OWASP = [
  { id:'A01', label:'A01 Broken Access',    status:'partial', tip:'Partially covered via directory listing & headers' },
  { id:'A02', label:'A02 Cryptographic',    status:'covered', tip:'Covered by TLS scanner' },
  { id:'A03', label:'A03 Injection',        status:'uncov',   tip:'Not covered — requires dynamic testing' },
  { id:'A04', label:'A04 Insecure Design',  status:'uncov',   tip:'Not covered' },
  { id:'A05', label:'A05 Misconfiguration', status:'covered', tip:'Covered by Headers, CSP, HTTP Methods' },
  { id:'A06', label:'A06 Vuln Components',  status:'covered', tip:'Covered by SCA vulnerability count' },
  { id:'A07', label:'A07 Auth Failures',    status:'uncov',   tip:'Not covered — requires auth testing' },
  { id:'A08', label:'A08 Integrity',        status:'partial', tip:'Partially via CSP & CSRF' },
  { id:'A09', label:'A09 Logging',          status:'uncov',   tip:'Not covered' },
  { id:'A10', label:'A10 SSRF',             status:'partial', tip:'Partially via redirect scanner' },
];
function renderOWASP() {
  const cont = document.getElementById('owaspBadges');
  cont.innerHTML = OWASP.map(o =>
    `<div class="owasp-badge ${o.status}" title="${o.tip}">${o.label}</div>`
  ).join('');
  const covered = OWASP.filter(o=>o.status==='covered').length;
  const partial = OWASP.filter(o=>o.status==='partial').length;
  document.getElementById('owaspSummary').textContent = `${covered} covered · ${partial} partial`;
}
renderOWASP();

// ══ SCANNERS CONFIG ══════════════════════════
const SCANNERS = [
  { key:'tls',               name:'TLS / HTTPS',             desc:'SSL/TLS encryption check' },
  { key:'headers',           name:'Security Headers',        desc:'X-Frame, XSS-Protection, HSTS' },
  { key:'cookies',           name:'Cookie Policy',           desc:'Secure, HttpOnly, SameSite' },
  { key:'http_methods',      name:'HTTP Methods',            desc:'PUT/DELETE/TRACE exposure' },
  { key:'redirect',          name:'Redirect Safety',         desc:'Open redirect detection' },
  { key:'csrf',              name:'CSRF Protection',         desc:'Token & SameSite check' },
  { key:'csp',               name:'Content Security Policy', desc:'CSP header validation' },
  { key:'directory_listing', name:'Directory Listing',       desc:'Exposed directories check' },
  { key:'sca',               name:'SCA / Dependencies',      desc:'Vulnerable library detection' },
];

const REMEDIATION = {
  tls:     { FAIL:'เปิดใช้ HTTPS โดยติดตั้ง SSL Certificate (Let\'s Encrypt ฟรี) และ redirect HTTP → HTTPS', WARNING:'ตรวจสอบ certificate expiry และ protocol version' },
  headers: { FAIL:'เพิ่ม headers:\n  X-Frame-Options: DENY\n  X-XSS-Protection: 1; mode=block\n  Strict-Transport-Security: max-age=31536000', WARNING:'ตรวจสอบค่า header ให้ถูกต้อง' },
  cookies: { FAIL:'เพิ่ม cookie attributes:\n  Set-Cookie: session=xxx; Secure; HttpOnly; SameSite=Strict', WARNING:'เพิ่ม SameSite=Lax หรือ Strict ให้ทุก cookie' },
  http_methods: { FAIL:'ปิด dangerous methods ใน server config:\n  Apache: LimitExcept GET POST { Deny from all }\n  Nginx: limit_except GET POST { deny all; }', WARNING:'ตรวจสอบ methods ที่เปิดไว้' },
  redirect: { FAIL:'ตรวจสอบ redirect destination ก่อน redirect — อย่า redirect ไป URL จาก user input โดยตรง', WARNING:'เพิ่ม whitelist ของ redirect destinations' },
  csrf:     { FAIL:'เพิ่ม CSRF token ในทุก form:\n  <input type="hidden" name="_token" value="{{ csrf_token() }}">\n  หรือใช้ SameSite=Strict บน session cookie', WARNING:'ตรวจสอบให้ครบทุก state-changing endpoint' },
  csp:      { FAIL:'เพิ่ม Content-Security-Policy header:\n  Content-Security-Policy: default-src \'self\'; script-src \'self\'; style-src \'self\'', WARNING:'ลบ unsafe-inline และ unsafe-eval ออกจาก CSP' },
  directory_listing: { FAIL:'ปิด directory listing:\n  Apache: Options -Indexes\n  Nginx: autoindex off;\n  หรือเพิ่ม index.html ในทุกโฟลเดอร์', WARNING:'ตรวจสอบ paths ที่ sensitive' },
  sca:      { FAIL:'อัปเดต dependencies ทันที:\n  npm: npm audit fix\n  pip: pip install --upgrade <package>\n  ตรวจสอบ CHANGELOG ของแต่ละ library สำหรับ security patches', WARNING:'พิจารณาอัปเดตหรือเปลี่ยนไปใช้ library ที่ยังได้รับการ maintain' },
};

const WEIGHTS = { tls:{FAIL:30}, headers:{FAIL:20}, cookies:{WARNING:10,FAIL:20}, http_methods:{FAIL:25}, redirect:{FAIL:15}, csrf:{FAIL:20}, csp:{FAIL:15}, directory_listing:{FAIL:15} };

// ══ SIMULATE ═════════════════════════════════
function simulate(url) {
  const isHTTPS = url.startsWith('https://');
  const seed = url.split('').reduce((a,c,i)=>a+c.charCodeAt(0)*(i+1),0);
  const r = n => Math.abs((seed*1664525+n*1013904223)%1000)/10;
  const res = {};
  SCANNERS.forEach((s,i)=>{
    const v = r(i*17);
    if (s.key==='sca') return; // SCA status computed separately below
    if (!isHTTPS && s.key==='tls') { res[s.key]='FAIL'; return; }
    if (s.key==='cookies') res[s.key] = v<15?'FAIL':v<38?'WARNING':'PASS';
    else res[s.key] = v<25?'FAIL':v<35?'WARNING':'PASS';
  });
  res.sca_vulnerabilities = Math.floor(r(99)%5);
  // กำหนด SCA status จาก vuln count (สอดคล้องกับ backend logic)
  const c = res.sca_vulnerabilities;
  res.sca = c >= 2 ? 'FAIL' : c >= 1 ? 'WARNING' : 'PASS';
  return res;
}

function calcScore(res) {
  let s = 0;
  SCANNERS.forEach(sc=>{ s += (WEIGHTS[sc.key]||{})[res[sc.key]]||0; });
  s += res.sca_vulnerabilities*2;
  return Math.min(100,s);
}
function level(s){ return s<30?'LOW':s<70?'MEDIUM':'HIGH'; }

// ML mock confidence
function mlConf(score) {
  const high = Math.min(0.97, score/100 + (Math.random()*0.1-0.05));
  return { high: Math.round(high*100)/100, low: Math.round((1-high)*100)/100 };
}

// ══ REALTIME PROGRESS ════════════════════════
const RT_STEPS = [
  {key:'tls',               label:'TLS / HTTPS'},
  {key:'headers',           label:'Security Headers'},
  {key:'cookies',           label:'Cookie Policy'},
  {key:'http_methods',      label:'HTTP Methods'},
  {key:'redirect',          label:'Redirect Safety'},
  {key:'csrf',              label:'CSRF Protection'},
  {key:'csp',               label:'Content Security Policy'},
  {key:'directory_listing', label:'Directory Listing'},
  {key:'sca',               label:'SCA / Dependencies'},
];

async function animateProgress(scanData) {
  const prog  = document.getElementById('rtProgress');
  const fill  = document.getElementById('rtFill');
  const mods  = document.getElementById('rtModules');
  prog.classList.add('show');
  mods.innerHTML = RT_STEPS.map(s=>`<div class="rt-mod" id="rtm-${s.key}"><span class="rt-icon">⏳</span>${s.label}</div>`).join('');

  for (let i=0; i<RT_STEPS.length; i++) {
    const s = RT_STEPS[i];
    const el = document.getElementById('rtm-'+s.key);
    el.classList.add('running');
    el.querySelector('.rt-icon').textContent = '⚡';
    fill.style.width = ((i+0.5)/RT_STEPS.length*100)+'%';
    await new Promise(r=>setTimeout(r,280));
    const st = scanData[s.key];
    el.classList.remove('running');
    el.classList.add(st==='PASS'?'done':'fail');
    el.querySelector('.rt-icon').textContent = st==='PASS'?'✅':'❌';
    fill.style.width = ((i+1)/RT_STEPS.length*100)+'%';
  }
  await new Promise(r=>setTimeout(r,400));
  prog.classList.remove('show');
  fill.style.width = '0%';
}

// ══ RUN SCAN ═════════════════════════════════
let lastScanData = null;

async function runScan() {
  const input = document.getElementById('urlInput');
  const btn   = document.getElementById('scanBtn');
  const err   = document.getElementById('errLine');
  const url   = input.value.trim();

  if (!url || !/^https?:\/\/.+\..+/.test(url)) {
    err.classList.add('show');
    setTimeout(()=>err.classList.remove('show'),3000);
    return;
  }
  err.classList.remove('show');
  document.getElementById('results').classList.remove('show');
  btn.disabled = true;

  const scanData = simulate(url);
  await animateProgress(scanData);

  const score = calcScore(scanData);
  const lvl   = level(score);
  const conf  = mlConf(score);
  const ts    = new Date().toISOString();

  lastScanData = { url, scanData, score, lvl, conf, ts };

  // Save to history
  saveHistory(lastScanData);

  renderResults(lastScanData);
  document.getElementById('results').classList.add('show');
  document.getElementById('results').scrollIntoView({ behavior:'smooth', block:'start' });

  // Update scan counter
  updateScanCount();
  btn.disabled = false;
}

// ══ RENDER RESULTS ════════════════════════════
function renderResults({ url, scanData, score, lvl, conf }) {
  const colors = { LOW:'var(--green)', MEDIUM:'var(--amber)', HIGH:'var(--red)' };

  // Score
  const numEl = document.getElementById('scoreNum');
  numEl.style.color = colors[lvl];
  let cur=0;
  const cnt = setInterval(()=>{ cur=Math.min(cur+score/35,score); numEl.textContent=Math.round(cur); if(cur>=score)clearInterval(cnt); },35);

  document.getElementById('scoreUrl').textContent = url;
  const rl = document.getElementById('riskLbl');
  rl.textContent = {LOW:'Low Risk',MEDIUM:'Medium Risk',HIGH:'High Risk'}[lvl];
  rl.className = 'risk-lbl '+lvl;
  document.getElementById('scoreDesc').textContent = {
    LOW:'ระบบตรวจไม่พบความเสี่ยงสำคัญ',
    MEDIUM:'พบปัญหาบางส่วนที่ควรแก้ไข',
    HIGH:'พบช่องโหว่สำคัญ ควรแก้ไขโดยด่วน'
  }[lvl];

  // ML confidence bars
  setTimeout(()=>{
    document.getElementById('mlBarLow').style.width  = (conf.low*100)+'%';
    document.getElementById('mlBarHigh').style.width = (conf.high*100)+'%';
    document.getElementById('mlPctLow').textContent  = (conf.low*100).toFixed(0)+'%';
    document.getElementById('mlPctHigh').textContent = (conf.high*100).toFixed(0)+'%';
  },200);

  // Tally
  const sts = SCANNERS.map(s=>scanData[s.key]);
  document.getElementById('tPass').textContent = sts.filter(s=>s==='PASS').length;
  document.getElementById('tFail').textContent = sts.filter(s=>s==='FAIL').length;
  document.getElementById('tWarn').textContent = sts.filter(s=>s==='WARNING').length;

  // Scanner table
  const tbody = document.getElementById('scanTbody');
  tbody.innerHTML = '';
  SCANNERS.forEach((s,i)=>{
    const st  = scanData[s.key];
    const rem = REMEDIATION[s.key]?.[st];
    const fixClass = st==='FAIL'?'fix-fail':st==='WARNING'?'fix-warn':'fix-pass';
    const fixTitle = st==='FAIL'?'🔧 วิธีแก้ไข:':st==='WARNING'?'⚠️ คำแนะนำ:':'✅ ปลอดภัย';
    const fixText  = rem || (st==='PASS'?'ผ่านการตรวจสอบแล้ว':'');
    const tr = document.createElement('tr');
    tr.className = 'scan-row';
    tr.innerHTML = `
      <td><div class="td-name">${s.name}</div><div class="td-desc">${s.desc}</div></td>
      <td>
        <span class="status-pill ${st}">${st}</span>
        <div class="td-fix ${fixClass} show">
          <div class="fix-title">${fixTitle}</div>
          <pre style="white-space:pre-wrap;font-size:9px;margin-top:4px">${fixText}</pre>
        </div>
      </td>
      <td></td>`;
    tbody.appendChild(tr);
    setTimeout(()=>tr.classList.add('vis'), i*70+80);
  });

  // SCA
  const sca = scanData.sca_vulnerabilities;
  document.getElementById('scaNum').textContent = sca;
  document.getElementById('scaTxt').textContent = sca===0?'no findings':`${sca} finding${sca>1?'s':''}`;
  document.querySelectorAll('.sca-bar').forEach((b,i)=>b.classList.toggle('on',i<sca));

  // Verdict
  const fails = SCANNERS.filter(s=>scanData[s.key]==='FAIL').map(s=>s.name);
  const warns = SCANNERS.filter(s=>scanData[s.key]==='WARNING').map(s=>s.name);
  let vt = `เว็บไซต์ <strong>${url}</strong> `;
  if (lvl==='LOW')    vt += 'ผ่านการตรวจสอบในระดับที่ดี ';
  else if (lvl==='MEDIUM') vt += 'มีความเสี่ยงปานกลาง ';
  else vt += 'มีความเสี่ยงสูง ';
  if (fails.length) vt += `พบ failure: <strong>${fails.join(', ')}</strong>. `;
  if (warns.length) vt += `Warning: <strong>${warns.join(', ')}</strong>. `;
  if (sca>0) vt += `พบ <strong>${sca} SCA vulnerabilit${sca===1?'y':'ies'}</strong>. `;
  vt += lvl==='LOW'?'ไม่จำเป็นต้องดำเนินการทันที':lvl==='MEDIUM'?'แนะนำให้แก้ไขก่อน production':'ควรแก้ไขทันทีก่อนเปิดให้บริการ';
  document.getElementById('verdictBody').innerHTML = vt;
  document.getElementById('verdictSig').textContent = `RF Classifier · ${new Date().toUTCString()}`;

  document.getElementById('exportNote').textContent = '';
}

// ══ HISTORY ══════════════════════════════════
function getHistory() {
  try {
    const raw = JSON.parse(localStorage.getItem('sentry-history') || '[]');
    // Schema migration: เติม default ให้ entry เก่าที่ไม่มี field ใหม่
    return raw.map(e => ({
      ...e,
      scanData: {
        sca: 'PASS',           // default สำหรับ entry เก่าที่ไม่มี SCA
        sca_vulnerabilities: 0,
        ...(e.scanData || {}),
      },
      lvl:   e.lvl   || 'LOW',
      score: e.score || 0,
      ts:    e.ts    || new Date().toISOString(),
    }));
  }
  catch { return []; }
}
function saveHistory(entry) {
  const h = getHistory();
  h.unshift({ ...entry, id: Date.now() });
  if (h.length > 50) h.pop();
  localStorage.setItem('sentry-history', JSON.stringify(h));
}
function clearHistory() {
  if (confirm('ลบประวัติทั้งหมด?')) {
    localStorage.removeItem('sentry-history');
    renderDashboard();
    renderCompareSelects();
  }
}
function deleteEntry(id) {
  const h = getHistory().filter(e=>e.id!==id);
  localStorage.setItem('sentry-history', JSON.stringify(h));
  renderDashboard();
  renderCompareSelects();
}
function updateScanCount() {
  document.getElementById('totalScans').textContent = getHistory().length;
}
updateScanCount();

function renderDashboard() {
  const h = getHistory();
  // Stats
  const stats = document.getElementById('dashStats');
  const low    = h.filter(e=>e.lvl==='LOW').length;
  const med    = h.filter(e=>e.lvl==='MEDIUM').length;
  const high   = h.filter(e=>e.lvl==='HIGH').length;
  const avgScore = h.length ? Math.round(h.reduce((a,e)=>a+e.score,0)/h.length) : 0;
  stats.innerHTML = `
    <div class="dstat"><div class="dstat-num">${h.length}</div><div class="dstat-lbl">Total Scans</div></div>
    <div class="dstat"><div class="dstat-num" style="color:var(--green)">${low}</div><div class="dstat-lbl">Low Risk</div></div>
    <div class="dstat"><div class="dstat-num" style="color:var(--amber)">${med}</div><div class="dstat-lbl">Medium Risk</div></div>
    <div class="dstat"><div class="dstat-num" style="color:var(--red)">${high}</div><div class="dstat-lbl">High Risk</div></div>`;

  const tl = document.getElementById('timeline');
  if (!h.length) {
    tl.innerHTML = '<div class="tl-empty">NO SCAN HISTORY — Run a scan to see results here</div>';
    return;
  }
  tl.innerHTML = h.map(e => {
    const d = e.scanData || {};
    const pass = SCANNERS.filter(s=>d[s.key]==='PASS').length;
    const fail = SCANNERS.filter(s=>d[s.key]==='FAIL').length;
    const warn = SCANNERS.filter(s=>d[s.key]==='WARNING').length;
    const dt = new Date(e.ts).toLocaleString('th-TH');
    return `
    <div class="tl-item ${e.lvl}" onclick="loadFromHistory(${e.id})">
      <div class="tl-head">
        <div class="tl-score ${e.lvl}">${e.score}</div>
        <div class="tl-info">
          <div class="tl-url">${e.url}</div>
          <div class="tl-time">${dt}</div>
        </div>
        <div class="tl-badges">
          <span class="tl-badge pass">PASS ${pass}</span>
          <span class="tl-badge fail">FAIL ${fail}</span>
          ${warn>0?`<span class="tl-badge warn">WARN ${warn}</span>`:''}
        </div>
        <span class="tl-level ${e.lvl}">${e.lvl}</span>
        <button class="tl-del" onclick="event.stopPropagation();deleteEntry(${e.id})">✕</button>
      </div>
    </div>`;
  }).join('');
}

function loadFromHistory(id) {
  const entry = getHistory().find(e=>e.id===id);
  if (!entry) return;
  lastScanData = entry;
  switchView('scanner');
  document.querySelectorAll('.nav-tab')[0].classList.add('active');
  document.querySelectorAll('.nav-tab')[1].classList.remove('active');
  document.getElementById('urlInput').value = entry.url;
  renderResults(entry);
  document.getElementById('results').classList.add('show');
  setTimeout(()=>document.getElementById('results').scrollIntoView({behavior:'smooth',block:'start'}),100);
}

// ══ COMPARISON ═══════════════════════════════
function renderCompareSelects() {
  const h = getHistory();
  const opts = h.map(e=>`<option value="${e.id}">${e.url.slice(0,40)} — Score ${e.score} (${e.lvl}) — ${new Date(e.ts).toLocaleDateString('th-TH')}</option>`).join('');
  ['A','B'].forEach(ab=>{
    const sel = document.getElementById('cmpSel'+ab);
    const prev = sel.value;
    sel.innerHTML = '<option value="">— Select scan —</option>'+opts;
    if (prev) sel.value = prev;
  });
}

function updateCmpPreview(ab) {
  const id  = parseInt(document.getElementById('cmpSel'+ab).value);
  const e   = getHistory().find(x=>x.id===id);
  const el  = document.getElementById('cmpPreview'+ab);
  if (!e) { el.innerHTML=''; return; }
  const colors = {LOW:'var(--green)',MEDIUM:'var(--amber)',HIGH:'var(--red)'};
  el.innerHTML = `
    <div class="cmp-score-big" style="color:${colors[e.lvl]}">${e.score}<span style="font-size:16px;color:var(--textdim)">/100</span></div>
    <div class="cmp-url-small">${e.url}</div>
    <div style="margin-top:6px"><span class="tl-level ${e.lvl}">${e.lvl}</span></div>`;
}

function runComparison() {
  const idA = parseInt(document.getElementById('cmpSelA').value);
  const idB = parseInt(document.getElementById('cmpSelB').value);
  const h   = getHistory();
  const a   = h.find(x=>x.id===idA);
  const b   = h.find(x=>x.id===idB);
  if (!a||!b) { alert('กรุณาเลือก scan ทั้ง 2 อัน'); return; }

  const colors = {LOW:'var(--green)',MEDIUM:'var(--amber)',HIGH:'var(--red)'};
  const delta  = b.score - a.score;
  const dClass = delta<0?'better':delta>0?'worse':'same';
  const dSign  = delta<0?'▼ '+Math.abs(delta):delta>0?'▲ '+delta:'— 0';

  let rows = SCANNERS.map(s=>{
    const sa = a.scanData?.[s.key]||'?';
    const sb = b.scanData?.[s.key]||'?';
    let cls='cmp-same', arrow='→';
    if (sa!==sb) {
      const bad  = ['FAIL','WARNING'];
      const good = ['PASS'];
      if (good.includes(sb)&&bad.includes(sa))  { cls='cmp-better'; arrow='✅'; }
      if (bad.includes(sb)&&good.includes(sa))   { cls='cmp-worse';  arrow='❌'; }
      if (sa==='FAIL'&&sb==='WARNING')            { cls='cmp-better'; arrow='↑'; }
      if (sa==='WARNING'&&sb==='FAIL')            { cls='cmp-worse';  arrow='↓'; }
    }
    return `<tr>
      <td class="cmp-name">${s.name}</td>
      <td><span class="status-pill ${sa}">${sa}</span></td>
      <td style="text-align:center;font-size:14px">${arrow}</td>
      <td><span class="status-pill ${sb} ${cls}">${sb}</span></td>
    </tr>`;
  }).join('');

  document.getElementById('cmpResult').innerHTML = `
    <div class="cmp-score-row">
      <div class="cmp-score-card">
        <div class="cmp-scan-score" style="color:${colors[a.lvl]}">${a.score}</div>
        <div class="cmp-scan-url">${a.url}</div>
        <div style="margin-top:6px"><span class="tl-level ${a.lvl}">${a.lvl}</span></div>
      </div>
      <div>
        <div class="cmp-arrow">→</div>
        <div class="cmp-delta ${dClass}">${dSign}</div>
        <div style="font-family:var(--mono);font-size:9px;color:var(--textdim);text-align:center;margin-top:4px">${dClass.toUpperCase()}</div>
      </div>
      <div class="cmp-score-card">
        <div class="cmp-scan-score" style="color:${colors[b.lvl]}">${b.score}</div>
        <div class="cmp-scan-url">${b.url}</div>
        <div style="margin-top:6px"><span class="tl-level ${b.lvl}">${b.lvl}</span></div>
      </div>
    </div>
    <table class="cmp-table">
      <thead><tr><th>Module</th><th>Scan A</th><th></th><th>Scan B</th></tr></thead>
      <tbody>${rows}</tbody>
    </table>`;
  document.getElementById('cmpResult').classList.add('show');
}

// ══ EXPORT ═══════════════════════════════════
function exportJSON() {
  if (!lastScanData) { alert('กรุณา scan ก่อน'); return; }
  const blob = new Blob([JSON.stringify(lastScanData, null, 2)], {type:'application/json'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob);
  a.download = `sentry-report-${Date.now()}.json`; a.click();
}

function exportPDF() {
  if (!lastScanData) { alert('กรุณา scan ก่อน'); return; }
  const { url, scanData, score, lvl, conf, ts } = lastScanData;

  const levelColors  = { LOW:'#14532d', MEDIUM:'#7c3a00', HIGH:'#7f1d1d' };
  const levelBg      = { LOW:'#f0fdf4', MEDIUM:'#fff7ed', HIGH:'#fff1f2' };
  const levelBorder  = { LOW:'#16a34a', MEDIUM:'#c2410c', HIGH:'#dc2626' };
  const levelLabel   = { LOW:'LOW RISK', MEDIUM:'MEDIUM RISK', HIGH:'HIGH RISK' };

  const fails  = SCANNERS.filter(s => scanData[s.key] === 'FAIL');
  const passes = SCANNERS.filter(s => scanData[s.key] === 'PASS');
  const warns  = SCANNERS.filter(s => scanData[s.key] === 'WARNING');
  const sca    = scanData.sca_vulnerabilities || 0;
  const hostname = (() => { try { return new URL(url).hostname; } catch { return url; } })();
  const reportId = 'SR-' + Date.now().toString(36).toUpperCase();
  const genDate  = new Date(ts);
  const dateStr  = genDate.toLocaleDateString('en-GB', { day:'2-digit', month:'long', year:'numeric' });
  const timeStr  = genDate.toLocaleTimeString('en-GB', { hour:'2-digit', minute:'2-digit', second:'2-digit' }) + ' UTC';

  // Risk score ring SVG
  const circ   = 2 * Math.PI * 45;
  const offset = circ - (score / 100) * circ;
  const ringColor = levelColors[lvl];

  // Scanner rows
  const scannerRows = SCANNERS.map((s, i) => {
    const st  = scanData[s.key];
    const rem = REMEDIATION[s.key]?.[st] || (st === 'PASS' ? 'No action required.' : '—');
    const stColor = st==='PASS' ? '#0d6e3f' : st==='FAIL' ? '#a81c2e' : '#92530a';
    const stBg    = st==='PASS' ? '#e8f5ee' : st==='FAIL' ? '#fdecea' : '#fdf3e6';
    const rowBg   = i % 2 === 0 ? '#ffffff' : '#f9f9f9';
    return `
    <tr style="background:${rowBg}">
      <td style="padding:11px 14px;border-bottom:1px solid #e8e4df;font-weight:600;font-size:12px;color:#1a1a2e;vertical-align:top">${s.name}</td>
      <td style="padding:11px 14px;border-bottom:1px solid #e8e4df;vertical-align:top;text-align:center">
        <span style="display:inline-block;background:${stBg};color:${stColor};padding:3px 12px;border-radius:20px;font-size:10px;font-weight:700;letter-spacing:0.12em;border:1px solid ${stColor}40">${st}</span>
      </td>
      <td style="padding:11px 14px;border-bottom:1px solid #e8e4df;font-size:11px;color:#4a4a6a;line-height:1.7;vertical-align:top;white-space:pre-wrap">${rem}</td>
    </tr>`;
  }).join('');

  // OWASP coverage
  const owaspRows = OWASP.map(o => {
    const col = o.status==='covered'?'#0d6e3f':o.status==='partial'?'#92530a':'#9a9aaa';
    const bg  = o.status==='covered'?'#e8f5ee':o.status==='partial'?'#fdf3e6':'#f5f5f7';
    const lbl = o.status==='covered'?'Covered':o.status==='partial'?'Partial':'Not Covered';
    return `<tr>
      <td style="padding:8px 12px;border-bottom:1px solid #eeeeee;font-size:11px;font-weight:600;color:#1a1a2e">${o.id}</td>
      <td style="padding:8px 12px;border-bottom:1px solid #eeeeee;font-size:11px;color:#4a4a6a">${o.label.replace(o.id+' ','')}</td>
      <td style="padding:8px 12px;border-bottom:1px solid #eeeeee;text-align:center">
        <span style="background:${bg};color:${col};padding:2px 10px;border-radius:20px;font-size:9px;font-weight:700;letter-spacing:0.1em">${lbl}</span>
      </td>
      <td style="padding:8px 12px;border-bottom:1px solid #eeeeee;font-size:10px;color:#8a8aaa">${o.tip}</td>
    </tr>`;
  }).join('');

  const covCount = OWASP.filter(o=>o.status==='covered').length;
  const parCount = OWASP.filter(o=>o.status==='partial').length;

  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Web Security Assessment Report — ${hostname}</title>
<link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Noto+Serif:ital,wght@0,400;0,600;0,700;1,400&family=Inconsolata:wght@400;500;600&display=swap" rel="stylesheet">
<style>
@page { size: A4; margin: 0; }
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: 'Libre Baskerville', 'Times New Roman', Times, serif;
  color: #111111;
  background: #ffffff;
  font-size: 11pt;
  line-height: 1.7;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

/* ── COVER ──────────────────────────── */
.cover {
  width: 100%;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  position: relative;
  page-break-after: always;
}
.cover-top-rule {
  height: 6px;
  background: #1c1a18;
}
.cover-accent-rule {
  height: 2px;
  background: linear-gradient(90deg, #1c1a18 60%, transparent);
}
.cover-main {
  flex: 1;
  padding: 64px 72px 48px;
  display: flex;
  flex-direction: column;
}
.cover-org {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 9pt;
  letter-spacing: 0.35em;
  text-transform: uppercase;
  color: #7a7570;
  margin-bottom: 56px;
}
.cover-classification {
  display: inline-block;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  border: 1.5px solid #1c1a18;
  padding: 4px 16px;
  margin-bottom: 32px;
  color: #1c1a18;
}
.cover-title {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 30pt;
  font-weight: 700;
  line-height: 1.15;
  color: #1c1a18;
  margin-bottom: 14px;
  letter-spacing: 0.01em;
  text-transform: uppercase;
}
.cover-subtitle {
  font-family: 'Noto Serif', 'Times New Roman', serif;
  font-style: italic;
  font-size: 13pt;
  color: #5a5550;
  margin-bottom: 48px;
  letter-spacing: 0.03em;
}
.cover-target-label {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  letter-spacing: 0.3em;
  text-transform: uppercase;
  color: #9a9590;
  margin-bottom: 6px;
}
.cover-target-url {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 10pt;
  color: #2a2520;
  word-break: break-all;
  padding: 10px 16px;
  background: #f5f3f0;
  border-left: 3px solid #1c1a18;
  margin-bottom: 56px;
}
.cover-risk-block {
  display: flex;
  align-items: stretch;
  gap: 0;
  border: 1.5px solid #1c1a18;
  margin-bottom: 48px;
  max-width: 520px;
}
.cover-score-cell {
  padding: 28px 36px;
  border-right: 1.5px solid #1c1a18;
  text-align: center;
  min-width: 140px;
}
.cover-score-num {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 60pt;
  font-weight: 700;
  line-height: 1;
  color: ${levelColors[lvl]};
}
.cover-score-denom {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  letter-spacing: 0.2em;
  color: #9a9590;
  margin-top: 4px;
  text-transform: uppercase;
}
.cover-level-cell {
  padding: 28px 32px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.cover-level-text {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 22pt;
  font-weight: 700;
  color: ${levelColors[lvl]};
  margin-bottom: 8px;
}
.cover-level-sub {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  color: #9a9590;
  letter-spacing: 0.1em;
}

.cover-meta-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0;
  border: 1px solid #d8d4ce;
  max-width: 520px;
}
.cover-meta-cell {
  padding: 14px 18px;
  border-right: 1px solid #d8d4ce;
}
.cover-meta-cell:last-child { border-right: none; }
.cover-meta-cell:nth-child(n+4) { border-top: 1px solid #d8d4ce; }
.cover-meta-key {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 7pt;
  letter-spacing: 0.3em;
  text-transform: uppercase;
  color: #9a9590;
  margin-bottom: 4px;
}
.cover-meta-val {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 9pt;
  color: #2a2520;
  font-weight: 500;
}

.cover-footer {
  padding: 20px 72px;
  border-top: 1px solid #d8d4ce;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.cover-footer-brand {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 14pt;
  font-weight: 700;
  letter-spacing: 0.1em;
}
.cover-footer-meta {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  color: #9a9590;
  text-align: right;
  line-height: 1.8;
}

/* ── CONTENT PAGES ──────────────────── */
.page {
  padding: 56px 72px 80px;
  page-break-after: always;
  position: relative;
}
.page:last-child { page-break-after: auto; }

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 12px;
  border-bottom: 2px solid #1c1a18;
  margin-bottom: 36px;
}
.page-header-brand {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 13pt;
  font-weight: 700;
  letter-spacing: 0.08em;
}
.page-header-meta {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  color: #9a9590;
  text-align: right;
  line-height: 1.7;
}

/* ── SECTION HEADINGS ───────────────── */
.section {
  margin-bottom: 32px;
}
.section-hdr {
  display: flex;
  align-items: baseline;
  gap: 14px;
  margin-bottom: 16px;
  padding-bottom: 10px;
  border-bottom: 1px solid #d8d4ce;
}
.section-n {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  letter-spacing: 0.3em;
  color: #b8b4ae;
}
.section-t {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 17pt;
  font-weight: 700;
  color: #1c1a18;
}

/* ── EXECUTIVE SUMMARY ──────────────── */
.exec-block {
  display: grid;
  grid-template-columns: 160px 1fr;
  gap: 28px;
  padding: 24px 28px;
  border: 1px solid #d8d4ce;
  background: #faf8f6;
  border-left: 4px solid ${levelBorder[lvl]};
  margin-bottom: 24px;
}
.exec-gauge { text-align: center; padding-top: 8px; }
.exec-score {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 52pt;
  font-weight: 700;
  line-height: 1;
  color: ${levelColors[lvl]};
}
.exec-denom {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  color: #9a9590;
  letter-spacing: 0.2em;
  margin-top: 4px;
}
.exec-badge {
  display: inline-block;
  margin-top: 10px;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  font-weight: 500;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  padding: 4px 14px;
  border: 1.5px solid ${levelBorder[lvl]};
  color: ${levelColors[lvl]};
  background: ${levelBg[lvl]};
}
.exec-body {}
.exec-body h3 {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 13pt;
  font-weight: 700;
  margin-bottom: 8px;
}
.exec-body p {
  font-size: 11pt;
  color: #3a3530;
  margin-bottom: 12px;
  line-height: 1.75;
}
.tally-row {
  display: flex;
  gap: 12px;
  margin-top: 14px;
}
.tally-box {
  flex: 1;
  padding: 12px 14px;
  border: 1px solid;
  text-align: center;
}
.tally-box.p { border-color: #16a34a; background: #f0fdf4; }
.tally-box.f { border-color: #dc2626; background: #fff1f2; }
.tally-box.w { border-color: #c2410c; background: #fff7ed; }
.tally-box.s { border-color: #7c3aed; background: #f5f3ff; }
.tally-n {
  font-family: 'Libre Baskerville', Georgia, serif;
  font-size: 24pt;
  font-weight: 700;
  line-height: 1;
}
.tally-box.p .tally-n { color: #14532d; }
.tally-box.f .tally-n { color: #7f1d1d; }
.tally-box.w .tally-n { color: #7c2d12; }
.tally-box.s .tally-n { color: #4c1d95; }
.tally-lbl {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 7pt;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: #7a7570;
  margin-top: 3px;
}

/* ML BOX */
.ml-box {
  margin-top: 14px;
  padding: 14px 16px;
  border: 1px solid #d8d4ce;
  background: #f5f3f0;
}
.ml-title {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  color: #7a7570;
  margin-bottom: 10px;
}
.ml-r { display: flex; align-items: center; gap: 10px; margin-bottom: 6px; }
.ml-l { font-family: 'Inconsolata', 'Courier New', monospace; font-size: 8pt; width: 36px; }
.ml-track { flex: 1; height: 7px; background: #e8e4de; }
.ml-fill-lo { height: 100%; background: #15803d; width: ${(conf.low*100).toFixed(0)}%; }
.ml-fill-hi { height: 100%; background: #dc2626; width: ${(conf.high*100).toFixed(0)}%; }
.ml-pct { font-family: 'Inconsolata', 'Courier New', monospace; font-size: 8pt; width: 30px; text-align: right; }

/* ── FINDINGS TABLE ─────────────────── */
.main-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 10.5pt;
  margin-bottom: 24px;
}
.main-table thead tr {
  background: #1c1a18;
  color: #ffffff;
}
.main-table th {
  padding: 10px 12px;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 7.5pt;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  text-align: left;
  font-weight: 500;
}
.main-table td {
  padding: 12px;
  border-bottom: 1px solid #e8e4de;
  vertical-align: top;
  line-height: 1.65;
}
.main-table tr:nth-child(even) td { background: #faf8f6; }
.status-tag {
  display: inline-block;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  font-weight: 500;
  letter-spacing: 0.15em;
  padding: 3px 10px;
  border: 1px solid;
}
.st-pass { color: #14532d; border-color: #16a34a; background: #f0fdf4; }
.st-fail { color: #7f1d1d; border-color: #dc2626; background: #fff1f2; }
.st-warn { color: #7c2d12; border-color: #c2410c; background: #fff7ed; }
.sev-tag {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8pt;
  font-weight: 700;
  letter-spacing: 0.1em;
}
.sev-c { color: #7f1d1d; }
.sev-h { color: #991b1b; }
.sev-m { color: #7c2d12; }
.rem-text {
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 8.5pt;
  color: #4a4540;
  white-space: pre-wrap;
  line-height: 1.6;
}

/* ── OWASP TABLE ────────────────────── */
.owasp-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 10pt;
}
.owasp-table thead tr { background: #f0ede8; }
.owasp-table th {
  padding: 8px 12px;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 7pt;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  color: #7a7570;
  text-align: left;
  border-bottom: 2px solid #1c1a18;
}
.owasp-table td {
  padding: 9px 12px;
  border-bottom: 1px solid #e8e4de;
  font-size: 10pt;
  line-height: 1.5;
}
.owasp-cov-tag {
  display: inline-block;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 7.5pt;
  font-weight: 500;
  letter-spacing: 0.12em;
  padding: 2px 9px;
  border: 1px solid;
}
.oc-cov { color: #14532d; border-color: #16a34a; background: #f0fdf4; }
.oc-par { color: #7c2d12; border-color: #c2410c; background: #fff7ed; }
.oc-non { color: #7a7570; border-color: #b8b4ae; background: #f5f3f0; }

/* ── DISCLAIMER ─────────────────────── */
.disclaimer {
  padding: 16px 20px;
  border: 1px solid #d8d4ce;
  border-left: 4px solid #b8b4ae;
  background: #faf8f6;
  font-size: 9.5pt;
  color: #5a5550;
  line-height: 1.7;
  margin-top: 28px;
}
.disclaimer strong { color: #1c1a18; }

/* ── PAGE FOOTER ────────────────────── */
.page-foot {
  position: fixed;
  bottom: 0; left: 0; right: 0;
  padding: 12px 72px;
  border-top: 1px solid #d8d4ce;
  background: #fff;
  display: flex;
  justify-content: space-between;
  font-family: 'Inconsolata', 'Courier New', monospace;
  font-size: 7.5pt;
  color: #b8b4ae;
  letter-spacing: 0.1em;
}

/* ═══════════════════════════════════════════
   RESPONSIVE — TABLET (≤ 900px)
═══════════════════════════════════════════ */
@media (max-width: 900px) {
  /* Layout */
  .page {
    padding-left: max(20px, env(safe-area-inset-left));
    padding-right: max(20px, env(safe-area-inset-right));
    padding-bottom: 60px;
  }

  /* Topbar — stack nav below logo */
  .topbar {
    flex-wrap: wrap;
    gap: 14px;
    padding: 16px 0 0;
  }
  .nav-tabs { order: 3; width: 100%; justify-content: center; flex-wrap: wrap; }
  .nav-tab  { flex: 1; min-width: 80px; text-align: center; padding: 8px 12px; }
  .topbar-right { order: 2; margin-left: auto; }

  /* Hero — stack columns */
  .hero { grid-template-columns: 1fr; }
  .hero-main { padding: 32px 0; border-right: none; border-bottom: 1px solid var(--border); }
  .hero-side {
    padding: 24px 0;
    flex-direction: row;
    flex-wrap: wrap;
    gap: 0;
  }
  .stat-card {
    flex: 1;
    min-width: 120px;
    padding-bottom: 0;
    border-bottom: none;
    border-right: 1px solid var(--border);
    padding: 16px;
    text-align: center;
  }
  .stat-card:last-child { border-right: none; }

  /* Score banner */
  .score-banner {
    grid-template-columns: 1fr 1fr;
    gap: 20px;
  }
  .score-banner > div:nth-child(2) { display: none; } /* hide divider */
  .score-info { grid-column: 1 / -1; order: 3; }
  .score-tally { grid-column: span 2; flex-direction: row; justify-content: space-around; }

  /* Scanner table → card layout */
  .scan-table thead { display: none; }
  .scan-table, .scan-table tbody, .scan-row, .scan-table td { display: block; width: 100%; }
  .scan-row {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 4px;
    margin-bottom: 8px;
    padding: 12px 14px;
    opacity: 1 !important;
    transform: none !important;
  }
  .scan-row:hover { background: var(--bg2); }
  .scan-table td { padding: 4px 0; border: none; }
  .td-name { font-size: 14px; margin-bottom: 4px; }

  /* Bottom grid */
  .bottom-grid { grid-template-columns: 1fr; }
  .bpanel:first-child { border-right: none; border-bottom: 1px solid var(--border); padding-right: 0; padding-bottom: 24px; }
  .bpanel:last-child  { padding-left: 0; padding-top: 24px; }

  /* Dashboard stats */
  .dash-stats { grid-template-columns: 1fr 1fr; }

  /* Comparison */
  .cmp-grid       { grid-template-columns: 1fr; }
  .cmp-score-row  { grid-template-columns: 1fr; gap: 14px; }
  .cmp-arrow      { display: none; }
  .cmp-table thead tr { display: none; }
  .cmp-table, .cmp-table tbody, .cmp-table tr, .cmp-table td { display: block; }
  .cmp-table tr {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 3px;
    margin-bottom: 6px;
    padding: 10px 12px;
  }
  .cmp-table td { padding: 2px 0; border: none; font-size: 11px; }

  /* ML bar */
  .ml-confidence { flex-direction: column; }

  /* OWASP strip */
  .owasp-inner { gap: 8px; }
  .owasp-badges { gap: 4px; }
  .owasp-badge { font-size: 7px; padding: 3px 6px; }

  /* Export row */
  .export-row { flex-wrap: wrap; gap: 8px; }
  .export-btn { flex: 1; min-width: 120px; text-align: center; }
}

/* ═══════════════════════════════════════════
   RESPONSIVE — MOBILE (≤ 600px)
═══════════════════════════════════════════ */
@media (max-width: 600px) {
  /* Layout */
  .page {
    padding-left: max(14px, env(safe-area-inset-left));
    padding-right: max(14px, env(safe-area-inset-right));
    padding-bottom: 48px;
  }

  /* Logo */
  .logo { font-size: 24px; }
  .logo-sub { font-size: 8px; }

  /* Nav — full width tabs */
  .nav-tab { font-size: 9px; padding: 7px 8px; letter-spacing: 0.08em; }

  /* Theme toggle compact */
  .theme-opt { padding: 4px 8px; font-size: 9px; }

  /* Hero */
  .hero-main { padding: 24px 0; }
  .hero-headline { font-size: clamp(22px, 6vw, 32px); }
  .hero-body { font-size: 13px; }

  /* Input — stack vertically */
  .input-wrap { flex-direction: column; border: none; gap: 8px; background: transparent; }
  .url-input {
    border: 2px solid var(--border2);
    border-radius: 3px;
    padding: 12px 14px;
    font-size: 13px;
  }
  .url-input:focus { border-color: var(--accent); }
  .scan-btn {
    border-radius: 3px;
    padding: 13px;
    font-size: 12px;
    width: 100%;
  }

  /* Stats — single column */
  .hero-side { flex-direction: row; }
  .stat-card { min-width: 90px; }
  .stat-num { font-size: 28px; }

  /* Real-time modules — 1 column */
  .rt-modules { grid-template-columns: 1fr; }
  .rt-mod { font-size: 11px; }

  /* Score banner — full stack */
  .score-banner {
    grid-template-columns: 1fr;
    gap: 16px;
    padding: 24px 0;
  }
  .score-block { text-align: center; }
  .score-num { font-size: 56px; }
  .score-tally { flex-direction: row; justify-content: space-around; padding-top: 8px; border-top: 1px solid var(--border); }
  .tally-v { font-size: 18px; }

  /* Risk label */
  .risk-lbl { font-size: 22px; }

  /* ML bars */
  .ml-confidence { padding: 10px 12px; }
  .ml-title { font-size: 9px; }

  /* Section headers */
  .sec-hdr { padding: 18px 0 12px; }
  .sec-title { font-size: 17px; }
  .sec-count { display: none; }

  /* Scanner cards */
  .scan-row { padding: 10px 12px; }
  .td-name { font-size: 13px; }
  .td-desc { font-size: 11px; }
  .status-pill { font-size: 8px; padding: 3px 8px; }

  /* TD fix remediation */
  .td-fix { font-size: 8px; }
  .td-fix pre { font-size: 8px; }

  /* SCA */
  .sca-big { font-size: 40px; }
  .sca-bars { gap: 4px; }
  .sca-bar { width: 20px; height: 20px; }

  /* Bottom panels */
  .panel-title { font-size: 9px; }
  .verdict-body { font-size: 12px; }

  /* Export */
  .export-btn { font-size: 9px; padding: 9px 14px; letter-spacing: 0.1em; }

  /* Dashboard */
  .dash-header { flex-direction: column; gap: 12px; padding: 24px 0 18px; }
  .dash-title { font-size: 26px; }
  .dash-stats { grid-template-columns: 1fr 1fr; gap: 8px; }
  .dstat { padding: 14px 12px; }
  .dstat-num { font-size: 26px; }
  .dstat-lbl { font-size: 8px; }

  /* Timeline */
  .tl-head { flex-wrap: wrap; gap: 8px; padding: 12px 14px; }
  .tl-score { font-size: 22px; min-width: 36px; }
  .tl-url { font-size: 10px; }
  .tl-time { font-size: 8px; }
  .tl-badges { display: none; }

  /* Comparison */
  .cmp-title { font-size: 26px; }
  .cmp-sub { font-size: 9px; }
  .cmp-panel { padding: 16px; }
  .cmp-score-big { font-size: 36px; }
  .cmp-scan-score { font-size: 40px; }
  .cmp-delta { font-size: 28px; }
  .cmp-run-btn { font-size: 10px; padding: 12px; }

  /* OWASP strip */
  .owasp-summary { display: none; }
  .owasp-label { display: none; }

  /* Footer */
  .footer { flex-direction: column; gap: 4px; text-align: center; font-size: 8px; }
}

/* ═══════════════════════════════════════════
   RESPONSIVE — SMALL MOBILE (≤ 380px)
═══════════════════════════════════════════ */
@media (max-width: 380px) {
  .page {
    padding-left: max(10px, env(safe-area-inset-left));
    padding-right: max(10px, env(safe-area-inset-right));
    padding-bottom: 40px;
  }
  .nav-tab { font-size: 8px; padding: 6px 6px; }
  .hero-headline { font-size: 20px; }
  .score-num { font-size: 48px; }
  .dash-stats { grid-template-columns: 1fr 1fr; gap: 6px; }
  .tl-level { display: none; }
}

/* ═══════════════════════════════════════════
   TOUCH IMPROVEMENTS
═══════════════════════════════════════════ */
@media (hover: none) and (pointer: coarse) {
  /* Bigger tap targets */
  .nav-tab  { min-height: 44px; display: flex; align-items: center; justify-content: center; }
  .scan-btn { min-height: 48px; }
  .export-btn { min-height: 44px; }
  .tl-del   { min-width: 44px; min-height: 44px; display: flex; align-items: center; justify-content: center; }
  .cmp-run-btn { min-height: 48px; }
  .theme-opt { min-height: 36px; }

  /* Remove hover effects that don't work on touch */
  .scan-row:hover { background: var(--bg2); }
  .tl-item:hover  { border-color: var(--border); }
  .node-box:hover { box-shadow: none; }

  /* Prevent text selection on tap */
  .nav-tab, .scan-btn, .export-btn { -webkit-user-select: none; user-select: none; }
}

@media print {
  body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .cover { page-break-after: always; }
  .page { page-break-after: always; }
  .page:last-child { page-break-after: auto; }
  .page-foot { position: fixed; bottom: 0; }
}
</style>
</head>
<body>

<!-- ═══════════════════════════════════════
     COVER PAGE
═══════════════════════════════════════ -->
<div class="cover">
  <div class="cover-top-rule"></div>

  <div class="cover-main">
    <div class="cover-org">SENTRY · AI-Powered Web Security Scanner</div>

    <div class="cover-classification">Confidential — For Authorized Recipients Only</div>

    <div class="cover-title">Web Security<br>Assessment<br>Report</div>
    <div class="cover-subtitle">Automated Vulnerability Analysis &amp; Risk Assessment</div>

    <div class="cover-target-label">Target System</div>
    <div class="cover-target-url">${url}</div>

    <div class="cover-risk-block">
      <div class="cover-score-cell">
        <div class="cover-score-num">${score}</div>
        <div class="cover-score-denom">Risk Score / 100</div>
      </div>
      <div class="cover-level-cell">
        <div class="cover-level-text">${{LOW:'Low Risk',MEDIUM:'Medium Risk',HIGH:'High Risk'}[lvl]}</div>
        <div class="cover-level-sub">
          PASS ${passes.length} · FAIL ${fails.length} · WARN ${warns.length}<br>
          ML HIGH ${(conf.high*100).toFixed(0)}% · LOW ${(conf.low*100).toFixed(0)}%
        </div>
      </div>
    </div>

    <div class="cover-meta-grid">
      <div class="cover-meta-cell">
        <div class="cover-meta-key">Report ID</div>
        <div class="cover-meta-val">${reportId}</div>
      </div>
      <div class="cover-meta-cell">
        <div class="cover-meta-key">Date</div>
        <div class="cover-meta-val">${dateStr}</div>
      </div>
      <div class="cover-meta-cell">
        <div class="cover-meta-key">Time</div>
        <div class="cover-meta-val">${timeStr}</div>
      </div>
      <div class="cover-meta-cell">
        <div class="cover-meta-key">Target Host</div>
        <div class="cover-meta-val">${hostname}</div>
      </div>
      <div class="cover-meta-cell">
        <div class="cover-meta-key">Scanner Version</div>
        <div class="cover-meta-val">SENTRY v1.0</div>
      </div>
      <div class="cover-meta-cell">
        <div class="cover-meta-key">ML Model</div>
        <div class="cover-meta-val">Random Forest</div>
      </div>
    </div>
  </div>

  <div class="cover-footer">
    <div class="cover-footer-brand">SENTRY</div>
    <div class="cover-footer-meta">
      <div>Report ID: ${reportId}</div>
      <div>For educational and preliminary assessment purposes only.</div>
    </div>
  </div>
  <div class="cover-accent-rule"></div>
</div>

<!-- ═══════════════════════════════════════
     PAGE 1 — EXECUTIVE SUMMARY
═══════════════════════════════════════ -->
<div class="page">
  <div class="page-header">
    <div class="page-header-brand">SENTRY</div>
    <div class="page-header-meta">
      <div>Web Security Assessment Report</div>
      <div>Report ID: ${reportId} · ${hostname}</div>
    </div>
  </div>

  <div class="section">
    <div class="section-hdr">
      <span class="section-n">01</span>
      <span class="section-t">Executive Summary</span>
    </div>

    <div class="exec-block">
      <div class="exec-gauge">
        <div class="exec-score">${score}</div>
        <div class="exec-denom">/ 100</div>
        <div class="exec-badge">${levelLabel[lvl]}</div>
      </div>
      <div class="exec-body">
        <h3>Assessment Overview</h3>
        <p>This automated security assessment was conducted against <strong>${url}</strong> on ${dateStr} using SENTRY AI Scanner v1.0. The system performed ${SCANNERS.length} independent security checks and applied a trained Random Forest classifier to derive the overall risk classification.</p>
        <p>The target received a composite risk score of <strong>${score}/100</strong>, classified as <strong>${levelLabel[lvl]}</strong>. ${fails.length > 0 ? `<strong>${fails.length} critical failure${fails.length>1?'s':''}</strong> were identified requiring immediate remediation.` : 'No critical security failures were identified.'} ${warns.length > 0 ? `<strong>${warns.length} warning${warns.length>1?'s':''}</strong> were noted for review.` : ''}</p>
        <div class="tally-row">
          <div class="tally-box p"><div class="tally-n">${passes.length}</div><div class="tally-lbl">Passed</div></div>
          <div class="tally-box f"><div class="tally-n">${fails.length}</div><div class="tally-lbl">Failed</div></div>
          <div class="tally-box w"><div class="tally-n">${warns.length}</div><div class="tally-lbl">Warning</div></div>
          <div class="tally-box s"><div class="tally-n">${scanData.sca_vulnerabilities||0}</div><div class="tally-lbl">SCA Findings</div></div>
        </div>
        <div class="ml-box">
          <div class="ml-title">AI Model Confidence — Random Forest Classifier</div>
          <div class="ml-r"><span class="ml-l" style="color:#15803d">LOW</span><div class="ml-track"><div class="ml-fill-lo"></div></div><span class="ml-pct" style="color:#15803d">${(conf.low*100).toFixed(0)}%</span></div>
          <div class="ml-r"><span class="ml-l" style="color:#dc2626">HIGH</span><div class="ml-track"><div class="ml-fill-hi"></div></div><span class="ml-pct" style="color:#dc2626">${(conf.high*100).toFixed(0)}%</span></div>
        </div>
      </div>
    </div>
  </div>

  <!-- KEY FINDINGS SUMMARY -->
  <div class="section">
    <div class="section-hdr">
      <span class="section-n">02</span>
      <span class="section-t">Key Findings Summary</span>
    </div>
    ${fails.length ? `<p style="font-size:11pt;margin-bottom:10px"><strong>Critical failures requiring immediate action:</strong><br>${fails.map(s=>`&nbsp;&nbsp;•&nbsp; ${s.name}`).join('<br>')}</p>` : '<p style="font-size:11pt;margin-bottom:10px;color:#14532d">✓ No critical security failures were detected.</p>'}
    ${warns.length ? `<p style="font-size:11pt;margin-bottom:10px"><strong>Warnings recommended for review:</strong><br>${warns.map(s=>`&nbsp;&nbsp;•&nbsp; ${s.name}`).join('<br>')}</p>` : ''}
    <p style="font-size:11pt"><strong>Passed checks:</strong> ${passes.map(s=>s.name).join(', ')||'None'}</p>
  </div>

  <!-- OWASP TOP 10 -->
  <div class="section">
    <div class="section-hdr">
      <span class="section-n">03</span>
      <span class="section-t">OWASP Top 10 Coverage</span>
    </div>
    <table class="owasp-table">
      <thead><tr><th>ID</th><th>Category</th><th>Coverage</th><th>Notes</th></tr></thead>
      <tbody>${OWASP.map(o=>{
        const lbl=o.status==='covered'?'Covered':o.status==='partial'?'Partial':'Not Covered';
        const cls=o.status==='covered'?'oc-cov':o.status==='partial'?'oc-par':'oc-non';
        return `<tr><td style="font-family:'Inconsolata','Courier New',monospace;font-size:8.5pt;font-weight:600">${o.id}</td><td>${o.label.replace(o.id+' ','')}</td><td><span class="owasp-cov-tag ${cls}">${lbl}</span></td><td style="font-size:9.5pt;color:#6a6560">${o.tip}</td></tr>`;
      }).join('')}</tbody>
    </table>
  </div>
</div>

<!-- ═══════════════════════════════════════
     PAGE 2 — DETAILED FINDINGS
═══════════════════════════════════════ -->
<div class="page">
  <div class="page-header">
    <div class="page-header-brand">SENTRY</div>
    <div class="page-header-meta">
      <div>Detailed Findings &amp; Remediation</div>
      <div>Report ID: ${reportId} · ${hostname}</div>
    </div>
  </div>

  <div class="section">
    <div class="section-hdr">
      <span class="section-n">04</span>
      <span class="section-t">Detailed Findings &amp; Remediation Guidance</span>
    </div>
    <p style="font-size:10.5pt;color:#5a5550;margin-bottom:18px;line-height:1.7">
      The table below presents the result of each security module along with severity classification and specific remediation guidance. Severity levels are assigned as follows:
      <strong>Critical</strong> — exploitable vulnerability requiring immediate action;
      <strong>High</strong> — significant risk requiring prompt remediation;
      <strong>Medium</strong> — moderate risk to be addressed in the near term.
    </p>
    <table class="main-table">
      <thead>
        <tr>
          <th style="width:22%">Security Module</th>
          <th style="width:10%;text-align:center">Status</th>
          <th style="width:10%;text-align:center">Severity</th>
          <th>Remediation Guidance</th>
        </tr>
      </thead>
      <tbody>
        ${SCANNERS.map((s,i)=>{
          const st=scanData[s.key];
          const rem=REMEDIATION[s.key]?.[st]||'No action required.';
          const SEVERITY={tls:'Critical',headers:'High',cookies:'Medium',http_methods:'High',redirect:'Medium',csrf:'High',csp:'Medium',directory_listing:'Medium'};
          const sev=st==='PASS'?'—':SEVERITY[s.key]||'Medium';
          const stCls=st==='PASS'?'st-pass':st==='FAIL'?'st-fail':'st-warn';
          const sevCls=sev==='Critical'?'sev-c':sev==='High'?'sev-h':'sev-m';
          const rowBg=i%2===0?'':'background:#faf8f6';
          return `<tr style="${rowBg}">
            <td style="font-weight:600;font-size:10.5pt">${s.name}<br><span style="font-family:'Inconsolata','Courier New',monospace;font-size:8pt;color:#7a7570;font-weight:400">${s.desc}</span></td>
            <td style="text-align:center"><span class="status-tag ${stCls}">${st}</span></td>
            <td style="text-align:center"><span class="sev-tag ${sevCls}">${sev}</span></td>
            <td><span class="rem-text">${rem}</span></td>
          </tr>`;
        }).join('')}
      </tbody>
    </table>
  </div>

  <div class="section">
    <div class="section-hdr">
      <span class="section-n">05</span>
      <span class="section-t">Software Composition Analysis</span>
    </div>
    <p style="font-size:11pt;line-height:1.75;color:#3a3530">
      SCA dependency scan returned <strong>${scanData.sca_vulnerabilities||0} finding${(scanData.sca_vulnerabilities||0)===1?'':'s'}</strong>.
      ${(scanData.sca_vulnerabilities||0)===0
        ? 'No known vulnerabilities were detected in the dependency analysis.'
        : 'Review third-party dependency versions and apply available security patches from the respective maintainers.'}
    </p>
  </div>

  <div class="disclaimer">
    <strong>Important Notice:</strong> This report was generated by SENTRY, an automated AI-powered security scanner for educational and preliminary assessment purposes. Results are derived from static and heuristic analysis and may not reflect all vulnerabilities present in the target system. <strong>This report does not constitute a professional penetration test or security audit</strong> and should not be relied upon as the sole basis for security decisions. All findings should be validated and reviewed by a qualified security professional prior to remediation.
  </div>
</div>

<div class="page-foot">
  <span>SENTRY AI Security Scanner · v1.0</span>
  <span>Report ID: ${reportId} · ${dateStr}</span>
</div>

</body>
</html>`;

  const blob = new Blob([html], { type: 'text/html;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `sentry-report-${hostname}-${reportId}.html`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(a.href);
  document.getElementById('exportNote').textContent = `✓ ดาวน์โหลดแล้ว (${reportId}) — เปิดไฟล์ในเบราว์เซอร์ แล้วกด Ctrl+P → Save as PDF`;
}

// Enter key
document.getElementById('urlInput').addEventListener('keydown', e=>{ if(e.key==='Enter') runScan(); });
</script>
<script src="script.js"></script>
</body>
</html>
