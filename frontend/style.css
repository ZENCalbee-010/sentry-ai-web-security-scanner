/* ═══════════════════════════════════════════
   THEME VARIABLES — DARK / LIGHT
═══════════════════════════════════════════ */
:root {
  --ease: cubic-bezier(.16,1,.3,1);
  --transition: 0.35s var(--ease);
}
[data-theme="dark"] {
  --bg:       #07080c;
  --bg2:      #0c0f18;
  --bg3:      #111520;
  --surface:  #13182a;
  --border:   #1e2540;
  --border2:  #2a3060;
  --accent:   #7c6af7;
  --cyan:     #00d4ff;
  --green:    #00ff9d;
  --amber:    #ffb400;
  --red:      #ff4060;
  --text:     #c8cce8;
  --textdim:  #484c6a;
  --textmid:  #7a80a8;
  --white:    #eceeff;
  --mono:     'JetBrains Mono', 'Courier New', monospace;
  --serif:    'Fraunces', Georgia, serif;
  --body:     'Source Serif 4', Georgia, serif;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }

body {
  background: var(--bg);
  color: var(--text);
  font-family: var(--body);
  min-height: 100vh;
  overflow-x: hidden;
  transition: none;
  -webkit-text-size-adjust: 100%;
  -webkit-overflow-scrolling: touch;
  scroll-behavior: smooth;
}

/* Safe area สำหรับ iPhone notch / Dynamic Island */
.page {
  padding-left: max(32px, env(safe-area-inset-left));
  padding-right: max(32px, env(safe-area-inset-right));
}

[data-theme="dark"] body::before {
  content: '';
  position: fixed; inset: 0;
  background:
    radial-gradient(1200px 600px at 12% -10%, rgba(124,106,247,0.18), transparent 60%),
    radial-gradient(900px 420px at 88% 5%, rgba(0,212,255,0.10), transparent 58%),
    linear-gradient(135deg, rgba(255,255,255,0.02), rgba(255,255,255,0));
  pointer-events: none; z-index: 0;
}

.page {
  position: relative;
  z-index: 1;
  isolation: isolate;
  max-width: 1100px;
  margin: 0 auto;
  padding-top: 0;
  padding-bottom: 80px;
}

[data-theme="dark"] .page {
  background-color: #0b1030;
  background-image:
    linear-gradient(180deg, rgba(7,8,12,0.60), rgba(7,8,12,0.52)),
    url("../assets/c__Users_zenca_AppData_Roaming_Cursor_User_workspaceStorage_d84a5e2b33737bce9fad6d62d6daac53_images_New_Products_and_Services_Business_Website_in_Violet_Dark_Blue_Neon_Pink_Gradient_Tech_Style__1_-1b4f29fb-2f11-4b4b-89f8-efe24fc99c72.png");
  background-size: cover;
  background-position: center top;
  background-repeat: no-repeat;
}

[data-theme="dark"] .page::before,
[data-theme="dark"] .page::after {
  content: '';
  position: absolute;
  border-radius: 999px;
  filter: blur(70px);
  pointer-events: none;
  z-index: -1;
  opacity: 0.45;
}

[data-theme="dark"] .page::before {
  width: 340px;
  height: 340px;
  top: 64px;
  left: -120px;
  background: radial-gradient(circle at center, rgba(124,106,247,0.42), rgba(124,106,247,0));
}

[data-theme="dark"] .page::after {
  width: 300px;
  height: 300px;
  top: 260px;
  right: -120px;
  background: radial-gradient(circle at center, rgba(0,212,255,0.28), rgba(0,212,255,0));
}

/* ═══ NAV TABS ═══════════════════════════ */
.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20px 0 0;
  margin-bottom: 0;
  gap: 20px;
}
.logo-wrap { display: flex; flex-direction: column; gap: 2px; }
.logo {
  font-family: var(--serif);
  font-size: 32px;
  letter-spacing: 0.15em;
  color: var(--white);
  line-height: 1;
}

.logo span { color: var(--accent); }
.logo-sub { font-size: 9px; letter-spacing: 0.3em; color: var(--textdim); text-transform: uppercase; font-family: var(--mono); }

