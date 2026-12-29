"""Open-Source Configurable UI Template (Dynamic Owner Brand, D3.js v7 1:1 Pixel Timeline & Library)."""

CLEAN_HTML_SHELL = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="default" />
  <meta name="apple-mobile-web-app-title" content="__OWNER_NAME__" />
  <meta name="theme-color" content="#ffffff" />
  <link rel="manifest" href="manifest.json" />
  <link rel="icon" href="favicon.png" type="image/png" sizes="64x64" />
  <link rel="icon" href="icon.svg" type="image/svg+xml" />
  <link rel="shortcut icon" href="favicon.ico" />
  <link rel="apple-touch-icon" href="apple-touch-icon.png" />
  <title>__OWNER_NAME__</title>
  <style>
    :root {
      /* Strict 5-Level Typography Scale */
      --fs-xs: 12px;
      --fs-sm: 13px;
      --fs-base: 14px;
      --fs-md: 15px;
      --fs-lg: 18px;
      --fs-xl: 20px;

      /* Strict Geometry & Control Rhythm */
      --ctrl-h: 32px;
      --r-sm: 6px;
      --r-md: 8px;
      --r-lg: 10px;

      /* Light Palette */
      --bg: #ffffff;
      --pale: #f8fafc;
      --card: #ffffff;
      --line: #e5eaf0;
      --line-strong: #cbd5e1;
      --ink: #1e242d;
      --body: #475161;
      --muted: #6e7989;
      --faint: #94a0b0;
      --chip: #f1f4f8;
      --selected: #e8eef5;
      --blue: #1e3a5f;
      --blue-mid: #2b4f7e;
      --blue-soft: #edf3fa;
      --tick-sig: #b4c3d4;
      --emerald: #059669;
      --purple: #7c3aed;
      --amber: #d97706;
      --amber-bg: #fffbeb;
      --amber-line: #fde68a;
      --shadow-lg: -12px 0 36px rgba(15, 23, 42, 0.10);
      --shadow-pop: 0 8px 24px rgba(15, 23, 42, 0.12);
    }
    [data-theme="dark"] {
      --bg: #0f1319;
      --pale: #151a22;
      --card: #181e28;
      --line: #27303f;
      --line-strong: #3d4b61;
      --ink: #ecf1f8;
      --body: #c4cedc;
      --muted: #8b98aa;
      --faint: #647184;
      --chip: #222a38;
      --selected: #253042;
      --blue: #93c5fd;
      --blue-mid: #60a5fa;
      --blue-soft: #1d3049;
      --tick-sig: #4b5d74;
      --emerald: #34d399;
      --purple: #c084fc;
      --amber: #fbbf24;
      --amber-bg: #272012;
      --amber-line: #5c4514;
      --shadow-lg: -12px 0 40px rgba(0, 0, 0, 0.55);
      --shadow-pop: 0 10px 28px rgba(0, 0, 0, 0.58);
    }

    * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
    html, body { margin: 0; padding: 0; background: var(--bg); color: var(--body); overflow-x: hidden; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
      font-size: var(--fs-sm);
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
    }
    button, input, select { font: inherit; color: inherit; }
    button { cursor: pointer; border: 0; background: none; padding: 0; }
    a { color: var(--blue-mid); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .hidden { display: none !important; }

    .desktop-only { display: block; }
    .desktop-flex { display: inline-flex; }
    .mobile-only, .mobile-flex { display: none !important; }
    @media (max-width: 768px) {
      .desktop-only, .desktop-flex { display: none !important; }
      .mobile-only { display: block !important; }
      .mobile-flex { display: flex !important; }
    }

    /* ================= Unified Single-Line Sticky Top Header (No Left Sidebar!) ================= */
    .top-hdr {
      position: sticky; top: 0; z-index: 30;
      height: 52px; background: var(--bg); border-bottom: 1px solid var(--line);
    }
    .top-hdr-inner {
      max-width: 1440px; height: 100%; margin: 0 auto; padding: 0 28px;
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
    }
    @media (max-width: 768px) { .top-hdr-inner { padding: 0 14px; gap: 8px; } }
    .hdr-left, .hdr-right { display: flex; align-items: center; gap: 14px; min-width: 0; }
    @media (max-width: 768px) { .hdr-left, .hdr-right { gap: 8px; } }
    .owner-wrap {
      display: inline-flex; align-items: center; gap: 4px; flex-shrink: 0;
    }
    .brand {
      display: inline-flex; align-items: center; gap: 8px; color: var(--ink);
      font-size: var(--fs-lg); font-weight: 600; letter-spacing: -0.01em; flex-shrink: 0;
    }
    .owner-edit-btn {
      width: 22px; height: 22px; border-radius: 4px; color: var(--faint);
      font-size: var(--fs-xs); display: inline-flex; align-items: center; justify-content: center;
      opacity: 0; transition: opacity .15s, color .15s, background .15s;
    }
    .owner-wrap:hover .owner-edit-btn, .owner-edit-btn:focus-visible { opacity: 1; }
    .owner-edit-btn:hover { color: var(--ink); background: var(--chip); }
    .owner-name-input {
      height: 28px; width: 136px; padding: 0 8px; border-radius: var(--r-sm);
      border: 1px solid var(--blue-mid); background: var(--bg); color: var(--ink);
      font-size: var(--fs-md); font-weight: 600; outline: none;
    }
    .hdr-counts { font-size: var(--fs-xs); color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }
    @media (max-width: 1024px) { .hdr-counts { display: none; } }

    .theme-btn {
      width: var(--ctrl-h); height: var(--ctrl-h); border-radius: var(--r-sm); border: 1px solid var(--line);
      background: var(--card); color: var(--muted); display: inline-flex; align-items: center; justify-content: center; font-size: var(--fs-sm);
    }
    .theme-btn:hover { color: var(--ink); border-color: var(--line-strong); }

    .archive-trigger-btn {
      height: var(--ctrl-h); padding: 0 12px; border-radius: var(--r-sm);
      border: 1px solid var(--line-strong); background: var(--card);
      color: var(--ink); font-size: var(--fs-sm); font-weight: 500;
      display: inline-flex; align-items: center; justify-content: center; gap: 5px;
      white-space: nowrap; transition: border-color .12s, background .12s;
    }
    .archive-trigger-btn:hover { border-color: var(--blue-mid); background: var(--blue-soft); color: var(--blue); }

    /* ================= Main Content & Unified 32px Control Bar ================= */
    .main-wrap { min-width: 0; min-height: calc(100vh - 52px); display: flex; flex-direction: column; }
    .page {
      flex: 1; padding: 18px 28px 22px; max-width: 1440px; width: 100%; margin: 0 auto;
      display: flex; flex-direction: column; gap: 14px;
    }
    @media (max-width: 768px) { .page { padding: 12px 14px 24px; gap: 12px; } }

    .top-bar {
      min-height: var(--ctrl-h);
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
    }
    .title-grp { display: flex; align-items: center; gap: 12px; min-width: 0; flex-wrap: wrap; }
    .h1-title { font-size: var(--fs-lg); font-weight: 600; color: var(--ink); margin: 0; line-height: 1.25; }
    @media (max-width: 768px) {
      .hide-m-title { display: none; }
      .top-bar.m-compact { width: 100%; justify-content: space-between; }
    }
    .back-btn {
      height: var(--ctrl-h); padding: 0 10px; border-radius: var(--r-sm);
      font-size: var(--fs-sm); color: var(--muted); display: inline-flex; align-items: center; gap: 4px;
    }
    .back-btn:hover { color: var(--ink); background: var(--chip); }

    .controls-row {
      display: flex; flex-wrap: wrap; align-items: center; gap: 10px;
    }
    @media (max-width: 768px) {
      .controls-row { gap: 8px; width: 100%; justify-content: space-between; }
    }

    .seg {
      height: var(--ctrl-h);
      display: inline-flex; align-items: center; background: var(--chip);
      border-radius: var(--r-sm); padding: 3px; gap: 3px;
    }
    .seg button {
      height: 26px; padding: 0 11px; border-radius: 4px;
      font-size: var(--fs-sm); color: var(--muted);
      white-space: nowrap; border: 1px solid transparent;
      display: inline-flex; align-items: center; justify-content: center;
      transition: background .12s, color .12s;
    }
    .seg button:hover { color: var(--ink); }
    .seg button.active {
      background: var(--card); color: var(--ink); font-weight: 500;
      border-color: var(--line);
    }
    @media (max-width: 768px) {
      .seg button { padding: 0 9px; font-size: var(--fs-xs); }
    }

    .search-box {
      height: var(--ctrl-h); width: 210px; border: 1px solid var(--line); border-radius: var(--r-sm);
      background: var(--card); display: flex; align-items: center; gap: 6px; padding: 0 10px;
    }
    .search-box:focus-within { border-color: var(--blue-mid); }
    .search-box input { width: 100%; border: 0; background: none; outline: none; font-size: var(--fs-sm); color: var(--ink); }
    .search-box kbd { font-size: var(--fs-xs); color: var(--muted); }
    @media (max-width: 768px) {
      .search-box { width: 100%; background: var(--pale); }
      .search-box kbd { display: none; }
    }

    /* ================= Cards, Panels & Balanced 2-Column Grids ================= */
    #tl-overview-wrap, #tl-drill-wrap {
      flex: 1; display: flex; flex-direction: column; gap: 14px;
    }
    .chart-card {
      flex: 1; border: 1px solid var(--line); border-radius: var(--r-lg); background: var(--card);
      padding: 16px 20px; display: flex; flex-direction: column; justify-content: space-between; gap: 10px;
      min-width: 0;
    }
    @media (min-width: 769px) {
      #tl-tracks-card { min-height: calc(100vh - 134px); }
    }
    @media (max-width: 768px) { .chart-card { padding: 12px 14px; } }

    .micro-legend {
      min-height: 24px;
      display: flex; flex-wrap: wrap; gap: 16px; font-size: var(--fs-xs); color: var(--muted); align-items: center;
    }
    .zoom-pill {
      height: 24px; padding: 0 10px; border-radius: 99px; font-size: var(--fs-xs);
      background: var(--blue-soft); color: var(--blue); font-weight: 500;
      border: 1px solid var(--line); display: inline-flex; align-items: center; gap: 4px;
    }
    .zoom-pill:hover { border-color: var(--blue-mid); }

    /* Mobile Stacked Tracks */
    .m-tracks-wrap { display: flex; flex-direction: column; gap: 8px; }
    .m-track-box { padding: 6px; border-radius: var(--r-md); border: 1px solid transparent; }
    .m-track-box.clickable { cursor: pointer; }
    .m-track-box.clickable:active { background: var(--amber-bg); border-color: var(--amber-line); }
    .m-track-hdr { display: flex; justify-content: space-between; align-items: center; margin-bottom: 2px; }
    .m-track-name { font-size: var(--fs-sm); font-weight: 500; color: var(--ink); }
    .m-track-cnt { font-size: var(--fs-xs); color: var(--muted); font-variant-numeric: tabular-nums; }
    .m-xaxis { display: flex; justify-content: space-between; font-size: var(--fs-xs); color: var(--muted); padding: 2px 4px 0; }

    /* Domain Drill-Down 2-Column Layout */
    .drill-grid {
      flex: 1; display: grid; grid-template-columns: minmax(0, 1fr) 400px; gap: 16px; align-items: stretch;
    }
    @media (min-width: 1025px) {
      .drill-grid { min-height: calc(100vh - 134px); }
      .drill-grid > .stream-card { height: calc(100vh - 134px); }
      .drill-grid > .chart-card { min-height: calc(100vh - 134px); }
    }
    @media (max-width: 1024px) { .drill-grid { grid-template-columns: 1fr; gap: 12px; } }

    .ref-strip {
      min-height: 34px;
      display: flex; flex-wrap: wrap; align-items: center; gap: 6px;
      padding-bottom: 10px; border-bottom: 1px solid var(--line);
    }
    .ref-pill {
      height: 28px; padding: 0 10px; border-radius: var(--r-sm);
      font-size: var(--fs-xs); color: var(--muted); display: inline-flex; align-items: center;
    }
    .ref-pill:hover { color: var(--ink); background: var(--chip); }
    .ref-pill.active { color: var(--blue); background: var(--blue-soft); font-weight: 500; }

    /* Right Stream Panel */
    .stream-card {
      border: 1px solid var(--line); border-radius: var(--r-lg); background: var(--card);
      padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; min-width: 0;
    }
    @media (max-width: 768px) { .stream-card { padding: 14px; } }
    .stream-top { min-height: 28px; display: flex; justify-content: space-between; align-items: center; gap: 8px; }
    .stream-h2 { font-size: var(--fs-lg); font-weight: 600; color: var(--ink); margin: 0; line-height: 1.3; }
    .stream-cnt { font-size: var(--fs-xs); color: var(--muted); font-variant-numeric: tabular-nums; flex-shrink: 0; }
    .stream-sort-bar { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; }
    .stream-list { flex: 1; overflow-y: auto; display: flex; flex-direction: column; }
    .stream-item {
      width: 100%; text-align: left; padding: 10px 8px; border-radius: var(--r-sm);
      border-bottom: 1px solid var(--line); display: flex; flex-direction: column; gap: 4px;
      transition: background .12s, box-shadow .12s;
    }
    .stream-item:last-child { border-bottom: 0; }
    .stream-item:hover, .stream-item.is-linked {
      background: var(--blue-soft);
      box-shadow: inset 3px 0 0 var(--blue);
    }
    .stream-item-title {
      font-size: var(--fs-base); font-weight: 500; color: var(--ink); line-height: 1.42;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }
    .stream-item-meta { display: flex; align-items: center; gap: 6px; font-size: var(--fs-xs); color: var(--muted); }
    .dot-p { width: 6px; height: 6px; border-radius: 50%; background: var(--blue); display: inline-block; flex-shrink: 0; }
    .dot-s { width: 6px; height: 6px; border-radius: 50%; background: var(--tick-sig); display: inline-block; flex-shrink: 0; }

    /* ================= Full Knowledge Base (Uniform Fixed-Height Cards!) ================= */
    .lib-layout { flex: 1; display: grid; grid-template-columns: 224px minmax(0, 1fr); gap: 18px; align-items: start; }
    @media (max-width: 768px) { .lib-layout { grid-template-columns: 1fr; gap: 12px; } }
    .tree-box {
      border: 1px solid var(--line); border-radius: var(--r-lg); padding: 8px;
      background: var(--pale); display: grid; gap: 2px;
    }
    .tree-row {
      width: 100%; height: 30px; text-align: left; padding: 0 10px; border-radius: var(--r-sm);
      font-size: var(--fs-sm); color: var(--body); display: flex; justify-content: space-between; align-items: center;
      border: 1px solid transparent;
    }
    .tree-row:hover { background: var(--chip); color: var(--ink); }
    .tree-row.active { background: var(--card); color: var(--ink); font-weight: 500; border-color: var(--line); }
    .tree-child { padding-left: 20px; color: var(--muted); }
    .tree-cnt { font-size: var(--fs-xs); color: var(--muted); font-variant-numeric: tabular-nums; }

    .m-chip-bar { gap: 6px; overflow-x: auto; padding-bottom: 2px; scrollbar-width: none; width: 100%; }
    .m-chip-bar::-webkit-scrollbar { display: none; }
    .m-chip {
      height: 28px; padding: 0 11px; border-radius: var(--r-sm); background: var(--chip);
      color: var(--body); font-size: var(--fs-xs); white-space: nowrap; flex-shrink: 0;
      display: inline-flex; align-items: center;
    }
    .m-chip.active { background: var(--blue); color: #ffffff; font-weight: 500; }

    .cards-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(284px, 1fr)); gap: 12px; }
    @media (max-width: 768px) { .cards-grid { grid-template-columns: 1fr; gap: 10px; } }
    .note-card {
      height: 148px; text-align: left; padding: 14px 16px; border-radius: var(--r-lg);
      border: 1px solid var(--line); background: var(--card);
      display: flex; flex-direction: column; gap: 6px; transition: border-color .12s;
      overflow: hidden;
    }
    .note-card:hover { border-color: var(--blue-mid); }
    .note-card-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; height: 22px; flex-shrink: 0; }
    .note-card-date { font-size: var(--fs-xs); color: var(--muted); font-variant-numeric: tabular-nums; }
    .note-card-title {
      font-size: var(--fs-base); font-weight: 600; color: var(--ink); line-height: 1.4;
      display: -webkit-box; -webkit-line-clamp: 1; -webkit-box-orient: vertical; overflow: hidden; flex-shrink: 0;
    }
    .note-card-meta {
      font-size: var(--fs-xs); color: var(--muted); line-height: 1.35;
      display: -webkit-box; -webkit-line-clamp: 1; -webkit-box-orient: vertical; overflow: hidden; flex-shrink: 0;
    }
    .note-card-ex {
      font-size: var(--fs-sm); color: var(--body); line-height: 1.52;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }

    .pill {
      height: 20px; padding: 0 7px; border-radius: 4px;
      display: inline-flex; align-items: center; font-size: var(--fs-xs);
      background: var(--chip); color: var(--body); white-space: nowrap;
    }
    .pill-p { background: var(--blue-soft); color: var(--blue); font-weight: 500; }

    /* ================= Smart Viewport-Clamped Hover Card ================= */
    .hover-pop {
      position: fixed; z-index: 90; pointer-events: none;
      width: min(304px, calc(100vw - 24px)); padding: 12px 14px; border-radius: var(--r-md);
      background: var(--card); border: 1px solid var(--line-strong);
      box-shadow: var(--shadow-pop);
      display: flex; flex-direction: column; gap: 5px;
    }
    .hover-pop-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: var(--fs-xs); color: var(--muted); }
    .hover-pop-title { font-size: var(--fs-base); font-weight: 600; color: var(--ink); line-height: 1.4; }
    .hover-pop-tags { font-size: var(--fs-xs); color: var(--blue-mid); }
    .hover-pop-ex {
      font-size: var(--fs-sm); color: var(--body); line-height: 1.5;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }

    /* ================= Desktop Archive Modal ================= */
    .modal-mask {
      position: fixed; inset: 0; z-index: 80; background: rgba(15, 23, 42, 0.36);
      display: flex; align-items: center; justify-content: center; padding: 20px;
    }
    .modal-box {
      width: min(540px, 100%); border-radius: var(--r-lg); background: var(--card);
      border: 1px solid var(--line); box-shadow: var(--shadow-pop);
      padding: 18px 20px; display: flex; flex-direction: column; gap: 14px;
      max-height: 90vh; overflow-y: auto;
    }
    .modal-title { font-size: var(--fs-lg); font-weight: 600; color: var(--ink); margin: 0; }
    .form-field { display: flex; flex-direction: column; gap: 6px; }
    .form-lbl { font-size: var(--fs-sm); font-weight: 500; color: var(--ink); }
    .form-input, .form-select {
      height: var(--ctrl-h); border: 1px solid var(--line-strong); border-radius: var(--r-sm);
      background: var(--bg); padding: 0 10px; font-size: var(--fs-sm); color: var(--ink); width: 100%;
    }
    .drop-zone {
      border: 1.5px dashed var(--line-strong); border-radius: var(--r-md); padding: 20px 14px;
      text-align: center; background: var(--pale); cursor: pointer; font-size: var(--fs-sm); color: var(--muted);
    }
    .drop-zone:hover { border-color: var(--blue-mid); color: var(--ink); }
    .tag-pick-grid { display: flex; flex-wrap: wrap; gap: 6px; max-height: 116px; overflow-y: auto; padding: 2px 0; }
    .tag-pick {
      height: 24px; padding: 0 9px; border-radius: 4px; border: 1px solid var(--line);
      background: var(--pale); font-size: var(--fs-xs); color: var(--body);
      display: inline-flex; align-items: center;
    }
    .tag-pick.on { background: var(--blue-soft); border-color: var(--blue); color: var(--blue); font-weight: 500; }
    .btn-primary {
      height: var(--ctrl-h); padding: 0 14px; border-radius: var(--r-sm);
      background: var(--blue); color: #ffffff; font-size: var(--fs-sm); font-weight: 500;
      display: inline-flex; align-items: center; justify-content: center; text-decoration: none;
    }
    .btn-primary:hover { text-decoration: none; opacity: 0.94; }
    .btn-primary:disabled { opacity: 0.55; cursor: default; }
    .btn-quiet {
      height: var(--ctrl-h); padding: 0 11px; border-radius: var(--r-sm); border: 1px solid var(--line);
      background: var(--card); font-size: var(--fs-sm); color: var(--body); white-space: nowrap;
      display: inline-flex; align-items: center; justify-content: center;
    }
    .btn-quiet:hover { border-color: var(--line-strong); color: var(--ink); text-decoration: none; }

    /* ================= Slide-Over Reader Drawer & Standardized Image Stage ================= */
    .backdrop {
      position: fixed; inset: 0; z-index: 60; background: rgba(15, 23, 42, 0.32);
      opacity: 0; pointer-events: none; transition: opacity .18s;
    }
    .backdrop.open { opacity: 1; pointer-events: auto; }
    .drawer {
      position: fixed; top: 0; right: 0; bottom: 0; z-index: 70;
      width: min(920px, 100vw); background: var(--card); border-left: 1px solid var(--line);
      box-shadow: var(--shadow-lg); display: flex; flex-direction: column;
      transform: translateX(102%); transition: transform .22s cubic-bezier(.2,.8,.2,1), width .18s;
    }
    .drawer.open { transform: translateX(0); }
    .drawer.fullscreen { width: 100vw; border-left: 0; }
    .drawer-bar {
      height: 48px; padding: 0 16px; border-bottom: 1px solid var(--line);
      background: var(--pale); display: flex; align-items: center; justify-content: space-between; gap: 8px;
    }
    .drawer-body { flex: 1; overflow-y: auto; display: grid; grid-template-columns: minmax(0, 1fr); }
    .drawer-body.has-toc { grid-template-columns: 200px minmax(0, 1fr); }
    .drawer.fullscreen .drawer-body.has-toc { grid-template-columns: 224px minmax(0, 820px); justify-content: center; }
    @media (max-width: 768px) {
      .drawer-body.has-toc { grid-template-columns: 1fr; }
      .toc-rail { display: none; }
    }
    .toc-rail {
      position: sticky; top: 0; align-self: start; max-height: calc(100vh - 48px);
      overflow-y: auto; padding: 16px 12px; border-right: 1px solid var(--line); font-size: var(--fs-xs);
    }
    .toc-a { display: block; padding: 4px 6px; border-radius: 4px; color: var(--muted); line-height: 1.45; }
    .toc-a:hover { background: var(--chip); color: var(--ink); text-decoration: none; }
    .toc-2 { padding-left: 12px; }
    .toc-3 { padding-left: 20px; }

    .article-box { padding: 24px 32px 64px; max-width: 780px; width: 100%; margin: 0 auto; min-width: 0; }
    @media (max-width: 768px) { .article-box { padding: 16px 16px 52px; } }
    .rd-title { font-size: var(--fs-xl); font-weight: 600; color: var(--ink); margin: 0; line-height: 1.38; }

    .md-body { font-size: var(--fs-md); line-height: 1.78; color: var(--body); word-break: break-word; }
    .md-body h1, .md-body h2 {
      font-size: var(--fs-lg); color: var(--ink); font-weight: 600;
      margin: 1.6em 0 0.6em; padding-bottom: 6px; border-bottom: 1px solid var(--line); line-height: 1.35;
    }
    .md-body h3, .md-body h4 {
      font-size: var(--fs-md); color: var(--ink); font-weight: 600;
      margin: 1.35em 0 0.45em; line-height: 1.4;
    }
    .md-body p { margin: 0 0 1em; }
    .md-body ul, .md-body ol { margin: 0 0 1em; padding-left: 1.4em; }
    .md-body li { margin-bottom: 0.3em; }
    .md-body code {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: var(--fs-sm);
      background: var(--chip); color: var(--ink); padding: 2px 6px; border-radius: 4px;
    }
    .code-wrap { margin: 14px 0 18px; border: 1px solid var(--line); border-radius: var(--r-md); background: var(--pale); overflow: hidden; }
    .code-lang { padding: 4px 12px; font-size: var(--fs-xs); color: var(--faint); border-bottom: 1px solid var(--line); background: var(--chip); display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .copy-code-btn { font-size: var(--fs-xs); color: var(--blue-mid); font-weight: 500; padding: 1px 7px; border-radius: 4px; background: var(--card); border: 1px solid var(--line); }
    .copy-code-btn:hover { border-color: var(--blue-mid); color: var(--ink); }
    .code-wrap pre { margin: 0; padding: 12px 14px; overflow-x: auto; line-height: 1.55; }
    .code-wrap pre code { background: none; padding: 0; font-size: var(--fs-sm); }
    .md-body blockquote {
      margin: 14px 0; padding: 10px 16px; border-left: 3px solid var(--blue-mid);
      background: var(--pale); border-radius: 0 var(--r-sm) var(--r-sm) 0; font-size: var(--fs-base);
    }
    .md-alert { margin: 14px 0; padding: 12px 14px; border-radius: var(--r-md); border: 1px solid var(--line); background: var(--pale); }
    .md-alert-title { font-size: var(--fs-sm); font-weight: 600; color: var(--ink); margin-bottom: 4px; }
    .table-wrap { margin: 14px 0 18px; overflow-x: auto; border: 1px solid var(--line); border-radius: var(--r-md); }
    .md-body table { width: 100%; border-collapse: collapse; font-size: var(--fs-sm); }
    .md-body th, .md-body td { padding: 8px 12px; border-bottom: 1px solid var(--line); border-right: 1px solid var(--line); vertical-align: top; }
    .md-body th:last-child, .md-body td:last-child { border-right: 0; }
    .md-body tr:last-child td { border-bottom: 0; }
    .md-body th { background: var(--pale); color: var(--ink); font-weight: 600; white-space: nowrap; }

    /* Standardized Media Stage: Uniform max-height & framed stage so tall/wide images never look chaotic */
    .md-fig {
      margin: 16px 0; padding: 14px; border-radius: var(--r-md);
      border: 1px solid var(--line); background: var(--pale); text-align: center;
    }
    .md-fig img, .md-body > p > img {
      display: block; margin: 0 auto;
      max-width: 100%; width: auto; height: auto;
      max-height: 380px; object-fit: contain;
      border-radius: 4px; cursor: zoom-in;
    }
    .md-fig img[src$=".svg"], .md-body > p > img[src$=".svg"] {
      width: 100%; max-height: 490px; background: #ffffff; padding: 6px;
    }
    .md-body > p > img {
      margin: 14px auto; padding: 10px; border: 1px solid var(--line); background: var(--pale); border-radius: var(--r-md);
    }
    @media (max-width: 768px) {
      .md-fig img, .md-body > p > img { max-height: 240px; }
      .md-fig img[src$=".svg"], .md-body > p > img[src$=".svg"] { max-height: 320px; }
    }
    .md-fig figcaption { font-size: var(--fs-xs); color: var(--muted); margin-top: 8px; line-height: 1.4; }
    .mermaid-wrap {
      margin: 16px 0; padding: 14px; border-radius: var(--r-md);
      border: 1px solid var(--line); background: var(--pale); overflow-x: auto; text-align: center;
    }
    .mermaid-wrap svg { max-width: 100%; max-height: 360px; height: auto !important; }

    .lightbox {
      position: fixed; inset: 0; z-index: 100; background: rgba(10, 14, 20, 0.88);
      display: none; align-items: center; justify-content: center; padding: 20px; cursor: zoom-out;
    }
    .lightbox.open { display: flex; }
    .lightbox img { max-width: 94vw; max-height: 90vh; object-fit: contain; border-radius: var(--r-sm); }
    .lightbox img[src$=".svg"] { background: #ffffff; padding: 10px; width: min(1180px, 94vw); }

      </style>
</head>
<body>
  <!-- Single Unified Sticky Top Header (Zero Left-Sidebar Duplication) -->
  <header class="top-hdr">
    <div class="top-hdr-inner">
      <div class="hdr-left">
        <div class="owner-wrap" id="owner-wrap">
          <button class="brand" id="brand-btn" onclick="resetHome()" ondblclick="event.preventDefault();startEditPersonalName()" title="Back to Timeline (double-click or click ✎ to customize your name)">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round">
              <path d="M19.8 13.6 A8.2 8.2 0 1 1 10.4 3.9"/>
              <path d="M15.8 13.2 A4.4 4.4 0 1 1 10.8 7.8"/>
              <path d="M17.2 3.4 L18.1 5.9 L20.6 6.8 L18.1 7.7 L17.2 10.2 L16.3 7.7 L13.8 6.8 L16.3 5.9 Z" fill="currentColor" stroke="none"/>
            </svg>
            <span id="brand-label">__OWNER_NAME__</span>
          </button>
          <input id="owner-name-input" class="owner-name-input hidden" type="text" maxlength="32" aria-label="Customize personal signature" />
          <button class="owner-edit-btn" id="owner-edit-btn" type="button" onclick="startEditPersonalName()" title="Customize personal signature">✎</button>
        </div>
        <div class="seg" id="hdr-nav-seg">
          <button class="top-nav active" data-view="timeline" onclick="switchView('timeline')">Timeline</button>
          <button class="top-nav" data-view="library" onclick="switchView('library')">Library</button>
        </div>
        <span class="hdr-counts" id="hdr-counts"></span>
      </div>
      <div class="hdr-right">
        <button class="btn-quiet desktop-flex" id="hdr-focus-btn" onclick="openDoc('atlas-inbox-questions')">Focus →</button>
        <button class="theme-btn mobile-flex" id="m-focus-btn" onclick="openDoc('atlas-inbox-questions')" title="Current Focus">◎</button>
        <button class="btn-quiet hidden" id="btn-sync-cloud" onclick="triggerCloudSync()" title="Sync cloud">↻ Sync</button>
        <button class="archive-trigger-btn desktop-flex" id="btn-open-archive" onclick="openArchiveModal()">+ Archive</button>
        <button class="theme-btn" id="btn-lang-toggle" onclick="toggleLang()" title="Switch English / 中文" style="width:auto;padding:0 9px;font-size:var(--fs-xs);font-weight:600;">中文</button>
        <button class="theme-btn" onclick="toggleTheme()" title="Toggle dark/light theme">◐</button>
      </div>
    </div>
  </header>

  <main class="main-wrap">
      <!-- VIEW 1: 时间总览 & 主域下钻 -->
      <section id="view-timeline" class="page">
        <div id="tl-overview-wrap">
          <div class="top-bar">
            <div class="micro-legend">
              <span id="leg-notes">■ Notes L0–L3 (height = depth)</span>
              <span id="leg-top">● Landmarks (Top 5%)</span>
              <span id="leg-sig">| Signals</span>
              <button class="zoom-pill hidden" id="tl-zoom-reset" onclick="resetHomeZoom()"></button>
            </div>
            <div class="controls-row">
              <div class="seg" id="tl-range-seg">
                <button class="active" data-range="1y" onclick="setTimeRange('1y')">Last 1Y</button>
                <button data-range="all" onclick="setTimeRange('all')">All</button>
              </div>
              <div class="seg" id="tl-depth-seg">
                <button class="active" data-depth="all" onclick="setDepthFilter('all')">All</button>
                <button data-depth="L23" onclick="setDepthFilter('L23')">L2+L3</button>
                <button data-depth="L3" onclick="setDepthFilter('L3')">L3</button>
              </div>
            </div>
          </div>

          <!-- 1:1 Pixel D3 Interactive 7-Track Timeline Card -->
          <div class="chart-card" id="tl-tracks-card">
            <div class="desktop-only" id="tl-desktop-svg" style="flex:1;display:flex;align-items:center;width:100%;min-height:540px;"></div>
            <div class="mobile-only" id="tl-mobile-tracks"></div>
          </div>
        </div>

        <!-- 1:1 Pixel D3 Domain Drill-Down -->
        <div id="tl-drill-wrap" class="hidden">
          <div class="top-bar m-compact">
            <div class="title-grp">
              <button class="back-btn" onclick="closeDrill()">← <span class="desktop-only" style="display:inline;">时间总览</span></button>
              <h1 class="h1-title" id="drill-title"></h1>
            </div>
            <div class="controls-row" style="width:auto;">
              <div class="seg" id="drill-range-seg">
                <button class="active" data-range="1y" onclick="setTimeRange('1y')">近 1 年</button>
                <button data-range="all" onclick="setTimeRange('all')">全部</button>
              </div>
              <div class="seg desktop-flex" id="drill-depth-seg">
                <button class="active" data-depth="all" onclick="setDepthFilter('all')">全部</button>
                <button data-depth="L23" onclick="setDepthFilter('L23')">L2+L3</button>
                <button data-depth="L3" onclick="setDepthFilter('L3')">L3</button>
              </div>
            </div>
          </div>

          <div class="drill-grid">
            <div class="chart-card" id="drill-stage-card"></div>
            <div class="stream-card">
              <div class="stream-top">
                <div style="display:flex;align-items:center;gap:8px;min-width:0;">
                  <h2 class="stream-h2" id="drill-list-title"></h2>
                  <button class="zoom-pill hidden" id="drill-zoom-reset" onclick="resetDrillZoom()"></button>
                </div>
                <span class="stream-cnt" id="drill-list-cnt"></span>
              </div>
              <div class="stream-sort-bar">
                <div class="seg" id="drill-sort-seg">
                  <button class="active" data-sort="time" onclick="setSortBy('time')">时间 ↓</button>
                  <button data-sort="depth" onclick="setSortBy('depth')">内化度</button>
                  <button data-sort="activity" onclick="setSortBy('activity')">活跃度</button>
                </div>
                <div class="seg" id="drill-scope-seg">
                  <button class="active" data-scope="all" onclick="setDrillScope('all')">全部</button>
                  <button data-scope="personal" onclick="setDrillScope('personal')">个人</button>
                </div>
              </div>
              <div class="stream-list" id="drill-stream-list"></div>
            </div>
          </div>
        </div>
      </section>

      <!-- VIEW 2: 全知识库 -->
      <section id="view-library" class="page hidden">
        <div class="top-bar">
          <div class="controls-row">
            <div class="seg" id="lib-src-seg">
              <button class="active" data-src="all" onclick="setLibSrc('all')">全部</button>
              <button data-src="personal" onclick="setLibSrc('personal')">个人</button>
              <button data-src="signal" onclick="setLibSrc('signal')">采集</button>
            </div>
            <div class="seg" id="lib-lvl-seg">
              <button class="active" data-lvl="all" onclick="setLibLvl('all')">全层级</button>
              <button data-lvl="L23" onclick="setLibLvl('L23')">L2+L3</button>
              <button data-lvl="L3" onclick="setLibLvl('L3')">L3</button>
            </div>
          </div>
          <div class="search-box mobile-flex">
            <span style="color:var(--muted);">⌕</span>
            <input id="lib-q-m" type="search" placeholder="搜索标题、标签、正文…" oninput="syncSearch(this.value)" />
          </div>
          <div class="m-chip-bar mobile-flex" id="lib-m-chips"></div>
          <div class="controls-row desktop-flex">
            <div class="seg" id="lib-sort-seg">
              <button class="active" data-sort="time" onclick="setSortBy('time')">时间 ↓</button>
              <button data-sort="depth" onclick="setSortBy('depth')">内化度</button>
              <button data-sort="activity" onclick="setSortBy('activity')">活跃度</button>
            </div>
            <div class="search-box">
              <span style="color:var(--muted);">⌕</span>
              <input id="lib-q" type="search" placeholder="搜索…" oninput="syncSearch(this.value)" />
              <kbd>/</kbd>
            </div>
          </div>
        </div>

        <div class="lib-layout">
          <aside class="tree-box desktop-only" id="lib-tree"></aside>
          <div>
            <div class="cards-grid" id="lib-cards"></div>
            <div id="lib-more" style="margin-top:16px;text-align:center;"></div>
          </div>
        </div>
      </section>
  </main>

  <!-- Instant Hover Floating Card -->
  <div id="hover-pop" class="hover-pop hidden"></div>

  <!-- Desktop Local Path & Browser Guided Sandbox Archiving Modal -->
  <div class="modal-mask hidden" id="archive-modal" onclick="if(event.target===this)closeArchiveModal()">
    <div class="modal-box">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <h2 class="modal-title" id="arch-modal-heading">归档文档入库</h2>
          <span class="pill pill-p hidden" id="arch-sandbox-badge">浏览器体验沙盒</span>
        </div>
        <button class="btn-quiet" onclick="closeArchiveModal()">✕</button>
      </div>

      <div id="arch-desktop-form" style="display:flex;flex-direction:column;gap:14px;">
        <div class="seg" id="arch-tab-seg" style="align-self:flex-start;">
          <button class="active" data-atab="compose" id="arch-tab-btn-compose" onclick="setArchTab('compose')">引导试写</button>
          <button data-atab="path" id="arch-tab-btn-path" onclick="setArchTab('path')">本地路径</button>
          <button data-atab="upload" onclick="setArchTab('upload')">拖入 .md</button>
          <button data-atab="flomo" onclick="setArchTab('flomo')">写闪念</button>
        </div>

        <div id="arch-pane-compose" class="form-field">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
            <label class="form-lbl" id="arch-compose-lbl" style="margin:0;">Write or load a sample Markdown note (live auto-tagging & L0–L3 depth inference)</label>
          </div>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            <button type="button" class="tag-pick" id="btn-preset-practice" onclick="fillDemoPreset('practice')">Sample: Project Postmortem (L3)</button>
            <button type="button" class="tag-pick" id="btn-preset-thought" onclick="fillDemoPreset('thought')">Sample: Mental Model (L2)</button>
            <button type="button" class="tag-pick" id="btn-preset-reading" onclick="fillDemoPreset('reading')">Sample: Book Synthesis (L1)</button>
          </div>
          <textarea class="form-input" id="arch-compose-text" rows="7" style="height:auto;min-height:152px;padding:10px 12px;resize:vertical;line-height:1.6;font-family:inherit;" placeholder="# Note Title&#10;&#10;Paste or draft a few paragraphs — domain, tags, and L0–L3 synthesis depth are inferred automatically and plotted onto the timeline…"></textarea>
        </div>

        <div id="arch-pane-path" class="form-field hidden">
          <label class="form-lbl" id="arch-path-lbl">Local .md file or folder path (resolves relative images automatically)</label>
          <div style="display:flex;gap:8px;">
            <input class="form-input" id="arch-local-path" type="text" placeholder="e.g. ~/Downloads/note.md or ~/Documents/ObsidianVault" />
            <button class="btn-quiet" id="btn-pick-file" onclick="pickNativePath('file')">Pick File…</button>
            <button class="btn-quiet" id="btn-pick-folder" onclick="pickNativePath('folder')">Pick Folder…</button>
          </div>
        </div>

        <div id="arch-pane-upload" class="form-field hidden">
          <label class="form-lbl" id="arch-up-top-lbl">Select or drag-and-drop .md files from your computer (batch supported)</label>
          <label class="drop-zone" id="arch-dropzone">
            <input id="arch-file-input" type="file" multiple accept=".md,.markdown,.png,.jpg,.jpeg,.webp,.svg,.pdf" style="display:none;" onchange="updateUploadLabel()" />
            <div id="arch-upload-lbl">Click to choose or drop .md files here</div>
          </label>
        </div>

        <div id="arch-pane-flomo" class="form-field hidden">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
            <label class="form-lbl" id="arch-flomo-lbl" style="margin:0;">Append to bottom Quick Memos stream (⌘+Enter to submit)</label>
            <button type="button" class="tag-pick" id="btn-preset-flomo" onclick="fillDemoPreset('flomo')">Load sample memo</button>
          </div>
          <textarea class="form-input" id="arch-flomo-text" rows="5" style="height:auto;min-height:116px;padding:10px 12px;resize:vertical;line-height:1.6;font-family:inherit;" placeholder="Jot a fleeting observation, design insight, or quick reflection…"></textarea>
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:4px;">
            <span style="font-size:var(--fs-xs);color:var(--muted);" id="arch-ftag-caption">Tag:</span>
            <div class="seg" id="arch-flomo-tag-seg">
              <button type="button" class="active" data-ftag="auto" onclick="setFlomoTag('auto')">Auto</button>
              <button type="button" data-ftag="Reflection" onclick="setFlomoTag('Reflection')">#Reflection</button>
              <button type="button" data-ftag="Reading" onclick="setFlomoTag('Reading')">#Reading</button>
              <button type="button" data-ftag="Daily" onclick="setFlomoTag('Daily')">#Daily</button>
            </div>
          </div>
        </div>

        <div id="arch-dest-wrap" style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <span class="form-lbl" id="arch-dest-lbl" style="margin:0;">Destination</span>
          <div class="seg" id="arch-dest-seg">
            <button type="button" class="active" data-adest="auto" onclick="setArchDest('auto')">Auto-Route to Domain</button>
            <button type="button" data-adest="flomo" onclick="setArchDest('flomo')">Quick Memos</button>
          </div>
        </div>

        <div class="md-alert" id="arch-rule-tip" style="margin:0;padding:10px 12px;font-size:var(--fs-sm);">
          <div style="font-weight:600;color:var(--ink);margin-bottom:3px;" id="arch-rule-title">自动打标与时间轴实时入轨</div>
          <div style="color:var(--body);line-height:1.5;" id="arch-rule-desc">依据词表语义锚点与结构特征自动判定主域、体裁、内化度（<code>L0–L3</code>）与二级标签。</div>
        </div>

        <div id="arch-sandbox-tools" class="hidden" style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;padding-top:2px;font-size:var(--fs-xs);color:var(--muted);">
          <span id="arch-sandbox-hint">仅保存在当前浏览器本地，不会上传服务器</span>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            <button type="button" class="tag-pick" id="btn-toggle-demo-data" onclick="toggleHideBuiltInDemo()">隐藏内置模拟数据</button>
            <button type="button" class="tag-pick" id="btn-clear-sandbox" onclick="clearSandboxEntries()">重置试写记录</button>
          </div>
        </div>

        <div style="display:flex;flex-direction:column;gap:7px;font-size:var(--fs-sm);color:var(--body);" id="arch-del-outer">
          <label style="display:flex;align-items:center;gap:8px;cursor:pointer;" id="arch-del-wrap">
            <input type="checkbox" id="arch-chk-del" />
            <span>归档成功后删除原路径下的源 .md 文件（移动模式）</span>
          </label>
        </div>

        <div id="arch-status" style="font-size:var(--fs-sm);color:var(--blue-mid);min-height:18px;line-height:1.55;"></div>

        <div style="display:flex;justify-content:flex-end;gap:10px;">
          <button class="btn-quiet" onclick="closeArchiveModal()">关闭</button>
          <button class="btn-primary" id="arch-submit-btn" onclick="submitArchive()">自动打标并归入时间轴</button>
        </div>
      </div>
    </div>
  </div>

  <!-- Slide-Over Reader Drawer -->
  <div class="backdrop" id="backdrop" onclick="closeReader()"></div>
  <aside class="drawer" id="drawer">
    <div class="drawer-bar">
      <div style="display:flex;align-items:center;gap:10px;min-width:0;">
        <button class="btn-quiet" onclick="closeReader()">✕ 关闭</button>
        <span id="rd-crumb" style="font-size:var(--fs-xs);color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;"></span>
      </div>
      <div style="display:flex;gap:8px;align-items:center;">
        <button class="btn-quiet" id="rd-prev" onclick="stepReader(-1)">←</button>
        <button class="btn-quiet" id="rd-next" onclick="stepReader(1)">→</button>
        <button class="btn-quiet desktop-only" id="rd-full" onclick="toggleFull()">⤢ 宽屏</button>
        <a class="btn-quiet hidden" id="rd-edit" href="#" target="_blank" rel="noopener">编辑 ↗</a>
        <a class="btn-quiet" id="rd-gh" href="#" target="_blank" rel="noopener">原档 ↗</a>
      </div>
    </div>
    <div class="drawer-body" id="drawer-body">
      <nav class="toc-rail" id="rd-toc"></nav>
      <article class="article-box">
        <div id="rd-head" style="padding-bottom:14px;margin-bottom:18px;border-bottom:1px solid var(--line);"></div>
        <div class="md-body" id="rd-content"></div>
      </article>
    </div>
  </aside>

  <div class="lightbox" id="lightbox" onclick="this.classList.remove('open')">
    <img id="lightbox-img" src="" alt="" />
  </div>

  <script src="d3.v7.min.js"></script>
  <script src="gsap.min.js"></script>
  <script src="data-overview.js"></script>
  <script defer src="data-bodies.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
  <script>
    const OV = window.ATLAS_OVERVIEW;
    let personalName = localStorage.getItem('kb-personal-name') || (OV && OV.config && OV.config.ownerName) || "__OWNER_NAME__";
    if (!OV) throw new Error('ATLAS_OVERVIEW payload missing');
    if (!window.d3) throw new Error('D3 v7 runtime missing');

    const TAGS = OV.catalog.tags;
    const TAG_BY_ID = new Map(TAGS.map(t => [t.id, t]));
    const ROOTS = TAGS.filter(t => t.depth === 1);
    const DOMAIN_COLORS = ['#1e3a5f', '#0284c7', '#4f46e5', '#d97706', '#059669'];

    let API_BASE = ['127.0.0.1', 'localhost'].includes(location.hostname) ? '' : 'http://127.0.0.1:8765';

    const ITEMS = [];
    const ITEM_MAP = new Map();
    const MEMBERS = new Map();
    const LANDMARK_IDS = new Set();

    const BASE_NOTES = [...OV.notes];
    const BASE_FLOMO_NOTES = [...(OV.flomoNotes || [])];
    const BASE_FLOMO = [...OV.flomo];
    const BASE_SIGNALS = [...OV.signals];

    function loadSandboxList(key) {
      try { return JSON.parse(localStorage.getItem(key) || '[]') || []; } catch (_) { return []; }
    }
    function saveSandboxList(key, arr) {
      try { localStorage.setItem(key, JSON.stringify(arr)); } catch (_) {}
    }

    function addMember(tid, id) {
      if (!MEMBERS.has(tid)) MEMBERS.set(tid, new Set());
      MEMBERS.get(tid).add(id);
    }

    function parseYMD(dt) {
      if (!dt || dt.length < 4) return { y: 2026, m: 6, d: 15 };
      const y = parseInt(dt.slice(0, 4), 10) || 2026;
      const m = dt.length >= 7 ? (parseInt(dt.slice(5, 7), 10) || 6) : 6;
      const d = dt.length >= 10 ? (parseInt(dt.slice(8, 10), 10) || 15) : 15;
      return { y, m: Math.min(12, Math.max(1, m)), d: Math.min(31, Math.max(1, d)) };
    }

    function toDateObj(dt) {
      const { y, m, d } = parseYMD(dt);
      return new Date(y, m - 1, d, 12, 0, 0);
    }

    let maxDateStr = '2026-12-28';
    let maxY = 2026;
    let maxM = 12;
    let end1YMonthIdx = maxY * 12 + (maxM - 1);
    let start1YMonthIdx = end1YMonthIdx - 11;
    const minAllYear = 2024;

    function rebuildRuntimeIndex(hideBuiltIn = false) {
      ITEMS.length = 0;
      ITEM_MAP.clear();
      MEMBERS.clear();
      LANDMARK_IDS.clear();

      const sbNotes = loadSandboxList('kb-sandbox-notes-v1');
      const sbFlomo = loadSandboxList('kb-sandbox-flomo-v1');

      OV.notes = [...sbNotes, ...(hideBuiltIn ? [] : BASE_NOTES)];
      OV.flomoNotes = hideBuiltIn ? [] : [...BASE_FLOMO_NOTES];
      OV.flomo = [...sbFlomo, ...(hideBuiltIn ? [] : BASE_FLOMO)];
      OV.signals = hideBuiltIn ? [] : [...BASE_SIGNALS];

      OV.notes.forEach(n => {
        n._dt = toDateObj(n.date);
        n.kind = 'personal';
        const it = { ...n, kind: 'personal' };
        ITEMS.push(it);
        ITEM_MAP.set(it.id, it);
        const allT = new Set([n.rootTid]);
        (n.tag_ids || []).forEach(tid => {
          allT.add(tid);
          const p = TAG_BY_ID.get(tid)?.parent_id;
          if (p) allT.add(p);
        });
        it._tags = allT;
        allT.forEach(tid => addMember(tid, it.id));
      });

      (OV.flomoNotes || []).forEach(fn => {
        fn._dt = toDateObj(fn.date);
        fn.kind = 'personal';
        if (!ITEM_MAP.has(fn.id)) {
          ITEM_MAP.set(fn.id, { ...fn, kind: 'personal', domain: 'Flomo 随手记', folder: 'flomo' });
        }
      });
      OV.flomo.forEach(f => { f._dt = toDateObj(f.date); });

      OV.signals.forEach(s => {
        s._dt = toDateObj(s.date);
        s.kind = 'signal';
        const it = { ...s, kind: 'signal', depth: 'S0' };
        ITEMS.push(it);
        ITEM_MAP.set(it.id, it);
        const allT = new Set([s.rootTid]);
        (s.tag_ids || []).forEach(tid => {
          allT.add(tid);
          const p = TAG_BY_ID.get(tid)?.parent_id;
          if (p) allT.add(p);
        });
        it._tags = allT;
        allT.forEach(tid => addMember(tid, it.id));
      });

      [...OV.notes]
        .sort((a, b) => {
          const pa = (a.type === 'practice' ? 100 : 0) + (a.depth === 'L3' ? 40 : 0) + (a.activity || 0);
          const pb = (b.type === 'practice' ? 100 : 0) + (b.depth === 'L3' ? 40 : 0) + (b.activity || 0);
          return pb - pa;
        })
        .slice(0, Math.max(2, Math.min(11, Math.ceil(OV.notes.length * 0.14))))
        .forEach(n => LANDMARK_IDS.add(n.id));

      const todayStr = new Date().toISOString().slice(0, 10);
      maxDateStr = todayStr > '2026-12-20' ? todayStr : '2026-12-28';
      ITEMS.forEach(it => { if (it.date && it.date > maxDateStr) maxDateStr = it.date; });
      OV.flomo.forEach(f => { if (f.date && f.date > maxDateStr) maxDateStr = f.date; });
      maxY = parseInt(maxDateStr.slice(0, 4), 10) || 2026;
      maxM = parseInt(maxDateStr.slice(5, 7), 10) || 12;
      end1YMonthIdx = maxY * 12 + (maxM - 1);
      start1YMonthIdx = end1YMonthIdx - 11;

      if (window.ATLAS_BODIES && window.ATLAS_BODIES.docs) {
        sbNotes.forEach(sn => {
          if (sn._bodyHtml) {
            window.ATLAS_BODIES.docs[sn.id] = {
              title: sn.title,
              crumb: `${sn.domain} / 浏览器沙盒试写`,
            crumb_en: `${TAG_BY_ID.get(sn.rootTid)?.name_en || sn.domain} / Browser Sandbox`,
              github_url: '',
              chars: sn.chars || 0,
              toc: [],
              html: sn._bodyHtml,
            };
          }
        });
      }
    }

    rebuildRuntimeIndex(localStorage.getItem('kb-hide-demo-v1') === '1');

    function getBaseTimeDomain() {
      if (state.timeRange === '1y') {
        const sy = Math.floor(start1YMonthIdx / 12), sm = start1YMonthIdx % 12;
        const ey = Math.floor(end1YMonthIdx / 12), em = end1YMonthIdx % 12;
        return [new Date(sy, sm, 1, 0, 0, 0), new Date(ey, em + 1, 0, 23, 59, 59)];
      }
      return [new Date(minAllYear, 0, 1, 0, 0, 0), new Date(maxY, 11, 31, 23, 59, 59)];
    }

    const urlLangParam = new URLSearchParams(location.search).get('lang');
    const defaultCfgLang = (OV.config && OV.config.defaultLocale === 'zh') ? 'zh' : 'en';
    const initialLang = (urlLangParam === 'en' || urlLangParam === 'zh')
      ? urlLangParam
      : (localStorage.getItem('kb-lang') || defaultCfgLang);

    const state = {
      lang: initialLang,
      view: 'timeline',
      timeRange: '1y',
      depthFilter: 'all',
      drillRoot: null,
      drillTag: null,
      drillScope: 'all',
      drillZoomDomain: null,
      homeZoomTransform: d3.zoomIdentity,
      drillZoomTransform: d3.zoomIdentity,
      sortBy: 'time',
      libNode: 'all',
      libSrc: 'all',
      libLvl: 'all',
      libQ: '',
      libLimit: 48,
      navIds: [],
      curDocId: null,
      full: false,
      desktopApi: false,
      hideBuiltInDemo: localStorage.getItem('kb-hide-demo-v1') === '1',
      archTab: localStorage.getItem('werden-arch-tab') || 'compose',
      archDest: 'auto',
      flomoTag: 'auto',
      archTags: new Set(),
      droppedFiles: null
    };

    function isEn() { return state.lang === 'en'; }
    function tTag(tOrId) {
      if (!tOrId) return '';
      const t = typeof tOrId === 'string' ? TAG_BY_ID.get(tOrId) : tOrId;
      if (!t) return String(tOrId);
      return (isEn() && t.name_en) ? t.name_en : t.name;
    }
    function tRootShort(r, idx) {
      const code = r.code || String(idx + 1).padStart(2, '0');
      if (isEn()) return r.short_en || `${code} ${(r.name_en || r.name).split(/\s+/)[0]}`;
      return `${code} ${r.name.slice(0, 2)}`;
    }
    function tTitle(it) {
      if (!it) return '';
      return (isEn() && it.title_en) ? it.title_en : it.title;
    }
    function tExcerpt(it) {
      if (!it) return '';
      return (isEn() && it.excerpt_en) ? it.excerpt_en : (it.excerpt || '');
    }
    function tChannel(it) {
      if (!it) return '';
      return (isEn() && it.channel_en) ? it.channel_en : (it.channel || (isEn() ? 'Signal' : '采集'));
    }
    function tDomain(it) {
      if (!it) return '';
      if (it.rootTid) return tTag(it.rootTid);
      if (isEn() && (it.domain === 'Flomo 随手记' || it.folder === 'flomo')) return 'Quick Memos';
      return it.domain || '';
    }
    function tMemoTag(f) {
      return (isEn() && f.tag_en) ? f.tag_en : f.tag;
    }
    function tMemoExcerpt(f) {
      return (isEn() && f.excerpt_en) ? f.excerpt_en : f.excerpt;
    }
    function tMemoFull(f) {
      return (isEn() && f.fullText_en) ? f.fullText_en : f.fullText;
    }
    function tDocTitle(doc, it) {
      if (isEn() && doc.title_en) return doc.title_en;
      if (it) return tTitle(it);
      return doc.title || '';
    }
    function tDocCrumb(doc) {
      return (isEn() && doc.crumb_en) ? doc.crumb_en : (doc.crumb || '');
    }
    function tDocHtml(doc) {
      return (isEn() && doc.html_en) ? doc.html_en : (doc.html || '');
    }
    function tDocToc(doc) {
      return (isEn() && doc.toc_en) ? doc.toc_en : (doc.toc || []);
    }

    function applyStaticLang() {
      const en = isEn();
      document.documentElement.lang = en ? 'en' : 'zh-CN';
      const langBtn = document.getElementById('btn-lang-toggle');
      if (langBtn) langBtn.textContent = en ? '中文' : 'EN';

      const brandBtn = document.getElementById('brand-btn');
      if (brandBtn) brandBtn.title = en
        ? 'Back to Timeline (double-click or click ✎ to set your personal signature)'
        : '返回时间总览（双击或点右侧图标自定义个人署名）';
      const editOwnerBtn = document.getElementById('owner-edit-btn');
      if (editOwnerBtn) editOwnerBtn.title = en ? 'Customize personal signature' : '自定义个人署名';

      const navBtns = document.querySelectorAll('#hdr-nav-seg button');
      if (navBtns[0]) navBtns[0].textContent = en ? 'Timeline' : '时间总览';
      if (navBtns[1]) navBtns[1].textContent = en ? 'Library' : '全知识库';

      const focusBtn = document.getElementById('hdr-focus-btn');
      if (focusBtn) focusBtn.textContent = en ? 'Focus →' : '当前关注 →';
      const mFocusBtn = document.getElementById('m-focus-btn');
      if (mFocusBtn) mFocusBtn.title = en ? 'Current Focus' : '当前关注';
      const archBtn = document.getElementById('btn-open-archive');
      if (archBtn) archBtn.textContent = en ? '+ Archive' : '+ 归档文档';

      const legN = document.getElementById('leg-notes');
      const legT = document.getElementById('leg-top');
      const legS = document.getElementById('leg-sig');
      if (legN) legN.textContent = en ? '■ Notes L0–L3 (height = depth)' : '■ 个人 L0–L3（柱高=层级）';
      if (legT) legT.textContent = en ? '● Landmarks (Top 5%)' : '● 核心作品（Top 5%）';
      if (legS) legS.textContent = en ? '| Signals' : '| 采集';

      document.querySelectorAll('[data-range="1y"]').forEach(b => { b.textContent = en ? 'Last 1Y' : '近 1 年'; });
      document.querySelectorAll('[data-range="all"]').forEach(b => { b.textContent = en ? 'All' : '全部'; });
      document.querySelectorAll('[data-depth="all"]').forEach(b => { b.textContent = en ? 'All' : '全部'; });
      document.querySelectorAll('[data-sort="time"]').forEach(b => { b.textContent = en ? 'Time ↓' : '时间 ↓'; });
      document.querySelectorAll('[data-sort="depth"]').forEach(b => { b.textContent = en ? 'Depth' : '内化度'; });
      document.querySelectorAll('[data-sort="activity"]').forEach(b => { b.textContent = en ? 'Activity' : '活跃度'; });
      document.querySelectorAll('[data-scope="all"], [data-src="all"]').forEach(b => { b.textContent = en ? 'All' : '全部'; });
      document.querySelectorAll('[data-scope="personal"], [data-src="personal"]').forEach(b => { b.textContent = en ? 'Personal' : '个人'; });
      document.querySelectorAll('[data-src="signal"]').forEach(b => { b.textContent = en ? 'Signals' : '采集'; });
      document.querySelectorAll('[data-lvl="all"]').forEach(b => { b.textContent = en ? 'All Depths' : '全层级'; });

      const backSpan = document.querySelector('#tl-drill-wrap .back-btn span');
      if (backSpan) backSpan.textContent = en ? 'Timeline' : '时间总览';

      const qDesktop = document.getElementById('lib-q');
      const qMobile = document.getElementById('lib-q-m');
      if (qDesktop) qDesktop.placeholder = en ? 'Search…' : '搜索…';
      if (qMobile) qMobile.placeholder = en ? 'Search titles, tags, prose…' : '搜索标题、标签、正文…';

      const closeRd = document.querySelector('#drawer .drawer-bar .btn-quiet');
      if (closeRd) closeRd.textContent = en ? '✕ Close' : '✕ 关闭';
      const fullRd = document.getElementById('rd-full');
      if (fullRd) fullRd.textContent = en ? '⤢ Wide' : '⤢ 宽屏';
      const editRd = document.getElementById('rd-edit');
      if (editRd) editRd.textContent = en ? 'Edit ↗' : '编辑 ↗';

      // Archive & Guided Sandbox Modal
      const mh = document.getElementById('arch-modal-heading');
      if (mh) mh.textContent = en ? 'Archive Note' : '归档文档入库';
      const sbB = document.getElementById('arch-sandbox-badge');
      if (sbB) sbB.textContent = en ? 'Interactive Browser Sandbox' : '浏览器体验沙盒';
      const tc = document.getElementById('arch-tab-btn-compose');
      const tp = document.getElementById('arch-tab-btn-path');
      const tu = document.querySelector('#arch-tab-seg [data-atab="upload"]');
      const tf = document.querySelector('#arch-tab-seg [data-atab="flomo"]');
      if (tc) tc.textContent = en ? 'Guided Draft' : '引导试写';
      if (tp) tp.textContent = en ? 'Local Path' : '本地路径';
      if (tu) tu.textContent = en ? 'Drop .md' : '拖入 .md';
      if (tf) tf.textContent = en ? 'Quick Memo' : '写闪念';

      const cLbl = document.getElementById('arch-compose-lbl');
      if (cLbl) cLbl.textContent = en
        ? 'Write or load a sample Markdown note (live auto-tagging & L0–L3 depth inference)'
        : '输入或一键填入模拟笔记（实时体验自动分类与 L0–L3 判定）';
      const pp = document.getElementById('btn-preset-practice');
      const pt = document.getElementById('btn-preset-thought');
      const pr = document.getElementById('btn-preset-reading');
      const pf = document.getElementById('btn-preset-flomo');
      if (pp) pp.textContent = en ? 'Sample: Project Postmortem (L3)' : '填入示例：项目复盘 (L3)';
      if (pt) pt.textContent = en ? 'Sample: Mental Model (L2)' : '填入示例：个人洞察 (L2)';
      if (pr) pr.textContent = en ? 'Sample: Book Synthesis (L1)' : '填入示例：读书拆解 (L1)';
      if (pf) pf.textContent = en ? 'Load sample memo' : '填入示例闪念';

      const cTa = document.getElementById('arch-compose-text');
      if (cTa) cTa.placeholder = en
        ? '# Note Title\n\nPaste or draft a few paragraphs — domain, tags, and L0–L3 synthesis depth are inferred automatically and plotted onto the timeline…'
        : '# 输入笔记标题\n\n直接粘贴或写下几段思考，系统会自动识别归属主域、二级标签与内化层级并插入时间轴…';
      const fLbl = document.getElementById('arch-flomo-lbl');
      if (fLbl) fLbl.textContent = en
        ? 'Append to bottom Quick Memos stream (⌘+Enter to submit)'
        : '写进底部 Flomo 随手记轨（按 ⌘+Enter 提交）';
      const fTa = document.getElementById('arch-flomo-text');
      if (fTa) fTa.placeholder = en
        ? 'Jot a fleeting observation, design insight, or quick reflection…'
        : '写几句随想、日常观察或短复盘…';
      const ftCap = document.getElementById('arch-ftag-caption');
      if (ftCap) ftCap.textContent = en ? 'Tag:' : '标签：';
      const fBtns = document.querySelectorAll('#arch-flomo-tag-seg button');
      if (fBtns.length >= 4) {
        fBtns[0].textContent = en ? 'Auto' : '机器自动';
        fBtns[1].dataset.ftag = en ? 'Reflection' : '思考复盘';
        fBtns[1].textContent = en ? '#Reflection' : '#思考复盘';
        fBtns[2].dataset.ftag = en ? 'Reading' : '阅读摘录';
        fBtns[2].textContent = en ? '#Reading' : '#阅读摘录';
        fBtns[3].dataset.ftag = en ? 'Daily' : '日常记录';
        fBtns[3].textContent = en ? '#Daily' : '#日常记录';
      }

      const dLbl = document.getElementById('arch-dest-lbl');
      if (dLbl) dLbl.textContent = en ? 'Destination' : '归档去向';
      const dAuto = document.querySelector('#arch-dest-seg [data-adest="auto"]');
      const dFl = document.querySelector('#arch-dest-seg [data-adest="flomo"]');
      if (dAuto) dAuto.textContent = en ? 'Auto-Route to Domain' : '自动归入主域';
      if (dFl) dFl.textContent = en ? 'Quick Memos' : '存入随手记';

      const sbHint = document.getElementById('arch-sandbox-hint');
      if (sbHint) sbHint.textContent = en
        ? 'Stored locally in your browser only — zero server upload'
        : '仅保存在当前浏览器本地，不会上传服务器';
      const clrBtn = document.getElementById('btn-clear-sandbox');
      if (clrBtn) clrBtn.textContent = en ? 'Reset Sandbox Entries' : '重置试写记录';
      const upTop = document.getElementById('arch-up-top-lbl');
      if (upTop) upTop.textContent = en
        ? 'Select or drag-and-drop .md files from your computer (batch supported)'
        : '选择或拖入你电脑上的 .md 文件（支持多选批量试导）';
      const upLbl = document.getElementById('arch-upload-lbl');
      if (upLbl && (!state.droppedFiles || !state.droppedFiles.length)) {
        upLbl.textContent = en ? 'Click to choose or drop .md files here' : '点击选择或将 .md 文件拖拽到此处';
      }
      const closeModalBtns = document.querySelectorAll('#archive-modal .btn-quiet');
      const bottomClose = closeModalBtns[closeModalBtns.length - 1];
      if (bottomClose && bottomClose.textContent !== '✕') {
        bottomClose.textContent = en ? 'Close' : '关闭';
      }
      updateArchRuleCopy();
    }

    function toggleLang() {
      state.lang = isEn() ? 'zh' : 'en';
      localStorage.setItem('kb-lang', state.lang);
      // If compose textarea currently holds one of the unmodified demo presets, flip it to the new language too
      const cTa = document.getElementById('arch-compose-text');
      if (cTa) {
        const cur = cTa.value.trim();
        for (const k of ['practice', 'thought', 'reading']) {
          if (cur === DEMO_PRESETS_EN[k] || cur === DEMO_PRESETS_ZH[k]) {
            cTa.value = (isEn() ? DEMO_PRESETS_EN : DEMO_PRESETS_ZH)[k];
            break;
          }
        }
      }
      applyStaticLang();
      updateBrowserTabTitle();
      renderHeaderMeta();
      if (!document.getElementById('drawer').classList.contains('hidden') && document.getElementById('drawer').classList.contains('open') && state.curDocId) {
        openItem(state.curDocId, state.navIds);
      }
      if (state.view === 'library') renderLibrary();
      else renderTimelineView();
    }

    function esc(s) {
      return String(s || '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    }

    function fmtYM(d) {
      return `${d.getFullYear()}.${String(d.getMonth() + 1).padStart(2, '0')}`;
    }

    function passDepth(it, mode) {
      if (it.kind && it.kind !== 'personal') return mode === 'all';
      if (mode === 'L3') return it.depth === 'L3';
      if (mode === 'L23') return it.depth === 'L2' || it.depth === 'L3';
      return true;
    }

    function inTimeRange(dt, customDom) {
      const [d0, d1] = customDom || getBaseTimeDomain();
      const t = (dt instanceof Date) ? dt : toDateObj(dt);
      return t >= d0 && t <= d1;
    }

    function spreadD3Positions(notes, xScale, minGap, leftBound, rightBound) {
      const pts = notes.map(n => ({ n, x: xScale(n._dt || toDateObj(n.date)) })).sort((a, b) => a.x - b.x);
      for (let i = 1; i < pts.length; i++) {
        if (pts[i].x - pts[i - 1].x < minGap) pts[i].x = Math.min(rightBound, pts[i - 1].x + minGap);
      }
      for (let i = pts.length - 2; i >= 0; i--) {
        if (pts[i + 1].x - pts[i].x < minGap) pts[i].x = Math.max(leftBound, pts[i + 1].x - minGap);
      }
      return pts;
    }

    function depthWeight(it) {
      if (it.kind !== 'personal') return 0;
      return it.depth === 'L3' ? 4 : (it.depth === 'L2' ? 3 : (it.depth === 'L1' ? 2 : 1));
    }

    function sortItems(arr) {
      return [...arr].sort((a, b) => {
        if (state.sortBy === 'depth') {
          const dw = depthWeight(b) - depthWeight(a);
          if (dw !== 0) return dw;
          const aw = (b.activity || 0) - (a.activity || 0);
          if (aw !== 0) return aw;
        } else if (state.sortBy === 'activity') {
          if (a.kind !== b.kind) return a.kind === 'personal' ? -1 : 1;
          const aw = (b.activity || 0) - (a.activity || 0);
          if (aw !== 0) return aw;
        }
        return String(b.date || '').localeCompare(String(a.date || ''));
      });
    }

    function syncControlPills() {
      document.querySelectorAll('#tl-range-seg button, #drill-range-seg button').forEach(b => b.classList.toggle('active', b.dataset.range === state.timeRange));
      document.querySelectorAll('#tl-depth-seg button, #drill-depth-seg button').forEach(b => b.classList.toggle('active', b.dataset.depth === state.depthFilter));
      document.querySelectorAll('#drill-scope-seg button').forEach(b => b.classList.toggle('active', b.dataset.scope === state.drillScope));
      document.querySelectorAll('#drill-sort-seg button, #lib-sort-seg button').forEach(b => b.classList.toggle('active', b.dataset.sort === state.sortBy));
      document.querySelectorAll('#lib-src-seg button').forEach(b => b.classList.toggle('active', b.dataset.src === state.libSrc));
      document.querySelectorAll('#lib-lvl-seg button').forEach(b => b.classList.toggle('active', b.dataset.lvl === state.libLvl));
    }

    function resetHome() {
      hideHoverPop();
      state.drillRoot = null;
      state.drillTag = null;
      state.drillZoomDomain = null;
      state.homeZoomTransform = d3.zoomIdentity;
      state.drillZoomTransform = d3.zoomIdentity;
      switchView('timeline');
    }

    function updateBrowserTabTitle() {
      const bEl = document.getElementById('brand-label');
      if (bEl) bEl.textContent = personalName;
      const en = isEn();
      if (state.view === 'library') {
        document.title = `${personalName} · ${en ? 'Library' : '全知识库'}`;
      } else if (state.drillRoot) {
        const rIdx = ROOTS.findIndex(r => r.id === state.drillRoot);
        const root = ROOTS[rIdx];
        document.title = root ? `${personalName} · 0${rIdx + 1} ${tTag(root)}` : personalName;
      } else {
        document.title = `${personalName} · ${en ? 'Timeline' : '时间总览'}`;
      }
    }

    function startEditPersonalName() {
      const lbl = document.getElementById('brand-label');
      const editBtn = document.getElementById('owner-edit-btn');
      const inp = document.getElementById('owner-name-input');
      if (!inp || !lbl) return;
      lbl.classList.add('hidden');
      if (editBtn) editBtn.classList.add('hidden');
      inp.value = personalName;
      inp.classList.remove('hidden');
      inp.focus();
      inp.select();
    }

    async function commitPersonalName(cancel = false) {
      const lbl = document.getElementById('brand-label');
      const editBtn = document.getElementById('owner-edit-btn');
      const inp = document.getElementById('owner-name-input');
      if (!inp || inp.classList.contains('hidden')) return;
      const next = (inp.value || '').trim();
      inp.classList.add('hidden');
      lbl.classList.remove('hidden');
      if (editBtn) editBtn.classList.remove('hidden');
      if (cancel || !next || next === personalName) return;

      personalName = next;
      localStorage.setItem('kb-personal-name', personalName);
      updateBrowserTabTitle();
      if (state.desktopApi) {
        try {
          await fetch(`${API_BASE}/api/update-owner`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ ownerName: personalName })
          });
        } catch (_) {}
      }
    }

    function switchView(v) {
      hideHoverPop();
      state.view = v;
      document.getElementById('view-timeline').classList.toggle('hidden', v !== 'timeline');
      document.getElementById('view-library').classList.toggle('hidden', v !== 'library');
      document.querySelectorAll('.top-nav').forEach(b => b.classList.toggle('active', b.dataset.view === v));
      updateBrowserTabTitle();
      if (v === 'timeline') renderTimelineView();
      if (v === 'library') renderLibrary();
    }

    function setTimeRange(r) {
      hideHoverPop();
      state.timeRange = r;
      state.homeZoomTransform = d3.zoomIdentity;
      state.drillZoomTransform = d3.zoomIdentity;
      state.drillZoomDomain = null;
      syncControlPills();
      renderTimelineView();
    }

    function setDepthFilter(d) {
      hideHoverPop();
      state.depthFilter = d;
      syncControlPills();
      renderTimelineView();
    }

    function setDrillScope(sc) {
      hideHoverPop();
      state.drillScope = sc;
      syncControlPills();
      if (state.drillRoot) renderDrillList();
    }

    function setSortBy(s) {
      hideHoverPop();
      state.sortBy = s;
      syncControlPills();
      if (state.view === 'timeline' && state.drillRoot) renderDrillList();
      if (state.view === 'library') renderLibrary();
    }

    function openDrill(rootId, tagId) {
      hideHoverPop();
      state.view = 'timeline';
      state.drillRoot = rootId;
      state.drillZoomTransform = d3.zoomIdentity;
      state.drillZoomDomain = null;
      const children = TAGS.filter(t => t.depth === 2 && t.parent_id === rootId);
      state.drillTag = tagId || (children[0] ? children[0].id : null);
      document.getElementById('view-timeline').classList.remove('hidden');
      document.getElementById('view-library').classList.add('hidden');
      document.querySelectorAll('.top-nav').forEach(b => b.classList.toggle('active', b.dataset.view === 'timeline'));
      updateBrowserTabTitle();
      renderTimelineView();
    }

    function closeDrill() {
      hideHoverPop();
      state.drillRoot = null;
      state.drillTag = null;
      state.drillZoomTransform = d3.zoomIdentity;
      state.drillZoomDomain = null;
      updateBrowserTabTitle();
      renderTimelineView();
    }

    function renderHeaderMeta() {
      const en = isEn();
      const parts = [en ? `${OV.notes.length} notes` : `${OV.notes.length} 篇`];
      if (OV.signals.length > 0) parts.push(en ? `${OV.signals.length.toLocaleString()} signals` : `${OV.signals.length.toLocaleString()} 采集`);
      if (OV.flomo.length > 0) parts.push(en ? `${OV.flomo.length} memos` : `${OV.flomo.length} 挂历`);
      document.getElementById('hdr-counts').textContent = parts.join(' · ');
      if (!OV.hasUserQuestions) {
        document.getElementById('hdr-focus-btn').classList.add('hidden');
        document.getElementById('m-focus-btn').classList.add('hidden');
      }
      const toggleDemoBtn = document.getElementById('btn-toggle-demo-data');
      if (toggleDemoBtn) {
        toggleDemoBtn.textContent = state.hideBuiltInDemo
          ? (en ? 'Restore Demo Data' : '恢复内置模拟数据')
          : (en ? 'Hide Built-in Demo Data' : '隐藏内置模拟数据');
      }
    }

    /* ================= Adaptive D3 Calendar Gridlines & Density Bins ================= */
    function computeAdaptiveCalendar(xScale) {
      const [d0, d1] = xScale.domain();
      const spanDays = Math.max(1, (d1 - d0) / 86400000);
      const en = isEn();
      const MO_EN = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
      let unitLabel = en ? 'Volume / mo' : '按月字数';
      const bins = [];
      const gridCols = [];

      if (spanDays > 620) {
        unitLabel = en ? 'Volume / qtr' : '按季字数';
        const yStart = d0.getFullYear(), yEnd = d1.getFullYear();
        for (let y = yStart; y <= yEnd; y++) {
          const ys = new Date(y, 0, 1), ye = new Date(y + 1, 0, 1);
          const cs = ys < d0 ? d0 : ys, ce = ye > d1 ? d1 : ye;
          if (ce > cs && (xScale(ce) - xScale(cs)) >= 28) {
            gridCols.push({ xLine: xScale(ys), showLine: ys > d0, xMid: (xScale(cs) + xScale(ce)) / 2, lbl: String(y) });
          }
          for (let q = 0; q < 4; q++) {
            const qs = new Date(y, q * 3, 1), qe = new Date(y, q * 3 + 3, 1);
            if (qe <= d0 || qs >= d1) continue;
            bins.push({
              t0: qs, t1: qe, key: `${y} Q${q + 1}`,
              xMid: xScale(new Date((qs.getTime() + qe.getTime()) / 2)),
              w: Math.max(4, Math.min(14, (xScale(qe) - xScale(qs)) * 0.42)),
              chars: 0, count: 0
            });
          }
        }
      } else if (spanDays > 95) {
        unitLabel = en ? 'Volume / mo' : '按月字数';
        let cur = new Date(d0.getFullYear(), d0.getMonth(), 1);
        let idx = 0;
        while (cur < d1) {
          const nxt = new Date(cur.getFullYear(), cur.getMonth() + 1, 1);
          const m = cur.getMonth() + 1;
          const mm = String(m).padStart(2, '0');
          const lbl = (idx === 0 || m === 1) ? `${String(cur.getFullYear()).slice(2)}.${mm}` : (en ? MO_EN[m - 1] : `${m}月`);
          const cs = cur < d0 ? d0 : cur, ce = nxt > d1 ? d1 : nxt;
          const colW = xScale(ce) - xScale(cs);
          if (colW >= 26) {
            gridCols.push({ xLine: xScale(cur), showLine: cur > d0, xMid: (xScale(cs) + xScale(ce)) / 2, lbl });
          }
          bins.push({
            t0: cur, t1: nxt, key: `${cur.getFullYear()}-${mm}`,
            xMid: xScale(new Date((cs.getTime() + ce.getTime()) / 2)),
            w: Math.max(5, Math.min(16, colW * 0.24)),
            chars: 0, count: 0
          });
          cur = nxt;
          idx++;
        }
      } else {
        unitLabel = en ? 'Volume / wk' : '按周字数';
        const ticks = d3.timeMonday.range(d3.timeMonday.floor(d0), d3.timeDay.offset(d1, 7));
        for (let i = 0; i < ticks.length - 1; i++) {
          const ws = ticks[i], we = ticks[i + 1];
          if (we <= d0 || ws >= d1) continue;
          const cs = ws < d0 ? d0 : ws, ce = we > d1 ? d1 : we;
          const colW = xScale(ce) - xScale(cs);
          const lbl = `${ws.getMonth() + 1}.${String(ws.getDate()).padStart(2, '0')}`;
          if (colW >= 32) {
            gridCols.push({ xLine: xScale(ws), showLine: ws > d0, xMid: (xScale(cs) + xScale(ce)) / 2, lbl });
          }
          bins.push({
            t0: ws, t1: we, key: en ? `Wk of ${ws.getFullYear()}-${ws.getMonth() + 1}.${ws.getDate()}` : `${ws.getFullYear()}-${ws.getMonth() + 1}.${ws.getDate()}周`,
            xMid: xScale(new Date((cs.getTime() + ce.getTime()) / 2)),
            w: Math.max(5, Math.min(18, colW * 0.32)),
            chars: 0, count: 0
          });
        }
      }

      OV.notes.forEach(n => {
        if (!passDepth(n, state.depthFilter)) return;
        const t = n._dt;
        if (t < d0 || t > d1) return;
        for (let i = 0; i < bins.length; i++) {
          if (t >= bins[i].t0 && t < bins[i].t1) {
            bins[i].chars += Math.max(400, n.chars || 600);
            bins[i].count += 1;
            break;
          }
        }
      });
      if (state.depthFilter === 'all') {
        OV.flomo.forEach(f => {
          const t = f._dt;
          if (t < d0 || t > d1) return;
          for (let i = 0; i < bins.length; i++) {
            if (t >= bins[i].t0 && t < bins[i].t1) {
              bins[i].chars += Math.max(120, f.chars || 120);
              bins[i].count += 1;
              break;
            }
          }
        });
      }
      const maxChars = Math.max(1, d3.max(bins, b => b.chars) || 1);
      return { unitLabel, bins, gridCols, maxChars };
    }

    function renderTimelineView() {
      syncControlPills();
      const ovWrap = document.getElementById('tl-overview-wrap');
      const drWrap = document.getElementById('tl-drill-wrap');
      if (state.drillRoot) {
        ovWrap.classList.add('hidden');
        drWrap.classList.remove('hidden');
        renderDrillView();
        return;
      }
      drWrap.classList.add('hidden');
      ovWrap.classList.remove('hidden');
      if (window.innerWidth > 768) renderDesktopC01();
      else renderMobileM01();
    }

    /* ================= VIEW 1A: 1:1 True-Pixel D3 Interactive 7-Track Home Timeline ================= */
    let homeZoomBehavior = null;
    let homeSvgSel = null;

    function resetHomeZoom() {
      if (homeSvgSel && homeZoomBehavior) {
        homeSvgSel.transition().duration(340).ease(d3.easeCubicOut).call(homeZoomBehavior.transform, d3.zoomIdentity);
      } else {
        state.homeZoomTransform = d3.zoomIdentity;
        renderDesktopC01();
      }
    }

    function renderDesktopC01() {
      const mountNode = document.getElementById('tl-desktop-svg');
      if (!mountNode) return;
      const cardNode = document.getElementById('tl-tracks-card');
      const W = Math.max(520, mountNode.clientWidth || 960);
      const availH = cardNode ? (cardNode.clientHeight - 68) : 640;
      const H = Math.max(560, Math.min(760, availH));
      const L = isEn() ? 186 : 160, R = 14;

      const mount = d3.select(mountNode);
      mount.selectAll('*').remove();

      const baseDom = getBaseTimeDomain();
      const xBase = d3.scaleTime().domain(baseDom).range([L, W - R]);

      // 1:1 CSS Pixel SVG (NO stretching viewBox -> 14px & 12px text is exact 14.0px & 12.0px!)
      const svg = mount.append('svg')
        .attr('width', W)
        .attr('height', H)
        .style('display', 'block')
        .style('user-select', 'none');
      homeSvgSel = svg;

      svg.append('defs').append('clipPath').attr('id', 'tl-plot-clip')
        .append('rect').attr('x', L).attr('y', 6).attr('width', W - L - R).attr('height', H - 12);

      const gGrid = svg.append('g');
      const gStaticLabels = svg.append('g');
      const gPlot = svg.append('g').attr('clip-path', 'url(#tl-plot-clip)');
      const gCross = svg.append('g').style('display', 'none').style('pointer-events', 'none');

      // Evenly distribute the 6 main tracks between y=132 and H-54
      const yDenBase = 52;
      const trackStart = 136;
      const trackStep = Math.round((H - 56 - trackStart) / 5);

      const crossLine = gCross.append('line')
        .attr('y1', 14).attr('y2', H - 30)
        .attr('stroke', 'var(--blue-mid)').attr('stroke-width', 1).attr('stroke-dasharray', '3 3').attr('stroke-opacity', 0.65);
      const crossBadge = gCross.append('g');
      crossBadge.append('rect')
        .attr('y', H - 25).attr('width', 76).attr('height', 18).attr('rx', 4)
        .attr('fill', 'var(--blue)').attr('x', -38);
      const crossText = crossBadge.append('text')
        .attr('y', H - 12).attr('text-anchor', 'middle').attr('font-size', 12).attr('font-weight', 500).attr('fill', '#ffffff');

      // Track 0: Output Density (14px title, 12px unit)
      gStaticLabels.append('text').attr('x', 2).attr('y', yDenBase - 18).attr('font-size', 14).attr('font-weight', 500).attr('fill', 'var(--ink)').text(isEn() ? 'Output Density' : '沉淀密度');
      const denUnitTxt = gStaticLabels.append('text').attr('x', 2).attr('y', yDenBase + 1).attr('font-size', 12).attr('fill', 'var(--muted)');
      gStaticLabels.append('line').attr('x1', L).attr('y1', yDenBase).attr('x2', W - R).attr('y2', yDenBase).attr('stroke', 'var(--line)');

      const codes = ROOTS.map((r, i) => r.code || String(i + 1).padStart(2, '0'));
      const domCntTexts = [];
      ROOTS.forEach((r, idx) => {
        const yMid = trackStart + idx * trackStep;
        const hdrG = gStaticLabels.append('g').style('cursor', 'pointer').on('click', () => openDrill(r.id));
        hdrG.append('rect').attr('x', 0).attr('y', yMid - 30).attr('width', L - 6).attr('height', 60).attr('rx', 6).attr('fill', 'transparent');
        hdrG.append('text').attr('x', 2).attr('y', yMid - 7).attr('font-size', 14).attr('font-weight', 500).attr('fill', 'var(--ink)').text(`${codes[idx]} ${tTag(r)} ▸`);
        domCntTexts.push(hdrG.append('text').attr('x', 2).attr('y', yMid + 12).attr('font-size', 12).attr('fill', 'var(--muted)'));
        gStaticLabels.append('line').attr('x1', L).attr('y1', yMid).attr('x2', W - R).attr('y2', yMid).attr('stroke', 'var(--line)');
      });

      const yFl = trackStart + 5 * trackStep;
      const flHdr = gStaticLabels.append('g').style('cursor', 'pointer').on('click', () => { switchView('library'); selectLibNode('flomo'); });
      flHdr.append('text').attr('x', 2).attr('y', yFl - 7).attr('font-size', 14).attr('font-weight', 500).attr('fill', 'var(--ink)').text(isEn() ? 'Quick Memos ▸' : 'Flomo 随手记 ▸');
      const flCntTxt = flHdr.append('text').attr('x', 2).attr('y', yFl + 12).attr('font-size', 12).attr('fill', 'var(--muted)');
      gStaticLabels.append('line').attr('x1', L).attr('y1', yFl).attr('x2', W - R).attr('y2', yFl).attr('stroke', 'var(--line)');

      const gDenBars = gPlot.append('g');
      const gDomLayers = ROOTS.map(() => gPlot.append('g'));
      const gFlLayer = gPlot.append('g');

      function drawAtScale(xCur) {
        const [d0, d1] = xCur.domain();
        const { unitLabel, bins, gridCols, maxChars } = computeAdaptiveCalendar(xCur);
        denUnitTxt.text(unitLabel);

        const zBtn = document.getElementById('tl-zoom-reset');
        if (state.homeZoomTransform.k > 1.03) {
          zBtn.classList.remove('hidden');
          zBtn.textContent = isEn()
            ? `↺ Reset Zoom (${fmtYM(d0)}–${fmtYM(d1)})`
            : `↺ 重置缩放 (${fmtYM(d0)}–${fmtYM(d1)})`;
        } else {
          zBtn.classList.add('hidden');
        }

        gGrid.selectAll('*').remove();
        gridCols.forEach(gc => {
          if (gc.showLine && gc.xLine >= L && gc.xLine <= W - R) {
            gGrid.append('line')
              .attr('x1', gc.xLine).attr('y1', 14).attr('x2', gc.xLine).attr('y2', H - 32)
              .attr('stroke', 'var(--line)').attr('stroke-dasharray', '2 3').attr('stroke-opacity', 0.85);
          }
          if (gc.xMid >= L + 14 && gc.xMid <= W - R - 14) {
            gGrid.append('text').attr('x', gc.xMid).attr('y', yDenBase + 18).attr('text-anchor', 'middle').attr('font-size', 12).attr('fill', 'var(--muted)').text(gc.lbl);
            gGrid.append('text').attr('x', gc.xMid).attr('y', H - 10).attr('text-anchor', 'middle').attr('font-size', 12).attr('fill', 'var(--muted)').text(gc.lbl);
          }
        });

        gDenBars.selectAll('rect')
          .data(bins.filter(b => b.chars > 0), d => d.key)
          .join('rect')
          .attr('x', d => d.xMid - d.w / 2)
          .attr('width', d => d.w)
          .attr('y', d => yDenBase - Math.max(4, (d.chars / maxChars) * 32))
          .attr('height', d => Math.max(4, (d.chars / maxChars) * 32))
          .attr('rx', 2)
          .attr('fill', 'var(--emerald)')
          .attr('fill-opacity', 0.8)
          .style('cursor', 'zoom-in')
          .on('click', (ev, d) => {
            ev.stopPropagation();
            const padMs = (d.t1 - d.t0) * 0.15;
            const tStart = Math.max(baseDom[0].getTime(), d.t0.getTime() - padMs);
            const tEnd = Math.min(baseDom[1].getTime(), d.t1.getTime() + padMs);
            const k = Math.min(20, Math.max(1, (W - L - R) / Math.max(8, xBase(new Date(tEnd)) - xBase(new Date(tStart)))));
            const tx = L - k * xBase(new Date(tStart));
            svg.transition().duration(360).ease(d3.easeCubicOut)
              .call(homeZoomBehavior.transform, d3.zoomIdentity.translate(tx, 0).scale(k));
          })
          .selectAll('title').data(d => [d]).join('title')
          .text(d => isEn()
            ? `${d.key} · ${d.count} entries (click to zoom)`
            : `${d.key} · ${d.count} 条记录 · ${(d.chars / 1000).toFixed(1)}k 字（点击聚焦该时段）`);

        ROOTS.forEach((r, idx) => {
          const yMid = trackStart + idx * trackStep;
          const col = DOMAIN_COLORS[idx];
          const layer = gDomLayers[idx];
          layer.selectAll('*').remove();

          const visP = OV.notes.filter(n => n.rootTid === r.id && n._dt >= d0 && n._dt <= d1 && passDepth(n, state.depthFilter));
          const visS = OV.signals.filter(s => s.rootTid === r.id && s._dt >= d0 && s._dt <= d1);
          domCntTexts[idx].text(`${visP.length} / ${visS.length}`);

          layer.append('rect')
            .attr('x', L).attr('y', yMid - 30).attr('width', W - L - R).attr('height', 60)
            .attr('fill', 'transparent').style('cursor', 'pointer')
            .on('click', () => openDrill(r.id));

          const maxTicks = Math.max(60, Math.floor((W - L - R) / 4.5));
          const step = Math.max(1, Math.ceil(visS.length / maxTicks));
          const sampledS = [];
          for (let i = 0; i < visS.length; i += step) sampledS.push(visS[i]);

          layer.selectAll('rect.sig-tick')
            .data(sampledS, d => d.id)
            .join('rect')
            .attr('class', 'sig-tick')
            .attr('x', d => xCur(d._dt) - 0.6)
            .attr('y', yMid + 3)
            .attr('width', 1.2)
            .attr('height', 10)
            .attr('fill', 'var(--tick-sig)')
            .attr('fill-opacity', 0.76)
            .style('cursor', 'pointer')
            .on('click', (ev, d) => { ev.stopPropagation(); openItem(d.id, [d.id]); })
            .append('title').text(d => `${d.date} · ${tTitle(d)}`);

          const spread = spreadD3Positions(visP, xCur, 3.2, L + 2, W - R - 2);
          const pG = layer.selectAll('g.p-bar')
            .data(spread, d => d.n.id)
            .join('g')
            .attr('class', 'p-bar')
            .style('cursor', 'pointer')
            .on('click', (ev, d) => { ev.stopPropagation(); openItem(d.n.id, [d.n.id]); });

          const bhOf = n => n.depth === 'L3' ? 24 : (n.depth === 'L2' ? 17 : 10);
          pG.append('rect')
            .attr('x', d => d.x - 1.2)
            .attr('y', d => yMid - bhOf(d.n))
            .attr('width', 2.4)
            .attr('height', d => bhOf(d.n))
            .attr('rx', 1)
            .attr('fill', col)
            .attr('fill-opacity', d => (d.n.depth === 'L0' || d.n.depth === 'L1') ? 0.64 : 0.95)
            .append('title').text(d => `[${d.n.depth} · ${isEn() ? 'Act' : '活跃'} ${d.n.activity}] ${tTitle(d.n)} (${d.n.date})`);

          pG.filter(d => LANDMARK_IDS.has(d.n.id))
            .append('circle')
            .attr('cx', d => d.x)
            .attr('cy', d => yMid - bhOf(d.n) - 4)
            .attr('r', 1.8)
            .attr('fill', 'var(--ink)');
        });

        gFlLayer.selectAll('*').remove();
        const visFl = OV.flomo.filter(f => f._dt >= d0 && f._dt <= d1);
        const visFlNotes = (OV.flomoNotes || []).filter(fn => fn._dt >= d0 && fn._dt <= d1);
        flCntTxt.text(isEn()
          ? (visFlNotes.length ? `${visFlNotes.length} notes · ${visFl.length} memos` : `${visFl.length} memos`)
          : (visFlNotes.length ? `${visFlNotes.length} 篇 · ${visFl.length} 条` : `${visFl.length} 条`));

        gFlLayer.selectAll('rect.fl-tick')
          .data(visFl, d => d.id)
          .join('rect')
          .attr('class', 'fl-tick')
          .attr('x', d => xCur(d._dt) - 0.85)
          .attr('y', d => yFl - (d.tag.includes('曾国藩') ? 8 : 5))
          .attr('width', 1.7)
          .attr('height', d => d.tag.includes('曾国藩') ? 16 : 10)
          .attr('rx', 0.8)
          .attr('fill', d => d.tag.includes('曾国藩') ? 'var(--purple)' : 'var(--emerald)')
          .attr('fill-opacity', 0.82)
          .style('cursor', 'pointer')
          .on('click', () => openDoc('atlas-inbox-flomo'))
          .append('title').text(d => `${d.date} #${tMemoTag(d)} ${tMemoExcerpt(d)}`);

        gFlLayer.selectAll('rect.fl-note')
          .data(visFlNotes, d => d.id)
          .join('rect')
          .attr('class', 'fl-note')
          .attr('x', d => xCur(d._dt) - 1.2)
          .attr('y', yFl - 14)
          .attr('width', 2.4)
          .attr('height', 21)
          .attr('rx', 1)
          .attr('fill', 'var(--blue)')
          .style('cursor', 'pointer')
          .on('click', (ev, d) => { ev.stopPropagation(); openItem(d.id, [d.id]); })
          .append('title').text(d => `[${isEn() ? 'Memo' : '随手记'}] ${d.date} ${tTitle(d)}`);
      }

      homeZoomBehavior = d3.zoom()
        .scaleExtent([1, 24])
        .extent([[L, 0], [W - R, H]])
        .translateExtent([[L, 0], [W - R, H]])
        .on('zoom', ev => {
          state.homeZoomTransform = ev.transform;
          drawAtScale(ev.transform.rescaleX(xBase));
        });

      svg.call(homeZoomBehavior).on('dblclick.zoom', resetHomeZoom);

      svg.on('mousemove', ev => {
        const [mx] = d3.pointer(ev);
        if (mx < L || mx > W - R) {
          gCross.style('display', 'none');
          return;
        }
        const xCur = state.homeZoomTransform.rescaleX(xBase);
        const hoveredDate = xCur.invert(mx);
        const spanDays = (xCur.domain()[1] - xCur.domain()[0]) / 86400000;
        const lbl = spanDays > 500
          ? `${hoveredDate.getFullYear()}-${String(hoveredDate.getMonth() + 1).padStart(2, '0')}`
          : `${hoveredDate.getFullYear()}-${String(hoveredDate.getMonth() + 1).padStart(2, '0')}-${String(hoveredDate.getDate()).padStart(2, '0')}`;
        gCross.style('display', null);
        crossLine.attr('x1', mx).attr('x2', mx);
        const clampedBx = Math.max(L + 40, Math.min(W - R - 40, mx));
        crossBadge.attr('transform', `translate(${clampedBx},0)`);
        crossText.text(lbl);
      }).on('mouseleave', () => {
        gCross.style('display', 'none');
      });

      if (state.homeZoomTransform && state.homeZoomTransform.k > 1.01) {
        svg.call(homeZoomBehavior.transform, state.homeZoomTransform);
      } else {
        drawAtScale(xBase);
      }
    }

    function renderMobileM01() {
      const mountEl = document.getElementById('tl-mobile-tracks');
      const W = Math.max(280, (mountEl?.clientWidth || 330) - 12);
      const xScale = d3.scaleTime().domain(getBaseTimeDomain()).range([4, W - 4]);
      const { unitLabel, bins, gridCols, maxChars } = computeAdaptiveCalendar(xScale);
      let html = `<div class="m-tracks-wrap">`;

      let denSvg = `<svg width="${W}" height="42" style="display:block;">`;
      denSvg += `<line x1="2" y1="24" x2="${W - 2}" y2="24" stroke="var(--line)"/>`;
      bins.forEach(b => {
        const bh = b.chars > 0 ? Math.max(3, (b.chars / maxChars) * 20) : 0;
        if (bh > 0) {
          const bw = state.timeRange === '1y' ? 8 : 5;
          denSvg += `<rect x="${(b.xMid - bw / 2).toFixed(1)}" y="${(24 - bh).toFixed(1)}" width="${bw}" height="${bh.toFixed(1)}" rx="1.5" fill="var(--emerald)" fill-opacity="0.8"/>`;
        }
      });
      gridCols.forEach((g, gi) => {
        if (state.timeRange === '1y' && gi % 2 !== 0 && gi !== gridCols.length - 1) return;
        denSvg += `<text x="${g.xMid.toFixed(1)}" y="39" text-anchor="middle" font-size="12" fill="var(--muted)">${esc(g.lbl)}</text>`;
      });
      denSvg += `</svg>`;
      html += `<div class="m-track-box"><div class="m-track-hdr"><span class="m-track-name">${isEn() ? 'Output Density' : '沉淀密度'}</span><span class="m-track-cnt">${unitLabel}</span></div>${denSvg}</div>`;

      const codes = ROOTS.map((r, i) => r.code || String(i + 1).padStart(2, '0'));
      ROOTS.forEach((r, idx) => {
        const col = DOMAIN_COLORS[idx];
        const visP = OV.notes.filter(n => n.rootTid === r.id && inTimeRange(n._dt) && passDepth(n, state.depthFilter));
        const visS = OV.signals.filter(s => s.rootTid === r.id && inTimeRange(s._dt));
        let tSvg = `<svg width="${W}" height="36" style="display:block;">`;
        tSvg += `<line x1="2" y1="23" x2="${W - 2}" y2="23" stroke="var(--line)"/>`;
        const step = Math.max(1, Math.ceil(visS.length / 64));
        for (let i = 0; i < visS.length; i += step) {
          const x = xScale(visS[i]._dt);
          tSvg += `<rect x="${(x - 0.5).toFixed(1)}" y="25" width="1" height="8" fill="var(--tick-sig)" fill-opacity="0.72"/>`;
        }
        const spread = spreadD3Positions(visP, xScale, 2.5, 4, W - 4);
        spread.forEach(({ n, x }) => {
          const bh = n.depth === 'L3' ? 16 : (n.depth === 'L2' ? 11 : 7);
          const hot = LANDMARK_IDS.has(n.id);
          tSvg += `<rect x="${(x - 0.9).toFixed(1)}" y="${(23 - bh).toFixed(1)}" width="1.8" height="${bh}" rx="0.8" fill="${col}" fill-opacity="${n.depth === 'L0' || n.depth === 'L1' ? '0.6' : '0.94'}"/>`;
          if (hot) tSvg += `<circle cx="${x.toFixed(1)}" cy="${(23 - bh - 3).toFixed(1)}" r="1.5" fill="var(--ink)"/>`;
        });
        tSvg += `</svg>`;
        html += `<div class="m-track-box clickable" onclick="openDrill('${r.id}')">
          <div class="m-track-hdr"><span class="m-track-name">${codes[idx]} ${esc(tTag(r))} ▸</span><span class="m-track-cnt">${visP.length} / ${visS.length}</span></div>
          ${tSvg}
        </div>`;
      });

      const visFl = OV.flomo.filter(f => inTimeRange(f._dt));
      let flSvg = `<svg width="${W}" height="28" style="display:block;">`;
      flSvg += `<line x1="2" y1="14" x2="${W - 2}" y2="14" stroke="var(--line)"/>`;
      const fStep = Math.max(1, Math.ceil(visFl.length / 80));
      for (let i = 0; i < visFl.length; i += fStep) {
        const fm = visFl[i];
        const x = xScale(fm._dt);
        const isZ = fm.tag.includes('曾国藩');
        const fh = isZ ? 14 : 9;
        flSvg += `<rect x="${(x - 0.7).toFixed(1)}" y="${(14 - fh / 2).toFixed(1)}" width="1.4" height="${fh}" rx="0.7" fill="${isZ ? 'var(--purple)' : 'var(--emerald)'}" fill-opacity="0.84"/>`;
      }
      flSvg += `</svg>`;
      html += `<div class="m-track-box clickable" onclick="switchView('library');selectLibNode('flomo');">
        <div class="m-track-hdr"><span class="m-track-name">${isEn() ? 'Quick Memos' : 'Flomo 随手记'}</span><span class="m-track-cnt">${isEn() ? visFl.length + ' memos' : visFl.length + ' 条'}</span></div>
        ${flSvg}
      </div>`;

      const mLabels = gridCols.filter((_, gi) => state.timeRange !== '1y' || gi % 3 === 0 || gi === gridCols.length - 1);
      html += `<div class="m-xaxis">${mLabels.map(g => `<span>${esc(g.lbl)}</span>`).join('')}</div>`;
      html += `</div>`;
      mountEl.innerHTML = html;
    }

    /* ================= Smart Viewport-Clamped Hover Card + Two-Way Linked Highlighting ================= */
    const popEl = document.getElementById('hover-pop');

    function showHoverPop(id, clientX, clientY) {
      const it = ITEM_MAP.get(id);
      if (!it) return;
      const en = isEn();
      const tagNames = (it.tag_ids || []).map(tid => tTag(tid)).filter(Boolean).join(' · ');
      const badge = it.kind === 'personal'
        ? `<span class="pill pill-p">${en ? 'Personal' : '个人'} · ${esc(it.depth)} · ${en ? 'Act' : '活跃'} ${it.activity || 1}</span>`
        : `<span class="pill">${en ? 'Signal' : '采集'} · ${esc(tChannel(it))}</span>`;
      const ex = tExcerpt(it);
      popEl.innerHTML = `
        <div class="hover-pop-top">${badge}<span>${esc(it.date || '')}</span></div>
        <div class="hover-pop-title">${esc(tTitle(it))}</div>
        ${tagNames ? `<div class="hover-pop-tags">${esc(tagNames)}</div>` : ''}
        ${ex ? `<div class="hover-pop-ex">${esc(ex)}</div>` : ''}
      `;
      popEl.classList.remove('hidden');
      positionHoverPop(clientX, clientY);
      setLinkedStreamHighlight(id);
    }

    function positionHoverPop(clientX, clientY) {
      if (popEl.classList.contains('hidden')) return;
      const pad = 12;
      const vw = window.innerWidth;
      const vh = window.innerHeight;
      const pw = popEl.offsetWidth || Math.min(304, vw - pad * 2);
      const ph = popEl.offsetHeight || 124;

      let left, top;
      if (clientX + 16 + pw <= vw - pad) {
        left = clientX + 16;
        top = clientY - 18;
      } else if (clientX - pw - 16 >= pad) {
        left = clientX - pw - 16;
        top = clientY - 18;
      } else {
        left = clientX - pw / 2;
        top = (clientY - ph - 16 >= pad) ? (clientY - ph - 16) : (clientY + 20);
      }

      left = Math.max(pad, Math.min(left, Math.max(pad, vw - pw - pad)));
      top = Math.max(pad, Math.min(top, Math.max(pad, vh - ph - pad)));
      popEl.style.left = `${Math.round(left)}px`;
      popEl.style.top = `${Math.round(top)}px`;
    }

    function hideHoverPop() {
      popEl.classList.add('hidden');
      setLinkedStreamHighlight(null);
      setLinkedChartHighlight(null);
    }

    function setLinkedStreamHighlight(itemId) {
      document.querySelectorAll('.stream-item[data-list-id]').forEach(btn => {
        btn.classList.toggle('is-linked', Boolean(itemId && btn.dataset.listId === itemId));
      });
    }

    function setLinkedChartHighlight(itemId) {
      d3.selectAll('.d3-item-mark').each(function() {
        const el = d3.select(this);
        const hid = el.attr('data-hid');
        const active = Boolean(itemId && hid === itemId);
        el.classed('is-focus', active);
        if (this.tagName === 'line') {
          const baseW = el.attr('data-base-w') || 2;
          el.attr('stroke-width', active ? 4.2 : baseW);
        } else {
          el.select('rect.mark-vis')
            .attr('stroke', active ? 'var(--ink)' : 'none')
            .attr('stroke-width', active ? 1.6 : 0);
        }
      });
    }

    /* ================= VIEW 1B: 1:1 True-Pixel D3 Interactive Domain Drill-Down ================= */
    let drillZoomBehavior = null;
    let drillSvgSel = null;

    function resetDrillZoom() {
      state.drillZoomDomain = null;
      if (drillSvgSel && drillZoomBehavior) {
        drillSvgSel.transition().duration(320).ease(d3.easeCubicOut).call(drillZoomBehavior.transform, d3.zoomIdentity);
      } else {
        state.drillZoomTransform = d3.zoomIdentity;
        renderDrillView();
      }
    }

    function selectDrillTag(tid) {
      hideHoverPop();
      state.drillTag = state.drillTag === tid ? null : tid;
      renderDrillView();
    }

    function renderDrillView() {
      const rIdx = ROOTS.findIndex(r => r.id === state.drillRoot);
      const root = ROOTS[rIdx] || ROOTS[0];
      const code = '0' + (rIdx + 1);
      const col = DOMAIN_COLORS[rIdx] || '#1e3a5f';
      document.getElementById('drill-title').textContent = `${code} ${tTag(root)}`;

      const childTags = TAGS.filter(t => t.depth === 2 && t.parent_id === root.id);
      if (state.drillTag && TAG_BY_ID.get(state.drillTag)?.parent_id !== root.id) {
        state.drillTag = childTags[0] ? childTags[0].id : null;
      }

      const stage = document.getElementById('drill-stage-card');
      const refHtml = `<div class="ref-strip desktop-flex" style="width:100%;">` +
        ROOTS.map((r, i) => {
          const cnt = OV.notes.filter(n => n.rootTid === r.id).length;
          return `<button class="ref-pill ${r.id === root.id ? 'active' : ''}" onclick="openDrill('${r.id}')">${esc(tRootShort(r, i))} (${cnt})</button>`;
        }).join('') +
        `<button class="ref-pill" onclick="switchView('library');selectLibNode('flomo');">${isEn() ? 'Memos' : '随手记'} (${OV.flomo.length})</button></div>`;

      stage.innerHTML = refHtml + `<div id="drill-d3-mount" style="flex:1;display:flex;align-items:center;width:100%;min-height:320px;"></div>`;

      const isMobile = window.innerWidth <= 768;
      mountD3Subtracks(root, childTags, col, isMobile);
      renderDrillList();
    }

    function mountD3Subtracks(root, childTags, col, isMobile) {
      const mountNode = document.getElementById('drill-d3-mount');
      if (!mountNode) return;
      const stageNode = document.getElementById('drill-stage-card');
      const W = Math.max(280, mountNode.clientWidth || (isMobile ? 330 : 720));
      const availH = (!isMobile && stageNode) ? (stageNode.clientHeight - 78) : (childTags.length * 58 + 36);
      const H = isMobile ? (childTags.length * 58 + 36) : Math.max(460, Math.min(680, availH));
      const topPad = isMobile ? 8 : 16;
      const rowH = Math.floor((H - topPad - 32) / Math.max(1, childTags.length));
      const L = isMobile ? (isEn() ? 110 : 102) : (isEn() ? 142 : 136);
      const R = isMobile ? 6 : 14;

      const baseDom = getBaseTimeDomain();
      const xBase = d3.scaleTime().domain(baseDom).range([L, W - R]);

      // 1:1 CSS Pixel SVG (exact 14px titles & 12px counts/ticks!)
      const svg = d3.select(mountNode).append('svg')
        .attr('width', W)
        .attr('height', H)
        .style('display', 'block')
        .style('user-select', 'none');
      drillSvgSel = svg;

      svg.append('defs').append('clipPath').attr('id', 'drill-plot-clip')
        .append('rect').attr('x', L).attr('y', 0).attr('width', W - L - R).attr('height', H);

      const gRowBgs = svg.append('g');
      const gGrid = svg.append('g');
      const gLabels = svg.append('g');
      const gPlot = svg.append('g').attr('clip-path', 'url(#drill-plot-clip)');
      const gCross = svg.append('g').style('display', 'none').style('pointer-events', 'none');
      const crossLine = gCross.append('line')
        .attr('y1', topPad).attr('y2', H - 26)
        .attr('stroke', 'var(--blue-mid)').attr('stroke-width', 1).attr('stroke-dasharray', '3 3').attr('stroke-opacity', 0.55);

      const cntTexts = [];
      childTags.forEach((tg, idx) => {
        const yMid = topPad + idx * rowH + rowH * 0.52;
        const on = state.drillTag === tg.id;

        gRowBgs.append('rect')
          .attr('x', 2).attr('y', yMid - rowH * 0.43).attr('width', W - 4).attr('height', rowH * 0.86).attr('rx', 8)
          .attr('fill', on ? 'var(--blue-soft)' : 'transparent')
          .style('cursor', 'pointer')
          .on('click', () => selectDrillTag(tg.id));

        const lblG = gLabels.append('g').style('cursor', 'pointer').on('click', () => selectDrillTag(tg.id));
        lblG.append('text')
          .attr('x', isMobile ? 8 : 12).attr('y', yMid - 7)
          .attr('font-size', isMobile ? 13 : 14).attr('font-weight', 500)
          .attr('fill', on ? 'var(--blue)' : 'var(--ink)')
          .text(tTag(tg));
        cntTexts.push(lblG.append('text')
          .attr('x', isMobile ? 8 : 12).attr('y', yMid + 12)
          .attr('font-size', 12));

        gLabels.append('line').attr('x1', L).attr('y1', yMid).attr('x2', W - R).attr('y2', yMid).attr('stroke', 'var(--line)');
      });

      const tagLayers = childTags.map(() => gPlot.append('g'));

      function drawSubtracks(xCur) {
        const [d0, d1] = xCur.domain();
        const { gridCols } = computeAdaptiveCalendar(xCur);

        gGrid.selectAll('*').remove();
        gridCols.forEach((gc, gi) => {
          if (isMobile && gi % 2 !== 0 && gi !== gridCols.length - 1) return;
          if (gc.showLine && !isMobile && gc.xLine >= L && gc.xLine <= W - R) {
            gGrid.append('line')
              .attr('x1', gc.xLine).attr('y1', topPad).attr('x2', gc.xLine).attr('y2', H - 26)
              .attr('stroke', 'var(--line)').attr('stroke-dasharray', '2 3').attr('stroke-opacity', 0.82);
          }
          if (gc.xMid >= L + 12 && gc.xMid <= W - R - 12) {
            gGrid.append('text')
              .attr('x', gc.xMid).attr('y', H - 8).attr('text-anchor', 'middle')
              .attr('font-size', 12).attr('fill', 'var(--muted)')
              .text(gc.lbl);
          }
        });

        childTags.forEach((tg, idx) => {
          const yMid = topPad + idx * rowH + rowH * 0.52;
          const on = state.drillTag === tg.id;
          const pNotes = OV.notes.filter(n => (n.tag_ids || []).includes(tg.id) && n._dt >= d0 && n._dt <= d1 && passDepth(n, state.depthFilter));
          const sSigs = OV.signals.filter(s => (s.tag_ids || []).includes(tg.id) && s._dt >= d0 && s._dt <= d1);
          const warn = sSigs.length >= 120 && pNotes.length <= 4;

          cntTexts[idx].attr('fill', warn ? 'var(--amber)' : 'var(--muted)').text(`${pNotes.length} / ${sSigs.length}`);

          const layer = tagLayers[idx];
          layer.selectAll('*').remove();

          const maxTicks = Math.max(40, Math.floor((W - L - R) / 4.5));
          const step = Math.max(1, Math.ceil(sSigs.length / maxTicks));
          const sampledS = [];
          for (let i = 0; i < sSigs.length; i += step) sampledS.push(sSigs[i]);

          const sG = layer.selectAll('g.sub-sig')
            .data(sampledS, d => d.id)
            .join('g')
            .attr('class', 'sub-sig d3-item-mark')
            .attr('data-hid', d => d.id)
            .style('cursor', 'pointer')
            .on('mouseenter', (ev, d) => showHoverPop(d.id, ev.clientX, ev.clientY))
            .on('mousemove', ev => positionHoverPop(ev.clientX, ev.clientY))
            .on('mouseleave', hideHoverPop)
            .on('click', (ev, d) => { ev.stopPropagation(); openItem(d.id, [d.id]); });

          sG.append('rect')
            .attr('x', d => xCur(d._dt) - 3.5).attr('y', yMid + 1)
            .attr('width', 7).attr('height', isMobile ? 11 : 14).attr('fill', 'transparent');
          sG.append('rect')
            .attr('class', 'mark-vis')
            .attr('x', d => xCur(d._dt) - 0.65).attr('y', yMid + 2.5)
            .attr('width', 1.3).attr('height', isMobile ? 8 : 10)
            .attr('fill', warn ? 'var(--amber)' : 'var(--tick-sig)').attr('fill-opacity', 0.78);

          const bw = isMobile ? 2.0 : 2.5;
          const spread = spreadD3Positions(pNotes, xCur, isMobile ? 2.6 : 3.4, L + 2, W - R - 2);
          const pG = layer.selectAll('g.sub-note')
            .data(spread, d => d.n.id)
            .join('g')
            .attr('class', 'sub-note d3-item-mark')
            .attr('data-hid', d => d.n.id)
            .style('cursor', 'pointer')
            .on('mouseenter', (ev, d) => showHoverPop(d.n.id, ev.clientX, ev.clientY))
            .on('mousemove', ev => positionHoverPop(ev.clientX, ev.clientY))
            .on('mouseleave', hideHoverPop)
            .on('click', (ev, d) => { ev.stopPropagation(); openItem(d.n.id, [d.n.id]); });

          const bhOf = n => isMobile
            ? (n.depth === 'L3' ? 16 : (n.depth === 'L2' ? 11 : 7))
            : (n.depth === 'L3' ? 24 : (n.depth === 'L2' ? 17 : 10));

          pG.append('rect')
            .attr('x', d => d.x - 4.5).attr('y', d => yMid - bhOf(d.n) - 4)
            .attr('width', 9).attr('height', d => bhOf(d.n) + 6).attr('fill', 'transparent');
          pG.append('rect')
            .attr('class', 'mark-vis')
            .attr('x', d => d.x - bw / 2).attr('y', d => yMid - bhOf(d.n))
            .attr('width', bw).attr('height', d => bhOf(d.n)).attr('rx', 1)
            .attr('fill', on ? 'var(--blue)' : col).attr('fill-opacity', 0.95);

          if (!isMobile) {
            pG.filter(d => LANDMARK_IDS.has(d.n.id))
              .append('circle')
              .attr('cx', d => d.x).attr('cy', d => yMid - bhOf(d.n) - 4)
              .attr('r', 1.8).attr('fill', 'var(--ink)');
          }
        });
      }

      if (!isMobile) {
        drillZoomBehavior = d3.zoom()
          .scaleExtent([1, 24])
          .extent([[L, 0], [W - R, H]])
          .translateExtent([[L, 0], [W - R, H]])
          .on('zoom', ev => {
            hideHoverPop();
            state.drillZoomTransform = ev.transform;
            const xCur = ev.transform.rescaleX(xBase);
            state.drillZoomDomain = ev.transform.k > 1.03 ? xCur.domain() : null;
            drawSubtracks(xCur);
            renderDrillList();
          });

        svg.call(drillZoomBehavior).on('dblclick.zoom', resetDrillZoom);

        svg.on('mousemove', ev => {
          const [mx] = d3.pointer(ev);
          if (mx >= L && mx <= W - R) {
            gCross.style('display', null);
            crossLine.attr('x1', mx).attr('x2', mx);
          } else {
            gCross.style('display', 'none');
          }
        }).on('mouseleave', () => {
          gCross.style('display', 'none');
          hideHoverPop();
        });

        if (state.drillZoomTransform && state.drillZoomTransform.k > 1.03) {
          svg.call(drillZoomBehavior.transform, state.drillZoomTransform);
          return;
        }
      }
      drawSubtracks(xBase);
    }

    function renderDrillList() {
      const targetTid = state.drillTag || state.drillRoot;
      const targetTag = TAG_BY_ID.get(targetTid);
      document.getElementById('drill-list-title').textContent = targetTag ? tTag(targetTag) : '';

      const zReset = document.getElementById('drill-zoom-reset');
      if (state.drillZoomDomain) {
        zReset.classList.remove('hidden');
        zReset.textContent = `↺ ${fmtYM(state.drillZoomDomain[0])}–${fmtYM(state.drillZoomDomain[1])}`;
      } else {
        zReset.classList.add('hidden');
      }

      const activeDom = state.drillZoomDomain || getBaseTimeDomain();
      const pool = ITEMS.filter(it => {
        if (!it._tags.has(targetTid)) return false;
        if (!inTimeRange(it._dt, activeDom)) return false;
        if (state.drillScope === 'personal' && it.kind !== 'personal') return false;
        if (it.kind === 'personal' && !passDepth(it, state.depthFilter)) return false;
        if (it.kind === 'signal' && state.depthFilter !== 'all') return false;
        return true;
      });

      const pCnt = pool.filter(x => x.kind === 'personal').length;
      const sCnt = pool.length - pCnt;
      document.getElementById('drill-list-cnt').textContent = `${pCnt} / ${sCnt}`;

      const sorted = sortItems(pool);
      const shown = sorted.slice(0, 80);
      const navIds = shown.map(x => x.id);

      document.getElementById('drill-stream-list').innerHTML = shown.map(it => `
        <button class="stream-item" data-list-id="${it.id}"
          onmouseenter="setLinkedChartHighlight('${it.id}')"
          onmouseleave="setLinkedChartHighlight(null)"
          onclick="openItem('${it.id}', ${JSON.stringify(navIds).replace(/"/g, '&quot;')})">
          <div class="stream-item-title">${esc(tTitle(it))}</div>
          <div class="stream-item-meta">
            <span class="${it.kind === 'personal' ? 'dot-p' : 'dot-s'}"></span>
            <span>${it.kind === 'personal' ? `${esc(it.depth)} · ${isEn() ? 'Act' : '活跃'} ${it.activity || 1}` : `${isEn() ? 'Signal' : '采集'} · ${esc(tChannel(it))}`}</span>
            ${it.date ? `<span>· ${esc(it.date.slice(0, 7))}</span>` : ''}
          </div>
        </button>
      `).join('') || `<div style="padding:20px 4px;color:var(--muted);font-size:var(--fs-sm);">${isEn() ? 'No entries match current filters' : '当前时段与筛选无记录'}</div>`;
    }

    /* ================= VIEW 2: 全知识库 (Uniform 148px Fixed-Height Grid Cards) ================= */
    function setLibSrc(s) {
      state.libSrc = s;
      if (s === 'signal') state.libLvl = 'all';
      state.libLimit = 48;
      syncControlPills();
      renderLibrary();
    }

    function setLibLvl(lv) {
      state.libLvl = lv;
      if (lv !== 'all' && state.libSrc === 'signal') state.libSrc = 'personal';
      state.libLimit = 48;
      syncControlPills();
      renderLibrary();
    }

    function syncSearch(val) {
      state.libQ = val;
      state.libLimit = 48;
      const dIn = document.getElementById('lib-q');
      const mIn = document.getElementById('lib-q-m');
      if (dIn && dIn.value !== val) dIn.value = val;
      if (mIn && mIn.value !== val) mIn.value = val;
      renderLibrary();
    }

    function selectLibNode(nid) {
      state.libNode = nid;
      state.libLimit = 48;
      renderLibrary();
    }

    function renderLibrary() {
      syncControlPills();
      const en = isEn();
      const codes = ROOTS.map((r, i) => r.code || String(i + 1).padStart(2, '0'));

      let treeHtml = `<button class="tree-row ${state.libNode === 'all' ? 'active' : ''}" onclick="selectLibNode('all')">
        <span>${en ? 'All Domains' : '全部'}</span><span class="tree-cnt">${ITEMS.length.toLocaleString()}</span>
      </button>`;
      ROOTS.forEach((r, idx) => {
        const cnt = MEMBERS.get(r.id)?.size || 0;
        treeHtml += `<button class="tree-row ${state.libNode === r.id ? 'active' : ''}" onclick="selectLibNode('${r.id}')">
          <span>${codes[idx]} ${esc(tTag(r))}</span><span class="tree-cnt">${cnt}</span>
        </button>`;
        const children = TAGS.filter(t => t.depth === 2 && t.parent_id === r.id);
        if (state.libNode === r.id || children.some(c => c.id === state.libNode)) {
          children.forEach(c => {
            const cCnt = MEMBERS.get(c.id)?.size || 0;
            treeHtml += `<button class="tree-row tree-child ${state.libNode === c.id ? 'active' : ''}" onclick="selectLibNode('${c.id}')">
              <span>${esc(tTag(c))}</span><span class="tree-cnt">${cCnt}</span>
            </button>`;
          });
        }
      });
      const flTotal = OV.flomo.length + (OV.flomoNotes ? OV.flomoNotes.length : 0);
      treeHtml += `<button class="tree-row ${state.libNode === 'flomo' ? 'active' : ''}" onclick="selectLibNode('flomo')">
        <span>${en ? 'Quick Memos' : 'Flomo 随手记'}</span><span class="tree-cnt">${flTotal}</span>
      </button>`;
      document.getElementById('lib-tree').innerHTML = treeHtml;

      let chipHtml = `<button class="m-chip ${state.libNode === 'all' ? 'active' : ''}" onclick="selectLibNode('all')">${en ? 'All' : '全部'}</button>`;
      ROOTS.forEach((r, idx) => {
        const activeRoot = state.libNode === r.id || TAG_BY_ID.get(state.libNode)?.parent_id === r.id;
        chipHtml += `<button class="m-chip ${activeRoot ? 'active' : ''}" onclick="selectLibNode('${r.id}')">${esc(tRootShort(r, idx))}</button>`;
      });
      chipHtml += `<button class="m-chip ${state.libNode === 'flomo' ? 'active' : ''}" onclick="selectLibNode('flomo')">${en ? 'Memos' : '随手记'}</button>`;
      document.getElementById('lib-m-chips').innerHTML = chipHtml;

      const q = state.libQ.trim().toLowerCase();

      if (state.libNode === 'flomo') {
        const fNotes = (OV.flomoNotes || []).filter(fn => !q || (`${fn.title} ${fn.title_en || ''} ${fn.excerpt || ''} ${fn.excerpt_en || ''} ${(fn.tags || []).join(' ')}`).toLowerCase().includes(q));
        const fls = OV.flomo.filter(f => !q || (`${f.date} ${f.tag} ${f.tag_en || ''} ${f.fullText} ${f.fullText_en || ''}`).toLowerCase().includes(q));
        const fnIds = fNotes.map(x => x.id);
        const fnCards = fNotes.map(fn => `
          <button class="note-card" onclick="openItem('${fn.id}', ${JSON.stringify(fnIds).replace(/"/g, '&quot;')})">
            <div class="note-card-top">
              <span class="pill pill-p">${en ? 'Memo' : '随手记'} · ${esc(fn.depth)}</span><span class="note-card-date">${esc(fn.date)}</span>
            </div>
            <div class="note-card-title">${esc(tTitle(fn))}</div>
            <div class="note-card-meta">flomo/notes</div>
            <div class="note-card-ex">${esc(tExcerpt(fn))}</div>
          </button>
        `).join('');
        const memoCards = fls.slice(0, state.libLimit).map(f => `
          <button class="note-card" onclick="openDoc('atlas-inbox-flomo')">
            <div class="note-card-top">
              <span class="pill">#${esc(tMemoTag(f))}</span><span class="note-card-date">${esc(f.date)}</span>
            </div>
            <div class="note-card-ex" style="-webkit-line-clamp:3;">${esc(tMemoFull(f).slice(0, 160))}</div>
          </button>
        `).join('');
        document.getElementById('lib-cards').innerHTML = (fnCards + memoCards) || `<div style="grid-column:1/-1;padding:32px;text-align:center;color:var(--muted);">${en ? 'No matching memos' : '无匹配记录'}</div>`;
        document.getElementById('lib-more').innerHTML = '';
        return;
      }

      const filtered = ITEMS.filter(it => {
        if (state.libNode !== 'all' && !it._tags.has(state.libNode)) return false;
        if (state.libSrc === 'personal' && it.kind !== 'personal') return false;
        if (state.libSrc === 'signal' && it.kind !== 'signal') return false;
        if (state.libLvl === 'L23' && !(it.kind === 'personal' && (it.depth === 'L2' || it.depth === 'L3'))) return false;
        if (state.libLvl === 'L3' && !(it.kind === 'personal' && it.depth === 'L3')) return false;
        if (q) {
          const enTags = (it.tag_ids || []).map(tid => TAG_BY_ID.get(tid)?.name_en || '').join(' ');
          const hay = `${it.title} ${it.title_en || ''} ${it.excerpt || ''} ${it.excerpt_en || ''} ${it.channel || ''} ${it.channel_en || ''} ${it.sub || ''} ${(it.tags || []).join(' ')} ${enTags}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      const sorted = sortItems(filtered);
      const shown = sorted.slice(0, state.libLimit);
      const navIds = shown.map(x => x.id);

      document.getElementById('lib-cards').innerHTML = shown.map(it => {
        const tagNames = (it.tag_ids || []).map(tid => tTag(tid)).filter(Boolean).join(' · ');
        const badge = it.kind === 'personal' ? `${en ? 'Personal' : '个人'} · ${it.depth}` : `${en ? 'Signal' : '采集'} · ${tChannel(it)}`;
        const domDisp = tDomain(it);
        const metaLine = it.kind === 'personal'
          ? `${domDisp} / ${tagNames} · ${en ? 'Act' : '活跃'} ${it.activity || 1}`
          : `${domDisp} / ${tagNames}`;
        return `
          <button class="note-card" onclick="openItem('${it.id}', ${JSON.stringify(navIds).replace(/"/g, '&quot;')})">
            <div class="note-card-top">
              <span class="pill ${it.kind === 'personal' ? 'pill-p' : ''}">${esc(badge)}</span>
              <span class="note-card-date">${esc((it.date || '').slice(0, 7))}</span>
            </div>
            <div class="note-card-title">${esc(tTitle(it))}</div>
            <div class="note-card-meta">${esc(metaLine)}</div>
            <div class="note-card-ex">${esc(tExcerpt(it))}</div>
          </button>
        `;
      }).join('') || `<div style="grid-column:1/-1;padding:32px;text-align:center;color:var(--muted);">${en ? 'No matching entries' : '无匹配记录'}</div>`;

      document.getElementById('lib-more').innerHTML = sorted.length > state.libLimit
        ? `<button class="btn-quiet" onclick="state.libLimit+=48;renderLibrary();">${en ? 'Load More' : '加载更多'} (${sorted.length - state.libLimit})</button>`
        : '';
    }

    /* ================= Cross-Origin Live-Probing Desktop Local Path & Upload Archiving ================= */
    let syncRecheckTimer = null;
    function updateSyncBtnState(syncObj) {
      const btn = document.getElementById('btn-sync-cloud');
      if (!btn) return;
      if (!state.desktopApi) {
        btn.classList.add('hidden');
        return;
      }
      btn.classList.remove('hidden');
      const isSyncing = Boolean(syncObj && syncObj.syncing);
      const hasErr = Boolean(syncObj && syncObj.lastError);
      const aligned = Boolean(syncObj && !isSyncing && syncObj.githubSynced && syncObj.gcsSynced);
      if (isSyncing) {
        btn.textContent = '↻ 云同步中…';
        btn.style.color = 'var(--blue)';
        btn.title = '正在后台并行推送 GitHub 与 Google Cloud Storage';
      } else if (hasErr) {
        btn.textContent = '⚠ 同步重试';
        btn.style.color = 'var(--amber)';
        btn.title = syncObj.lastError;
      } else if (aligned) {
        btn.textContent = '✓ 云已同步';
        btn.style.color = 'var(--muted)';
        btn.title = 'GitHub 与 Google Cloud 线上网页均已是最新';
      } else {
        btn.textContent = '↻ 待同步云端';
        btn.style.color = 'var(--blue)';
        btn.title = '点击同步至 GitHub 与 Google Cloud';
      }
      if ((isSyncing || !aligned) && !syncRecheckTimer) {
        syncRecheckTimer = setTimeout(async () => {
          syncRecheckTimer = null;
          await probeDesktopApi();
        }, isSyncing ? 2500 : 10000);
      }
    }

    async function triggerCloudSync() {
      const btn = document.getElementById('btn-sync-cloud');
      if (!btn || !state.desktopApi) return;
      const oldTxt = btn.textContent;
      btn.disabled = true;
      btn.textContent = '↻ 云同步中…';
      try {
        const res = await fetch(`${API_BASE}/api/sync-cloud`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' });
        const data = await res.json();
        updateSyncBtnState(data.status || { syncing: true });
      } catch (err) {
        btn.textContent = oldTxt;
      } finally {
        btn.disabled = false;
      }
    }

    async function probeDesktopApi() {
      // Only probe localhost desktop API when running on localhost / 127.0.0.1 (avoids browser local-network permission prompts on public GitHub Pages!)
      if (!['127.0.0.1', 'localhost'].includes(location.hostname)) {
        state.desktopApi = false;
        updateSyncBtnState(null);
        return false;
      }
      try {
        const ctrl = new AbortController();
        const timer = setTimeout(() => ctrl.abort(), 1400);
        const res = await fetch('/api/ping', { cache: 'no-store', signal: ctrl.signal });
        clearTimeout(timer);
        if (res.ok) {
          const data = await res.json();
          if (data && data.desktop) {
            API_BASE = '';
            state.desktopApi = true;
            updateSyncBtnState(data.sync);
            return true;
          }
        }
      } catch (err) {
        console.info('Local desktop probe skipped:', err.message || err);
      }
      state.desktopApi = false;
      updateSyncBtnState(null);
      return false;
    }

    const DEMO_PRESETS_EN = {
      practice: `# Weekly Plain-Text Review Workflow Postmortem\n\n## 1. Context & Goal\nConsolidate scattered highlights, terminal snippets, and project fieldnotes into one local Markdown repository—eliminating cross-app lock-in.\n\n## 2. Architecture Trade-offs\n\n| Approach | Maintenance Cost | 10-Year Survivability |\n|---|---|---|\n| Proprietary SaaS database | Dependent on vendor pricing & export | Medium |\n| Local Markdown + static D3 compiler | Zero server ops, native Git history | Very High |\n\n## 3. Field Benchmark\nAfter four weeks in daily use, weekly review overhead dropped from 45 minutes to under 5 minutes with full Git diff traceability.`,
      thought: `# Why Cutting Parallel Side Projects in Half Doubled Shipping Velocity\n\n## Core Observation\nJuggling three side builds simultaneously forced a 30-minute working-memory reload on every context switch.\n\n## Boundary Condition\nEnforcing a strict WIP limit of 1 core build + 1 weekend spike halved end-to-end cycle time. Switch to a secondary task only when blocked on external review.`,
      reading: `# Book Notes: Thinking in Systems — Stocks, Flows, and Balancing Loops\n\n## Chapter Synthesis\n1. **Stocks act as system memory**: Both cognitive depth and user trust lag daily flow fluctuations; optimizing short-term spikes rarely shifts the stock.\n2. **Balancing loops set hard ceilings**: Every reinforcing growth curve eventually meets an attention or physical bottleneck.`,
      flomo: `Added explicit boundary conditions and a counter-example to an older note today—turned a vague hunch into a reusable decision rule.`
    };

    const DEMO_PRESETS_ZH = {
      practice: `# 个人周度回顾自动化工作流实测复盘\n\n## 1. 背景与目标\n把散落在不同位置的阅读摘录、终端命令笔记与灵感汇总到同一套本地 Markdown 目录中，消除跨软件检索成本。\n\n## 2. 方案对比与取舍\n\n| 方案 | 维护成本 | 十年可读性 |\n|---|---|---|\n| 商业云端笔记 | 依赖厂商存续与导出格式 | 中 |\n| 本地纯文本 + 静态时间轴编译 | 零服务器运维，Git 原生备份 | 极高 |\n\n## 3. 实测结论\n连续运行四周后，每周整理耗时从 45 分钟降到 5 分钟以内，且所有历史版本可精确回溯。`,
      thought: `# 为什么减少同时开启的项目数反而提升了交付速度\n\n## 核心观察\n过去总习惯同时推进三个支线想法，结果每次切换上下文都要重新加载半小时背景记忆。\n\n## 适用边界\n把在制品上限（WIP Limit）严格锁死在 1 个主线任务 + 1 个周末微实验后，单个项目的闭环周期缩短了一半以上。只有在等待外部反馈阻塞时才切换到备选任务。`,
      reading: `# 《系统之美》存量、流量与调节回路拆解笔记\n\n## 章节要点梳理\n1. **存量是系统的记忆**：无论是认知积累还是信任口碑，变化都具有明显的滞后性，不能只盯住当天的瞬时流量波动。\n2. **识别增强回路与调节回路**：任何指数增长最终都会遇到物理或注意力上限的调节回路约束。`,
      flomo: `今天试着把一篇旧笔记补上了「适用前提与反例」，原本模糊的经验立刻变成了下次能直接调用的判断标尺。`
    };

    function fillDemoPreset(kind) {
      const presets = isEn() ? DEMO_PRESETS_EN : DEMO_PRESETS_ZH;
      if (kind === 'flomo') {
        const ta = document.getElementById('arch-flomo-text');
        if (ta) { ta.value = presets.flomo; ta.focus(); }
        return;
      }
      const ta = document.getElementById('arch-compose-text');
      if (ta) { ta.value = presets[kind] || presets.practice; ta.focus(); }
      document.getElementById('arch-status').textContent = isEn()
        ? 'Sample draft loaded — click "Auto-Tag & Plot on Timeline" below to watch live classification.'
        : '已填入模拟草稿，点击下方「自动打标并归入时间轴」即可体验实时分类入轨。';
    }

    function renderLiteMarkdown(md) {
      const lines = String(md || '').replace(/\r\n/g, '\n').split('\n');
      const out = [];
      let inCode = false;
      for (const rawLn of lines) {
        if (rawLn.trim().startsWith('```')) {
          inCode = !inCode;
          out.push(inCode ? '<div class="code-wrap"><pre><code>' : '</code></pre></div>');
          continue;
        }
        if (inCode) { out.push(esc(rawLn) + '\n'); continue; }
        const ln = rawLn.trim();
        if (!ln) continue;
        if (ln.startsWith('### ')) out.push(`<h3>${esc(ln.slice(4))}</h3>`);
        else if (ln.startsWith('## ')) out.push(`<h2>${esc(ln.slice(3))}</h2>`);
        else if (ln.startsWith('# ')) continue;
        else if (ln.startsWith('- ') || ln.startsWith('* ')) out.push(`<p>• ${esc(ln.slice(2))}</p>`);
        else out.push(`<p>${esc(ln).replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/`([^`]+)`/g, '<code>$1</code>')}</p>`);
      }
      return out.join('\n') || '<p>（空白笔记）</p>';
    }

    function classifyInBrowser(rawMd, filenameHint = '') {
      let body = String(rawMd || '').trim();
      let fmDate = '';
      if (body.startsWith('---\n')) {
        const idx = body.indexOf('\n---\n', 4);
        if (idx > 0) {
          const fm = body.slice(4, idx);
          const mDt = fm.match(/^date:\s*["']?(\d{4}-\d{2}-\d{2})/m);
          if (mDt) fmDate = mDt[1];
          body = body.slice(idx + 5).trim();
        }
      }
      let title = '';
      for (const ln of body.split('\n').slice(0, 10)) {
        if (ln.startsWith('# ')) { title = ln.slice(2).trim(); break; }
      }
      if (!title) title = (filenameHint || '').replace(/\.(md|markdown)$/i, '') || (body.split('\n')[0] || '随手试写笔记').replace(/^#+\s*/, '').slice(0, 36);

      const low = `${title}\n${body}`.toLowerCase();
      const leaves = TAGS.filter(t => t.depth === 2);
      const scored = leaves.map(t => {
        let sc = 0;
        if (low.includes(t.name.toLowerCase())) sc += 4;
        if (t.name_en && low.includes(t.name_en.toLowerCase())) sc += 4;
        (t.keywords || []).forEach(kw => {
          const k = String(kw).toLowerCase();
          if (k && low.includes(k)) sc += title.toLowerCase().includes(k) ? 2.6 : 1.3;
        });
        return { sc, t };
      }).sort((a, b) => b.sc - a.sc);

      const chosen = (scored[0] && scored[0].sc > 0)
        ? scored.filter((x, i) => i === 0 || (i < 2 && x.sc >= scored[0].sc * 0.6)).map(x => x.t)
        : [leaves[0]];

      const primary = chosen[0];
      const root = TAG_BY_ID.get(primary.parent_id) || ROOTS[0];
      const chars = body.replace(/\s+/g, '').length;
      const enWords = (body.match(/[A-Za-z0-9_'-]+/g) || []).length;
      const cjkChars = (body.match(/[\u4e00-\u9fff]/g) || []).length;
      const effVol = cjkChars + Math.round(enWords * 3.4);
      const headings = (body.match(/^#{1,3}\s+/gm) || []).length;
      const hasStruct = body.includes('|---') || body.includes('```');

      let type = 'concept';
      if (/读书|拆解|章节|《|book notes|chapter|synthesis/i.test(low)) type = 'reading';
      else if (/复盘|实测|实验|项目|工作流|postmortem|benchmark|experiment|workflow/i.test(low)) type = 'practice';
      else if (effVol < 340 && headings <= 1) type = 'thought';

      let depth = 'L1';
      if (type === 'practice' && (effVol >= 260 || hasStruct)) depth = 'L3';
      else if (effVol >= 230 && (headings >= 2 || hasStruct || /边界|取舍|对比|为什么|boundary|trade-off|why /i.test(low))) depth = 'L2';
      else if (effVol < 110) depth = 'L0';

      const dateStr = fmDate || maxDateStr || new Date().toISOString().slice(0, 10);
      return {
        id: 'sb-' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
        title,
        folder: root.folder || `01_${root.name}`,
        domain: root.name,
        rootTid: root.id,
        sub: primary.subfolder || primary.name,
        path: `sandbox/${title}.md`,
        github_url: '',
        type,
        depth,
        tags: chosen.map(c => c.name),
        tag_ids: chosen.map(c => c.id),
        date: dateStr,
        dateEst: false,
        chars,
        imgs: 0,
        mermaids: 0,
        activity: depth === 'L3' ? 8 : (depth === 'L2' ? 5 : 3),
        excerpt: body.replace(/[#*`|>-]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 96),
        _bodyHtml: renderLiteMarkdown(body),
      };
    }

    function refreshAllViewsAfterMutation() {
      rebuildRuntimeIndex(state.hideBuiltInDemo);
      renderHeaderMeta();
      if (state.view === 'library') renderLibrary();
      else renderTimelineView();
    }

    function toggleHideBuiltInDemo() {
      state.hideBuiltInDemo = !state.hideBuiltInDemo;
      localStorage.setItem('kb-hide-demo-v1', state.hideBuiltInDemo ? '1' : '0');
      refreshAllViewsAfterMutation();
      document.getElementById('arch-status').textContent = state.hideBuiltInDemo
        ? (isEn() ? 'Built-in demo data hidden — timeline now shows only your own sandbox entries.' : '已隐藏内置模拟数据，当前时间轴仅展示你在浏览器沙盒中试写或拖入的记录。')
        : (isEn() ? 'Built-in demo dataset restored.' : '已恢复内置模拟数据。');
    }

    function clearSandboxEntries() {
      localStorage.removeItem('kb-sandbox-notes-v1');
      localStorage.removeItem('kb-sandbox-flomo-v1');
      state.hideBuiltInDemo = false;
      localStorage.setItem('kb-hide-demo-v1', '0');
      refreshAllViewsAfterMutation();
      document.getElementById('arch-status').textContent = isEn()
        ? 'Cleared browser sandbox entries and restored starter demo dataset.'
        : '已清空浏览器试写记录并恢复默认模拟样本。';
    }

    async function openArchiveModal(preferredTab) {
      document.getElementById('archive-modal').classList.remove('hidden');
      document.getElementById('arch-status').textContent = '';
      if (!state.desktopApi) {
        await probeDesktopApi();
      }
      const pathBtn = document.getElementById('arch-tab-btn-path');
      const sbBadge = document.getElementById('arch-sandbox-badge');
      const sbTools = document.getElementById('arch-sandbox-tools');
      const delOuter = document.getElementById('arch-del-outer');
      if (pathBtn) pathBtn.classList.toggle('hidden', !state.desktopApi);
      if (sbBadge) sbBadge.classList.toggle('hidden', state.desktopApi);
      if (sbTools) sbTools.classList.toggle('hidden', state.desktopApi);
      if (delOuter) delOuter.classList.toggle('hidden', !state.desktopApi || state.archTab !== 'path');

      let nextTab = preferredTab || state.archTab || 'compose';
      if (!state.desktopApi && nextTab === 'path') nextTab = 'compose';
      setArchTab(nextTab);
      if (nextTab === 'compose' && !document.getElementById('arch-compose-text').value.trim()) {
        fillDemoPreset('practice');
      }
      if (nextTab === 'flomo') {
        setTimeout(() => document.getElementById('arch-flomo-text')?.focus(), 40);
      }
    }

    function closeArchiveModal() {
      document.getElementById('archive-modal').classList.add('hidden');
    }

    function updateArchRuleCopy() {
      const tEl = document.getElementById('arch-rule-title');
      const dEl = document.getElementById('arch-rule-desc');
      const btn = document.getElementById('arch-submit-btn');
      if (!tEl || !dEl || !btn) return;
      const en = isEn();
      if (en) {
        const modeNote = state.desktopApi
          ? 'and commits to your local Git repository.'
          : 'and plots it live onto this browser timeline (clone locally & run <code>desktop_server.py</code> to persist to disk).';
        if (state.archTab === 'flomo') {
          tEl.textContent = 'Live Quick Memos Stream';
          dEl.innerHTML = 'Auto-attaches timestamp & tag, updating the bottom <code>Quick Memos</code> track ' + modeNote;
          btn.textContent = 'Save Quick Memo';
        } else if (state.archDest === 'flomo') {
          tEl.textContent = 'Save as Standalone Quick Note';
          dEl.innerHTML = 'Stores short Markdown entry under Quick Memos ' + modeNote;
          btn.textContent = 'Save to Quick Memos';
        } else {
          tEl.textContent = 'Auto-Tagging & L0–L3 Synthesis Depth';
          dEl.innerHTML = 'Infers domain, note type (<code>reading / practice / concept / thought</code>), depth (<code>L0–L3</code>), and taxonomy tags ' + modeNote;
          btn.textContent = 'Auto-Tag & Plot on Timeline';
        }
        return;
      }
      const modeNote = state.desktopApi ? '并写入本地 Git 仓库。' : '并实时插入当前浏览器时间轴（克隆到本地运行 desktop_server.py 即可持久落盘）。';
      if (state.archTab === 'flomo') {
        tEl.textContent = '随手记时间流实时入轨';
        dEl.innerHTML = '自动补齐时间戳与标签，更新首页最底轨 <code>Flomo 随手记</code> ' + modeNote;
        btn.textContent = '写入随手记';
      } else if (state.archDest === 'flomo') {
        tEl.textContent = '归入独立随手记';
        dEl.innerHTML = '作为短篇独立记录存入随手记分类 ' + modeNote;
        btn.textContent = '存入随手记';
      } else {
        tEl.textContent = '自动打标与 L0–L3 层级判定';
        dEl.innerHTML = '依据词表关键词与文本结构特征，自动判定归属主域、体裁（<code>reading / practice / concept / thought</code>）、内化度（<code>L0–L3</code>）与二级标签，' + modeNote;
        btn.textContent = '自动打标并归入时间轴';
      }
    }

    function setArchTab(tab) {
      if (!state.desktopApi && tab === 'path') tab = 'compose';
      state.archTab = tab;
      localStorage.setItem('werden-arch-tab', tab);
      document.querySelectorAll('#arch-tab-seg button').forEach(b => b.classList.toggle('active', b.dataset.atab === tab));
      document.getElementById('arch-pane-compose').classList.toggle('hidden', tab !== 'compose');
      document.getElementById('arch-pane-path').classList.toggle('hidden', tab !== 'path');
      document.getElementById('arch-pane-upload').classList.toggle('hidden', tab !== 'upload');
      document.getElementById('arch-pane-flomo').classList.toggle('hidden', tab !== 'flomo');
      document.getElementById('arch-dest-wrap').classList.toggle('hidden', tab === 'flomo');
      const delOuter = document.getElementById('arch-del-outer');
      if (delOuter) delOuter.classList.toggle('hidden', !state.desktopApi || tab !== 'path');
      updateArchRuleCopy();
      if (tab === 'flomo') {
        setTimeout(() => document.getElementById('arch-flomo-text')?.focus(), 30);
      }
    }

    function setArchDest(dest) {
      state.archDest = dest;
      document.querySelectorAll('#arch-dest-seg button').forEach(b => b.classList.toggle('active', b.dataset.adest === dest));
      updateArchRuleCopy();
    }

    function setFlomoTag(tg) {
      state.flomoTag = tg;
      document.querySelectorAll('#arch-flomo-tag-seg button').forEach(b => b.classList.toggle('active', b.dataset.ftag === tg));
    }

    async function pickNativePath(mode) {
      const st = document.getElementById('arch-status');
      st.textContent = '正在打开本机访达选择窗口…';
      try {
        const res = await fetch(`${API_BASE}/api/pick-path`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ mode })
        });
        const data = await res.json();
        if (!data.cancelled && data.path) {
          document.getElementById('arch-local-path').value = data.path;
        }
        st.textContent = '';
      } catch (err) {
        st.textContent = '唤起访达失败：' + err.message;
      }
    }

    function updateUploadLabel(filesList) {
      const files = filesList || document.getElementById('arch-file-input').files;
      if (filesList) state.droppedFiles = filesList;
      else state.droppedFiles = null;
      const lbl = document.getElementById('arch-upload-lbl');
      if (!files || !files.length) {
        lbl.textContent = '点击选择或将 .md 文件拖拽到此处';
      } else {
        lbl.textContent = `已选 ${files.length} 个文件：` + Array.from(files).map(f => f.name).slice(0, 3).join(', ');
      }
    }

    function fileToBase64(file) {
      return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => {
          const s = String(reader.result || '');
          resolve(s.includes(',') ? s.split(',')[1] : s);
        };
        reader.onerror = reject;
        reader.readAsDataURL(file);
      });
    }

    function textToBase64Utf8(str) {
      const bytes = new TextEncoder().encode(str);
      let bin = '';
      bytes.forEach(b => { bin += String.fromCharCode(b); });
      return btoa(bin);
    }

    async function submitArchive() {
      const btn = document.getElementById('arch-submit-btn');
      const st = document.getElementById('arch-status');

      // Pure Browser Guided Sandbox Path (works live on GitHub Pages with zero backend!)
      if (!state.desktopApi) {
        btn.disabled = true;
        const en = isEn();
        try {
          if (state.archTab === 'flomo') {
            const content = document.getElementById('arch-flomo-text').value.trim();
            if (!content) { st.textContent = en ? 'Please enter a memo first.' : '请先输入一条随手记内容'; btn.disabled = false; return; }
            const chosenTag = state.flomoTag === 'auto'
              ? (en
                  ? (/postmortem|decision|experiment|ship|rule/i.test(content) ? 'Reflection' : (/book|paper|article|read/i.test(content) ? 'Reading' : 'Daily'))
                  : (/复盘|判断|项目|实验/.test(content) ? '思考复盘' : (/书|文章|阅读/.test(content) ? '阅读摘录' : '日常记录')))
              : state.flomoTag;
            const dt = maxDateStr || new Date().toISOString().slice(0, 10);
            const sbFlomo = loadSandboxList('kb-sandbox-flomo-v1');
            sbFlomo.unshift({
              id: 'sb-flomo-' + Date.now().toString(36),
              date: dt,
              tag: chosenTag,
              chars: content.replace(/\s+/g, '').length,
              excerpt: content.slice(0, 100),
              fullText: `#${chosenTag} ${content}`,
            });
            saveSandboxList('kb-sandbox-flomo-v1', sbFlomo);
            document.getElementById('arch-flomo-text').value = '';
            refreshAllViewsAfterMutation();
            st.textContent = en
              ? `Added live to bottom Quick Memos track (${dt} · #${chosenTag})`
              : `已实时归入底部 Flomo 随手记轨（${dt} · #${chosenTag}）`;
            btn.disabled = false;
            return;
          }

          const newEntries = [];
          if (state.archTab === 'compose') {
            const md = document.getElementById('arch-compose-text').value.trim();
            if (!md) { st.textContent = en ? 'Enter a draft or pick a sample preset above.' : '请先输入或点选上方示例笔记'; btn.disabled = false; return; }
            newEntries.push(classifyInBrowser(md, 'trial_note.md'));
          } else if (state.archTab === 'upload') {
            const rawFiles = Array.from(state.droppedFiles || document.getElementById('arch-file-input').files || [])
              .filter(f => /\.(md|markdown|txt)$/i.test(f.name));
            if (!rawFiles.length) { st.textContent = en ? 'Please choose or drop at least one .md file.' : '请选择或拖入至少一个 .md 文件'; btn.disabled = false; return; }
            for (const f of rawFiles) {
              const txt = await f.text();
              newEntries.push(classifyInBrowser(txt, f.name));
            }
          }

          const sbNotes = loadSandboxList('kb-sandbox-notes-v1');
          saveSandboxList('kb-sandbox-notes-v1', [...newEntries, ...sbNotes]);
          refreshAllViewsAfterMutation();
          const first = newEntries[0];
          const dispDom = tDomain(first);
          const dispTags = (first.tag_ids || []).map(tid => '#' + tTag(tid)).join(' ');
          st.textContent = en
            ? `Classified → "${dispDom}" · ${first.depth} · ${first.type} · ${dispTags} (plotted on timeline)`
            : `自动打标完成：归入「${dispDom}」→ ${first.depth} · ${first.type} · ${dispTags}（已在时间轴生成新刻度柱）`;
          btn.disabled = false;
          setTimeout(() => {
            closeArchiveModal();
            openItem(first.id, [first.id]);
          }, 680);
          return;
        } catch (err) {
          st.textContent = (en ? 'Parse error: ' : '解析失败：') + err.message;
          btn.disabled = false;
          return;
        }
      }

      // Local Desktop Server Path (writes directly to disk & Git)
      const common = {
        deleteSource: document.getElementById('arch-chk-del').checked,
        forceFlomo: state.archDest === 'flomo',
      };

      btn.disabled = true;
      st.textContent = state.archTab === 'flomo'
        ? '正在写入本地随手记…'
        : '正在自动打标并写入本地仓库…';
      try {
        let res;
        if (state.archTab === 'flomo') {
          const content = document.getElementById('arch-flomo-text').value.trim();
          res = await fetch(`${API_BASE}/api/flomo-memo`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ content, tag: state.flomoTag }),
          });
        } else if (state.archTab === 'compose') {
          const md = document.getElementById('arch-compose-text').value.trim();
          const titleLine = (md.split('\n').find(l => l.startsWith('# ')) || '笔记').replace(/^#+\s*/, '').trim().slice(0, 32) || 'note';
          res = await fetch(`${API_BASE}/api/archive-upload`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ ...common, files: [{ name: `${titleLine}.md`, base64: textToBase64Utf8(md) }] }),
          });
        } else if (state.archTab === 'path') {
          const lp = document.getElementById('arch-local-path').value.trim();
          res = await fetch(`${API_BASE}/api/archive-path`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ ...common, localPath: lp }),
          });
        } else {
          const rawFiles = state.droppedFiles || document.getElementById('arch-file-input').files;
          const encoded = [];
          for (const f of Array.from(rawFiles || [])) {
            encoded.push({ name: f.name, base64: await fileToBase64(f) });
          }
          res = await fetch(`${API_BASE}/api/archive-upload`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ ...common, files: encoded }),
          });
        }
        const data = await res.json();
        if (!res.ok || data.error) {
          st.textContent = '提交失败：' + (data.error || res.statusText);
          btn.disabled = false;
          return;
        }
        if (state.archTab === 'flomo' && data.memo) {
          document.getElementById('arch-flomo-text').value = '';
          st.textContent = `已写入随手记（${data.memo.date} · #${data.memo.tag}）`;
        } else {
          const first = (data.items && data.items[0]) || null;
          const tagPart = first && first.tags && first.tags.length ? ' · ' + first.tags.map(t => '#' + t).join(' ') : '';
          const badge = first ? ` → ${first.destDir} · ${first.depth} · ${first.type}${tagPart}` : '';
          st.textContent = `已归档 ${(data.archived || []).length} 篇${badge}`;
        }
        updateSyncBtnState(data.syncStatus);
        setTimeout(() => location.replace(location.pathname), 320);
      } catch (err) {
        st.textContent = '请求异常：' + err.message;
        btn.disabled = false;
      }
    }

    /* ================= FULL MARKDOWN & SIGNAL READER DRAWER ================= */
    function attachSandboxDocs(bodies) {
      if (!bodies || !bodies.docs) return;
      loadSandboxList('kb-sandbox-notes-v1').forEach(sn => {
        if (sn && sn.id && sn._bodyHtml && !bodies.docs[sn.id]) {
          bodies.docs[sn.id] = {
            title: sn.title,
            crumb: `${sn.domain} / 浏览器沙盒试写`,
            crumb_en: `${TAG_BY_ID.get(sn.rootTid)?.name_en || sn.domain} / Browser Sandbox`,
            github_url: '',
            chars: sn.chars || 0,
            toc: [],
            html: sn._bodyHtml,
          };
        }
      });
    }

    function withBodies(fn) {
      if (window.ATLAS_BODIES) { attachSandboxDocs(window.ATLAS_BODIES); return fn(window.ATLAS_BODIES); }
      let tries = 0;
      const timer = setInterval(() => {
        if (window.ATLAS_BODIES || ++tries > 60) {
          clearInterval(timer);
          if (!window.ATLAS_BODIES) {
            console.error('ATLAS_BODIES failed to load within timeout');
            return;
          }
          attachSandboxDocs(window.ATLAS_BODIES);
          fn(window.ATLAS_BODIES);
        }
      }, 60);
    }

    function openDoc(docId) { openItem(docId, [docId]); }

    function openItem(id, navList) {
      hideHoverPop();
      state.curDocId = id;
      state.navIds = Array.isArray(navList) && navList.length ? navList : [id];

      document.getElementById('drawer').classList.add('open');
      document.getElementById('backdrop').classList.add('open');
      document.body.style.overflow = 'hidden';

      const idx = state.navIds.indexOf(id);
      document.getElementById('rd-prev').disabled = idx <= 0;
      document.getElementById('rd-next').disabled = idx < 0 || idx >= state.navIds.length - 1;
      document.getElementById('rd-content').innerHTML = `<div style="padding:24px 0;color:var(--muted);">${isEn() ? 'Loading entry…' : '加载全文中…'}</div>`;

      withBodies(BD => {
        const en = isEn();
        const doc = BD.docs[id];
        const sig = BD.signals[id];
        const it = ITEM_MAP.get(id);
        const tocEl = document.getElementById('rd-toc');
        const bodyBox = document.getElementById('drawer-body');
        const editBtn = document.getElementById('rd-edit');

        if (doc) {
          document.getElementById('rd-crumb').textContent = tDocCrumb(doc);
          const gh = document.getElementById('rd-gh');
          if (doc.github_url) {
            gh.classList.remove('hidden');
            gh.href = doc.github_url;
            gh.textContent = en ? 'GitHub Source ↗' : 'GitHub 原文 ↗';
          } else {
            gh.classList.add('hidden');
          }
          if (doc.edit_url) {
            editBtn.classList.remove('hidden');
            editBtn.href = doc.edit_url;
          } else {
            editBtn.classList.add('hidden');
          }

          const tagPills = it ? (it.tag_ids || []).map(tid => {
            const lbl = tTag(tid);
            return lbl ? `<span class="pill">${esc(lbl)}</span>` : '';
          }).join(' ') : '';

          const countStr = (en && doc.words_en)
            ? `${doc.words_en.toLocaleString()} words`
            : `${(doc.chars || 0).toLocaleString()} ${en ? 'chars' : '字'}`;

          document.getElementById('rd-head').innerHTML = `
            <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:var(--fs-xs);color:var(--muted);margin-bottom:8px;">
              ${it ? `<span class="pill pill-p">${en ? 'Personal' : '个人'} · ${esc(it.depth)}</span>` : `<span class="pill pill-p">${en ? 'Curated' : '个人维护'}</span>`}
              ${it?.date ? `<span>${esc(it.date)}</span>` : ''}
              <span>${countStr}</span>
              ${it?.activity ? `<span>${en ? 'Act' : '活跃'} ${it.activity}</span>` : ''}
              ${tagPills}
            </div>
            <h1 class="rd-title">${esc(tDocTitle(doc, it))}</h1>
          `;

          const activeToc = tDocToc(doc);
          if (activeToc && activeToc.length >= 2) {
            bodyBox.classList.add('has-toc');
            tocEl.classList.remove('hidden');
            tocEl.innerHTML = `<div style="font-size:var(--fs-xs);font-weight:600;color:var(--ink);margin-bottom:8px;">${en ? 'Contents' : '目录'}</div>` +
              activeToc.map(t => `<a class="toc-a toc-${t.level}" href="#${esc(t.id)}" onclick="event.preventDefault();document.getElementById('${esc(t.id)}')?.scrollIntoView({behavior:'smooth'});">${esc(t.text)}</a>`).join('');
          } else {
            bodyBox.classList.remove('has-toc');
            tocEl.classList.add('hidden');
          }

          const contentEl = document.getElementById('rd-content');
          contentEl.innerHTML = tDocHtml(doc);
          bodyBox.scrollTop = 0;

          contentEl.querySelectorAll('a.internal-note-link').forEach(a => {
            a.addEventListener('click', e => {
              e.preventDefault();
              const tid = a.getAttribute('data-doc-id');
              if (tid) openItem(tid, state.navIds);
            });
          });

          contentEl.querySelectorAll('.code-wrap').forEach(wrap => {
            const pre = wrap.querySelector('pre');
            if (!pre) return;
            let bar = wrap.querySelector('.code-lang');
            if (!bar) {
              bar = document.createElement('div');
              bar.className = 'code-lang';
              bar.innerHTML = '<span>snippet</span>';
              wrap.insertBefore(bar, pre);
            } else if (!bar.querySelector('span')) {
              bar.innerHTML = `<span>${esc(bar.textContent)}</span>`;
            }
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'copy-code-btn';
            btn.textContent = en ? 'Copy' : '复制';
            btn.addEventListener('click', async () => {
              try {
                await navigator.clipboard.writeText(pre.innerText);
                btn.textContent = en ? 'Copied ✓' : '已复制 ✓';
                setTimeout(() => { btn.textContent = en ? 'Copy' : '复制'; }, 1600);
              } catch (_) {
                btn.textContent = en ? 'Failed' : '复制失败';
              }
            });
            bar.appendChild(btn);
          });

          contentEl.querySelectorAll('img').forEach(img => {
            img.addEventListener('click', () => {
              document.getElementById('lightbox-img').src = img.src;
              document.getElementById('lightbox').classList.add('open');
            });
          });

          const mermaids = contentEl.querySelectorAll('.mermaid');
          if (mermaids.length && window.mermaid) {
            const dark = document.documentElement.getAttribute('data-theme') === 'dark';
            window.mermaid.initialize({ startOnLoad: false, theme: dark ? 'dark' : 'neutral', securityLevel: 'loose' });
            window.mermaid.run({ nodes: mermaids }).catch(err => console.warn('Mermaid render warning:', err));
          }
          return;
        }

        if (sig && it) {
          editBtn.classList.add('hidden');
          bodyBox.classList.remove('has-toc');
          tocEl.classList.add('hidden');
          document.getElementById('rd-crumb').textContent = `${en ? 'Signal' : '采集'} · ${tChannel(it)}`;
          const gh = document.getElementById('rd-gh');
          if (sig.url || sig.archive_url) {
            gh.classList.remove('hidden');
            gh.href = sig.url || sig.archive_url;
            gh.textContent = en ? 'Original Source ↗' : '原始来源 ↗';
          } else {
            gh.classList.add('hidden');
          }

          const tagPills = (it.tag_ids || []).map(tid => {
            const lbl = tTag(tid);
            return lbl ? `<span class="pill">${esc(lbl)}</span>` : '';
          }).join(' ');

          document.getElementById('rd-head').innerHTML = `
            <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:var(--fs-xs);color:var(--muted);margin-bottom:8px;">
              <span class="pill">${en ? 'Signal' : '采集'} · ${esc(tChannel(it))}</span>
              <span>${esc(it.date || '')}</span>
              ${tagPills}
            </div>
            <h1 class="rd-title">${esc(tTitle(it))}</h1>
          `;

          const evList = (en && sig.evidences_en && sig.evidences_en.length) ? sig.evidences_en : (sig.evidences || []);
          const evHtml = evList.map(e => {
            const lbl = tTag(e.tag_id) || e.tag_id;
            return `<div class="md-alert">
              <div class="md-alert-title">${esc(lbl)}</div>
              ${e.quote ? `<blockquote><p>${esc(e.quote)}</p></blockquote>` : ''}
              <div style="font-size:var(--fs-sm);margin-top:6px;">${esc(e.reason)}</div>
            </div>`;
          }).join('');

          document.getElementById('rd-content').innerHTML = `
            ${evHtml || `<p>${en ? 'No highlight excerpt attached.' : '无原文摘录。'}</p>`}
            <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:18px;">
              ${sig.url ? `<a class="btn-primary" href="${esc(sig.url)}" target="_blank" rel="noopener">${en ? 'Open Source ↗' : '原始链接 ↗'}</a>` : ''}
              ${sig.archive_url ? `<a class="btn-quiet" href="${esc(sig.archive_url)}" target="_blank" rel="noopener">${en ? 'Snapshot ↗' : '归档快照 ↗'}</a>` : ''}
            </div>
          `;
          bodyBox.scrollTop = 0;
        }
      });
    }

    function stepReader(d) {
      const i = state.navIds.indexOf(state.curDocId);
      if (i >= 0 && state.navIds[i + d]) openItem(state.navIds[i + d], state.navIds);
    }
    function toggleFull() {
      state.full = !state.full;
      document.getElementById('drawer').classList.toggle('fullscreen', state.full);
    }
    function closeReader() {
      document.getElementById('drawer').classList.remove('open');
      document.getElementById('backdrop').classList.remove('open');
      document.body.style.overflow = '';
    }
    function toggleTheme() {
      const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('werden-theme', next);
          }

    // 1:1 True-Pixel Responsive Redraw on Container/Window Width Change (zero font scaling drift!)
    let resizeTimer = null;
    let lastMainW = 0;
    let lastWinH = window.innerHeight;
    function scheduleChartReflow(force = false) {
      const mainEl = document.querySelector('.main-wrap');
      const curW = mainEl ? mainEl.clientWidth : window.innerWidth;
      const curH = window.innerHeight;
      if (!force && Math.abs(curW - lastMainW) <= 3 && Math.abs(curH - lastWinH) <= 6) return;
      lastMainW = curW;
      lastWinH = curH;
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(() => {
        if (state.view !== 'timeline') return;
        if (state.drillRoot) renderDrillView();
        else {
          if (window.innerWidth > 768) renderDesktopC01();
          else renderMobileM01();
        }
      }, 80);
    }
    window.addEventListener('resize', () => scheduleChartReflow(false));
    if (window.ResizeObserver) {
      const mainEl = document.querySelector('.main-wrap');
      if (mainEl) {
        lastMainW = mainEl.clientWidth;
        const ro = new ResizeObserver(() => scheduleChartReflow(false));
        ro.observe(mainEl);
      }
    }

    document.addEventListener('keydown', e => {
      if (e.key === 'Escape') {
        if (document.getElementById('lightbox').classList.contains('open')) return document.getElementById('lightbox').classList.remove('open');
        if (!document.getElementById('archive-modal').classList.contains('hidden')) return closeArchiveModal();
        if (document.getElementById('drawer').classList.contains('open')) return closeReader();
        if (state.view === 'timeline' && state.drillRoot) return closeDrill();
      }
      if (e.key === '/' && !['INPUT', 'TEXTAREA'].includes(document.activeElement?.tagName)) {
        if (state.view === 'library') {
          e.preventDefault();
          (window.innerWidth <= 768 ? document.getElementById('lib-q-m') : document.getElementById('lib-q'))?.focus();
        }
      }
      if (document.getElementById('drawer').classList.contains('open')) {
        if (e.key === 'ArrowLeft') stepReader(-1);
        if (e.key === 'ArrowRight') stepReader(1);
      }
    });

    const flomoTa = document.getElementById('arch-flomo-text');
    const ownerInp = document.getElementById('owner-name-input');
    if (ownerInp) {
      ownerInp.addEventListener('keydown', e => {
        if (e.key === 'Enter') { e.preventDefault(); commitPersonalName(false); }
        if (e.key === 'Escape') { e.preventDefault(); commitPersonalName(true); }
      });
      ownerInp.addEventListener('blur', () => commitPersonalName(false));
    }
    if (flomoTa) {
      flomoTa.addEventListener('keydown', e => {
        if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') {
          e.preventDefault();
          submitArchive();
        }
      });
    }

    const dz = document.getElementById('arch-dropzone');
    if (dz) {
      dz.addEventListener('dragover', e => { e.preventDefault(); dz.style.borderColor = 'var(--blue)'; });
      dz.addEventListener('dragleave', () => { dz.style.borderColor = ''; });
      dz.addEventListener('drop', e => {
        e.preventDefault();
        dz.style.borderColor = '';
        if (e.dataTransfer?.files?.length) updateUploadLabel(e.dataTransfer.files);
      });
    }

    (async function init() {
      const t = localStorage.getItem('werden-theme') || localStorage.getItem('atlas-theme');
      if (t) document.documentElement.setAttribute('data-theme', t);
      applyStaticLang();
      updateBrowserTabTitle();
      renderHeaderMeta();
      renderTimelineView();
      await probeDesktopApi();
      const params = new URLSearchParams(location.search);
      if (params.get('archive') === '1' || location.hash === '#archive') {
        openArchiveModal();
      }
    })();
  </script>
</body>
</html>
"""