.nav-tabs { display: flex; gap: 4px; }
.nav-tab {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--textdim);
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  padding: 8px 18px;
  border-radius: 3px;
  cursor: pointer;
  transition: all 0.2s;
}
.nav-tab:hover { border-color: var(--accent); color: var(--accent); }
.nav-tab.active { background: var(--accent); border-color: var(--accent); color: #fff; }

.topbar-right { display: flex; align-items: center; gap: 12px; }

/* THEME TOGGLE */
.theme-toggle {
  background: var(--bg2);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 4px;
  display: flex;
  gap: 2px;
  cursor: pointer;
}
.theme-opt {
  padding: 5px 12px;
  border-radius: 16px;
  font-size: 10px;
  letter-spacing: 0.1em;
  font-family: var(--mono);
  color: var(--textdim);
  transition: all 0.2s;
  cursor: pointer;
  border: none;
  background: transparent;
}
.theme-opt.on { background: var(--accent); color: #fff; }

/* ═══ DIVIDER ════════════════════════════ */
.divider { border: none; border-top: 1px solid var(--border); margin: 16px 0 0; }
.divider-thick { border: none; border-top: 2px solid var(--border2); margin: 0; }

/* ═══ PAGES ══════════════════════════════ */
.view { display: none; }
.view.active { display: block; }

/* ═══════════════════════════════════════════
   PAGE: SCANNER
═══════════════════════════════════════════ */
.hero {
  display: grid;
  grid-template-columns: 3fr 2fr;
  border-bottom: 1px solid var(--border);
  margin-bottom: 0;
}
.hero-main { padding: 48px 40px 48px 0; border-right: 1px solid var(--border); }
.hero-kicker {
  font-family: var(--mono);
  font-size: 9px; letter-spacing: 0.35em; text-transform: uppercase;
  color: var(--textdim); margin-bottom: 18px;
  display: flex; align-items: center; gap: 10px;
}
.hero-kicker::before { content: ''; width: 28px; height: 1px; background: var(--textdim); }
.hero-headline {
  font-family: var(--serif);
  font-size: clamp(28px, 3.5vw, 46px);
  font-weight: 700; line-height: 1.1; color: var(--white);
  margin-bottom: 16px;
}

[data-theme="dark"] .hero-headline { letter-spacing: 0.15em; }
.hero-body { font-size: 14px; font-weight: 300; color: var(--textmid); line-height: 1.8; margin-bottom: 28px; }

/* INPUT */
.input-wrap { display: flex; border: 2px solid var(--border2); background: var(--bg2); transition: border-color 0.2s; }
.input-wrap:focus-within { border-color: var(--accent); }
.url-input {
  flex: 1; border: none; outline: none; padding: 14px 18px;
  font-family: var(--mono); font-size: 12px; color: var(--white);
  background: transparent; letter-spacing: 0.04em;
}
.url-input::placeholder { color: var(--textdim); }
.scan-btn {
  background: var(--accent); color: #fff; border: none;
  padding: 14px 28px; font-family: var(--mono);
  font-size: 11px; font-weight: 500; letter-spacing: 0.2em;
  text-transform: uppercase; cursor: pointer;
  transition: opacity 0.2s; white-space: nowrap;
}
.scan-btn:hover { opacity: 0.85; }
.scan-btn:disabled { opacity: 0.35; cursor: not-allowed; }

.err-line { font-family: var(--mono); font-size: 10px; color: var(--red); margin-top: 8px; letter-spacing: 0.1em; display: none; }
.err-line.show { display: block; }

/* REALTIME PROGRESS */
.rt-progress { margin-top: 14px; display: none; }
.rt-progress.show { display: block; }
.rt-bar-wrap { height: 2px; background: var(--border); overflow: hidden; margin-bottom: 12px; }
.rt-bar-fill { height: 100%; background: var(--accent); width: 0%; transition: width 0.4s var(--ease); }
.rt-modules { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.rt-mod {
  display: flex; align-items: center; gap: 8px;
  font-family: var(--mono); font-size: 10px; color: var(--textdim);
  padding: 5px 10px; background: var(--bg3);
  border: 1px solid var(--border); border-radius: 2px;
  transition: all 0.3s;
}
.rt-mod.running { border-color: var(--accent); color: var(--accent); background: rgba(124,106,247,0.06); }
.rt-mod.done    { border-color: var(--green);  color: var(--green);  background: rgba(0,255,157,0.04); }
.rt-mod.fail    { border-color: var(--red);    color: var(--red);    background: rgba(255,64,96,0.04); }
.rt-icon { font-size: 11px; flex-shrink: 0; }

/* HERO SIDEBAR */
.hero-side { padding: 48px 0 48px 36px; display: flex; flex-direction: column; gap: 24px; }
.stat-card { padding-bottom: 20px; border-bottom: 1px solid var(--border); }
.stat-card:last-child { border-bottom: none; padding-bottom: 0; }
.stat-num { font-family: var(--serif); font-size: 38px; color: var(--white); line-height: 1; }
[data-theme="dark"] .stat-num { letter-spacing: 0.05em; }
.stat-lbl { font-size: 11px; color: var(--textdim); font-family: var(--mono); margin-top: 4px; letter-spacing: 0.1em; }

/* ═══ OWASP BADGE STRIP ══════════════════ */
.owasp-strip {
  background: var(--bg2); border-bottom: 1px solid var(--border);
  padding: 16px 0;
}
.owasp-inner { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.owasp-label { font-family: var(--mono); font-size: 9px; letter-spacing: 0.3em; color: var(--textdim); text-transform: uppercase; white-space: nowrap; margin-right: 4px; }
.owasp-badges { display: flex; gap: 6px; flex-wrap: wrap; flex: 1; }
.owasp-badge {
  font-family: var(--mono); font-size: 8px; letter-spacing: 0.1em;
  padding: 4px 10px; border-radius: 2px; border: 1px solid;
  white-space: nowrap; cursor: help; transition: all 0.2s;
}
.owasp-badge.covered { color: var(--green); border-color: rgba(0,255,157,0.3); background: rgba(0,255,157,0.06); }
.owasp-badge.partial { color: var(--amber); border-color: rgba(255,180,0,0.3); background: rgba(255,180,0,0.06); }
.owasp-badge.uncov   { color: var(--textdim); border-color: var(--border); background: transparent; opacity: 0.5; }
.owasp-summary { font-family: var(--mono); font-size: 9px; color: var(--accent); letter-spacing: 0.1em; white-space: nowrap; }

/* ═══ RESULTS ════════════════════════════ */
#results { display: none; }
#results.show { display: block; }

/* SCORE BANNER */
.score-banner {
  display: grid; grid-template-columns: auto 1fr auto;
  align-items: center; gap: 36px;
  padding: 36px 0; border-bottom: 1px solid var(--border);
}
.score-block { text-align: center; min-width: 120px; }
.score-num { font-family: var(--serif); font-size: 72px; line-height: 1; color: var(--white); transition: color 0.5s; }
[data-theme="dark"] .score-num { letter-spacing: 0.05em; }
.score-denom { font-family: var(--mono); font-size: 10px; letter-spacing: 0.2em; color: var(--textdim); margin-top: 4px; }

.score-info { flex: 1; }
.score-url { font-family: var(--mono); font-size: 11px; color: var(--textdim); word-break: break-all; margin-bottom: 10px; }
.risk-lbl { font-family: var(--serif); font-size: 26px; font-weight: 700; margin-bottom: 6px; }

.risk-lbl.LOW    { color: var(--green); }
.risk-lbl.MEDIUM { color: var(--amber); }
.risk-lbl.HIGH   { color: var(--red); }
.score-desc { font-size: 13px; font-weight: 300; color: var(--textmid); line-height: 1.7; max-width: 420px; }

/* ML CONFIDENCE */
.ml-confidence {
  margin-top: 14px; padding: 12px 14px;
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: 3px; display: flex; flex-direction: column; gap: 6px;
}
.ml-title { font-family: var(--mono); font-size: 8px; letter-spacing: 0.25em; text-transform: uppercase; color: var(--textdim); margin-bottom: 2px; }
.ml-bar-row { display: flex; align-items: center; gap: 8px; }
.ml-bar-label { font-family: var(--mono); font-size: 9px; color: var(--textdim); width: 36px; }
.ml-bar-track { flex: 1; height: 6px; background: var(--border); border-radius: 3px; overflow: hidden; }
.ml-bar-fill { height: 100%; border-radius: 3px; transition: width 1s var(--ease); }
.ml-bar-pct { font-family: var(--mono); font-size: 9px; width: 36px; text-align: right; }

.score-tally { display: flex; flex-direction: column; gap: 8px; min-width: 130px; }
.tally-row { display: flex; justify-content: space-between; align-items: center; }
.tally-k { font-family: var(--mono); font-size: 9px; letter-spacing: 0.15em; text-transform: uppercase; color: var(--textdim); }
.tally-v { font-family: var(--serif); font-size: 22px; line-height: 1; }
.tally-v.p { color: var(--green); } .tally-v.f { color: var(--red); } .tally-v.w { color: var(--amber); }
.tally-sep { border: none; border-top: 1px solid var(--border); }

/* SECTION HEADER */
.sec-hdr { padding: 24px 0 16px; display: flex; align-items: baseline; gap: 16px; }
.sec-title { font-family: var(--serif); font-size: 20px; color: var(--white); }

[data-theme="dark"] .sec-title { letter-spacing: 0.08em; }
.sec-rule { flex: 1; height: 1px; background: var(--border); }
.sec-count { font-family: var(--mono); font-size: 9px; letter-spacing: 0.2em; color: var(--textdim); }

/* SCANNER TABLE */
.scan-table { width: 100%; border-collapse: collapse; }
.scan-table thead tr { border-bottom: 2px solid var(--border2); }
.scan-table th { font-family: var(--mono); font-size: 8px; font-weight: 500; letter-spacing: 0.25em; text-transform: uppercase; color: var(--textdim); padding: 8px 14px; text-align: left; }
.scan-row { border-bottom: 1px solid var(--border); opacity: 0; transform: translateX(-8px); transition: opacity 0.4s, transform 0.4s, background 0.15s; }
.scan-row.vis { opacity: 1; transform: translateX(0); }
.scan-row:hover { background: rgba(124,106,247,0.03); }
.scan-table td { padding: 14px; vertical-align: top; }
.td-name { font-family: var(--serif); font-size: 14px; color: var(--white); white-space: nowrap; }
[data-theme="dark"] .td-name { letter-spacing: 0.06em; }
.td-desc { font-size: 12px; font-weight: 300; color: var(--textdim); }
.td-detail { font-family: var(--mono); font-size: 10px; color: var(--textmid); margin-top: 3px; }
.td-fix {
  font-family: var(--mono); font-size: 9px; margin-top: 6px;
  padding: 6px 10px; border-radius: 2px; line-height: 1.6;
  display: none;
}
.td-fix.show { display: block; }
.td-fix.fix-fail { background: rgba(255,64,96,0.06); border: 1px solid rgba(255,64,96,0.2); color: var(--red); }
.td-fix.fix-warn { background: rgba(255,180,0,0.06); border: 1px solid rgba(255,180,0,0.2); color: var(--amber); }
.td-fix.fix-pass { background: rgba(0,255,157,0.05); border: 1px solid rgba(0,255,157,0.15); color: var(--green); }
.fix-title { font-weight: 600; margin-bottom: 2px; letter-spacing: 0.1em; }

.status-pill {
  display: inline-block; font-family: var(--mono); font-size: 9px;
  font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase;
  padding: 4px 12px; border: 1px solid; border-radius: 2px;
}
.status-pill.PASS    { color: var(--green); border-color: rgba(0,255,157,0.3); background: rgba(0,255,157,0.06); }
.status-pill.FAIL    { color: var(--red);   border-color: rgba(255,64,96,0.3);  background: rgba(255,64,96,0.06); }
.status-pill.WARNING { color: var(--amber); border-color: rgba(255,180,0,0.3);  background: rgba(255,180,0,0.06); }

/* BOTTOM GRID */
.bottom-grid { display: grid; grid-template-columns: 1fr 1fr; border-top: 2px solid var(--border2); }
.bpanel { padding: 32px 0; }
.bpanel:first-child { padding-right: 36px; border-right: 1px solid var(--border); }
.bpanel:last-child  { padding-left: 36px; }
.panel-title { font-family: var(--mono); font-size: 8px; letter-spacing: 0.3em; text-transform: uppercase; color: var(--textdim); margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid var(--border); }

/* SCA */
.sca-row { display: flex; align-items: center; gap: 14px; margin-bottom: 12px; }
.sca-big { font-family: var(--serif); font-size: 52px; line-height: 1; color: var(--white); min-width: 54px; }
.sca-bars { display: flex; gap: 5px; }
.sca-bar { width: 24px; height: 24px; border-radius: 2px; background: var(--border); border: 1px solid var(--border2); transition: all 0.3s; }
.sca-bar.on { background: var(--red); border-color: var(--red); box-shadow: 0 0 8px rgba(255,64,96,0.4); }

/* VERDICT */
.verdict-body { font-size: 13px; font-weight: 300; color: var(--textmid); line-height: 1.85; }
.verdict-body strong { font-weight: 600; color: var(--text); }
.verdict-sig { margin-top: 14px; padding-top: 12px; border-top: 1px solid var(--border); font-family: var(--mono); font-size: 8px; letter-spacing: 0.2em; text-transform: uppercase; color: var(--textdim); }

/* EXPORT BTN */
.export-row { padding: 20px 0; border-top: 1px solid var(--border); display: flex; gap: 10px; align-items: center; }
.export-btn {
  background: transparent; border: 1px solid var(--border2); color: var(--textmid);
  font-family: var(--mono); font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase;
  padding: 10px 22px; border-radius: 3px; cursor: pointer; transition: all 0.2s;
}
.export-btn:hover { border-color: var(--accent); color: var(--accent); }
.export-btn.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.export-btn.primary:hover { opacity: 0.85; }
.export-note { font-family: var(--mono); font-size: 9px; color: var(--textdim); letter-spacing: 0.1em; }

/* ═══════════════════════════════════════════
   PAGE: DASHBOARD / HISTORY
═══════════════════════════════════════════ */
.dash-header { padding: 36px 0 24px; border-bottom: 1px solid var(--border); margin-bottom: 28px; display: flex; justify-content: space-between; align-items: flex-end; }
.dash-title { font-family: var(--serif); font-size: 36px; color: var(--white); }
[data-theme="dark"] .dash-title { letter-spacing: 0.1em; }
.dash-sub { font-size: 12px; color: var(--textdim); font-family: var(--mono); margin-top: 4px; }
.clear-btn { background: transparent; border: 1px solid var(--border); color: var(--textdim); font-family: var(--mono); font-size: 9px; letter-spacing: 0.2em; text-transform: uppercase; padding: 8px 16px; cursor: pointer; transition: all 0.2s; border-radius: 2px; }
.clear-btn:hover { border-color: var(--red); color: var(--red); }

.dash-stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 28px; }
.dstat {
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: 3px; padding: 20px;
}
.dstat-num { font-family: var(--serif); font-size: 36px; color: var(--white); line-height: 1; }
[data-theme="dark"] .dstat-num { letter-spacing: 0.05em; }
.dstat-lbl { font-family: var(--mono); font-size: 9px; letter-spacing: 0.15em; text-transform: uppercase; color: var(--textdim); margin-top: 6px; }

.timeline { display: flex; flex-direction: column; gap: 10px; }
.tl-empty { text-align: center; padding: 60px; font-family: var(--mono); font-size: 11px; color: var(--textdim); letter-spacing: 0.2em; border: 1px dashed var(--border); border-radius: 4px; }

.tl-item {
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: 3px; overflow: hidden;
  transition: border-color 0.2s;
  cursor: pointer;
}
.tl-item:hover { border-color: var(--accent); }
.tl-item.LOW    { border-left: 3px solid var(--green); }
.tl-item.MEDIUM { border-left: 3px solid var(--amber); }
.tl-item.HIGH   { border-left: 3px solid var(--red); }

.tl-head { display: flex; align-items: center; gap: 16px; padding: 16px 20px; }
.tl-score {
  font-family: var(--serif); font-size: 28px; line-height: 1;
  min-width: 44px; text-align: center;
}
.tl-score.LOW    { color: var(--green); }
.tl-score.MEDIUM { color: var(--amber); }
.tl-score.HIGH   { color: var(--red); }
.tl-info { flex: 1; }
.tl-url { font-family: var(--mono); font-size: 11px; color: var(--text); word-break: break-all; }
.tl-time { font-family: var(--mono); font-size: 9px; color: var(--textdim); margin-top: 3px; letter-spacing: 0.1em; }
.tl-badges { display: flex; gap: 6px; flex-wrap: wrap; }
.tl-badge { font-family: var(--mono); font-size: 8px; padding: 3px 8px; border-radius: 2px; letter-spacing: 0.08em; }
.tl-badge.pass { color: var(--green); background: rgba(0,255,157,0.08); border: 1px solid rgba(0,255,157,0.2); }
.tl-badge.fail { color: var(--red);   background: rgba(255,64,96,0.08);  border: 1px solid rgba(255,64,96,0.2); }
.tl-badge.warn { color: var(--amber); background: rgba(255,180,0,0.08);  border: 1px solid rgba(255,180,0,0.2); }
.tl-level { font-family: var(--mono); font-size: 10px; padding: 4px 12px; border-radius: 2px; font-weight: 500; letter-spacing: 0.12em; }
.tl-level.LOW    { color: var(--green); background: rgba(0,255,157,0.08);  border: 1px solid rgba(0,255,157,0.25); }
.tl-level.MEDIUM { color: var(--amber); background: rgba(255,180,0,0.08);  border: 1px solid rgba(255,180,0,0.25); }
.tl-level.HIGH   { color: var(--red);   background: rgba(255,64,96,0.08);  border: 1px solid rgba(255,64,96,0.25); }
.tl-del { background: transparent; border: none; color: var(--textdim); cursor: pointer; font-size: 14px; padding: 4px 8px; transition: color 0.2s; }
.tl-del:hover { color: var(--red); }

/* ═══════════════════════════════════════════
   PAGE: COMPARISON
═══════════════════════════════════════════ */
.cmp-header { padding: 36px 0 24px; border-bottom: 1px solid var(--border); margin-bottom: 28px; }
.cmp-title { font-family: var(--serif); font-size: 36px; color: var(--white); margin-bottom: 4px; }
[data-theme="dark"] .cmp-title { letter-spacing: 0.1em; }
.cmp-sub { font-family: var(--mono); font-size: 11px; color: var(--textdim); letter-spacing: 0.1em; }

.cmp-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 24px; }
.cmp-panel { background: var(--bg2); border: 1px solid var(--border); border-radius: 3px; padding: 24px; }
.cmp-panel-title { font-family: var(--mono); font-size: 8px; letter-spacing: 0.3em; text-transform: uppercase; color: var(--textdim); margin-bottom: 14px; }
.cmp-sel { width: 100%; background: var(--bg3); border: 1px solid var(--border2); color: var(--text); font-family: var(--mono); font-size: 11px; padding: 10px 12px; border-radius: 2px; outline: none; cursor: pointer; }
.cmp-preview { margin-top: 12px; }
.cmp-score-big { font-family: var(--serif); font-size: 48px; line-height: 1; }
[data-theme="dark"] .cmp-score-big { letter-spacing: 0.05em; }
.cmp-url-small { font-family: var(--mono); font-size: 10px; color: var(--textdim); margin-top: 4px; word-break: break-all; }

.cmp-run-btn { display: block; width: 100%; background: var(--accent); color: #fff; border: none; font-family: var(--mono); font-size: 11px; letter-spacing: 0.2em; text-transform: uppercase; padding: 14px; cursor: pointer; border-radius: 3px; transition: opacity 0.2s; margin-bottom: 24px; }
.cmp-run-btn:hover { opacity: 0.85; }

.cmp-result { display: none; }
.cmp-result.show { display: block; }

.cmp-score-row { display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 20px; margin-bottom: 24px; padding: 24px; background: var(--bg2); border: 1px solid var(--border); border-radius: 3px; }
.cmp-score-card { text-align: center; }
.cmp-scan-score { font-family: var(--serif); font-size: 56px; line-height: 1; }
.cmp-scan-url { font-family: var(--mono); font-size: 9px; color: var(--textdim); word-break: break-all; margin-top: 4px; }
.cmp-arrow { font-size: 24px; color: var(--textdim); text-align: center; }
.cmp-delta { font-family: var(--serif); font-size: 36px; text-align: center; margin-top: 8px; line-height: 1; }
.cmp-delta.better { color: var(--green); }
.cmp-delta.worse  { color: var(--red); }
.cmp-delta.same   { color: var(--textdim); }

.cmp-table { width: 100%; border-collapse: collapse; }
.cmp-table thead tr { border-bottom: 2px solid var(--border2); }
.cmp-table th { font-family: var(--mono); font-size: 8px; letter-spacing: 0.25em; text-transform: uppercase; color: var(--textdim); padding: 8px 12px; text-align: left; }
.cmp-table td { padding: 12px; border-bottom: 1px solid var(--border); font-family: var(--mono); font-size: 10px; }
.cmp-same   { color: var(--textdim); }
.cmp-better { color: var(--green); font-weight: 600; }
.cmp-worse  { color: var(--red);   font-weight: 600; }
.cmp-name   { color: var(--text);  }

/* FOOTER */
.footer { border-top: 1px solid var(--border); padding: 20px 0 0; display: flex; justify-content: space-between; font-family: var(--mono); font-size: 8px; letter-spacing: 0.2em; color: var(--textdim); text-transform: uppercase; opacity: 0.5; margin-top: 40px; }

/* ANIMATIONS */
@keyframes fadeUp { from{opacity:0;transform:translateY(16px)} to{opacity:1;transform:translateY(0)} }
.fade-up { animation: fadeUp 0.6s var(--ease) both; }
