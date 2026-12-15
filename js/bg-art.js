/* Background art — a fixed canvas behind the page.
   Motifs come from the work on the site: a Kalman-filter trail (noisy dots and a
   smoothed estimate), control-loop rings, a BLE node constellation, and
   closed-loop response curves. Motion is continuous; scrolling shifts and
   re-scales the composition; every page has its own mix, blended in over a
   moment on arrival so the background changes as you move through the site.
   The steady dark bands (hero at the top, dark sections, the contact footer) are
   painted by this same canvas in the dark palette on the same geometry, so the
   art carries on behind them as a deeper layer. */
(function () {
  'use strict';
  var cv = document.getElementById('bg-art');
  if (!cv) return;
  var ctx = cv.getContext('2d', { alpha: false });
  var root = document.documentElement;
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---- per page mix: how much of each motif ---- */
  var MIXES = {
    index:        { trail: 1.00, rings: 0.90, nodes: 0.50, curves: 0.80 },
    about:        { trail: 0.45, rings: 1.00, nodes: 0.70, curves: 0.85 },
    research:     { trail: 0.60, rings: 0.50, nodes: 1.00, curves: 0.55 },
    projects:     { trail: 0.80, rings: 0.60, nodes: 0.80, curves: 1.00 },
    experience:   { trail: 0.35, rings: 0.90, nodes: 0.55, curves: 1.00 },
    competitions: { trail: 0.25, rings: 1.00, nodes: 0.85, curves: 0.60 }
  };
  var pageKey = document.body.getAttribute('data-page') || 'index';
  var baseKey = pageKey.indexOf('projects-') === 0 ? 'projects' : pageKey;
  var targetMix = MIXES[baseKey] || MIXES.projects;

  /* ---- seed from the page name so each page draws its own constellation ---- */
  function hash(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  var seed = hash(pageKey);
  function rnd(i) {
    var x = Math.sin(seed * 0.00011 + i * 12.9898 + 4.1414) * 43758.5453;
    return x - Math.floor(x);
  }

  /* ---- palettes, kept in step with the light / dark theme ---- */
  var pal = null, bandPal = null;
  function readPalette() {
    var cs = getComputedStyle(root);
    function v(n) { return cs.getPropertyValue(n).trim(); }
    var dark = root.getAttribute('data-theme') === 'dark';
    var night = v('--night') || '#130a10';
    pal = {
      dark: dark,
      bg: v('--porcelain') || (dark ? '#0e090d' : '#f7f2f4'),
      c1: hex2rgb(dark ? '#ff86a3' : '#8e2443'),   // garnet / rose
      c2: hex2rgb(dark ? '#8ec5ff' : '#4a7fbf'),   // signal blue
      c3: hex2rgb(dark ? '#b0305a' : '#ff86a3'),   // garnet 2 / rose
      a: dark ? 1.15 : 1.45                        // visibility of the art over the veil
    };
    /* dark bands always sit on the night ground with the dark palette */
    bandPal = {
      dark: true,
      bg: night,
      c1: hex2rgb('#ff86a3'),
      c2: hex2rgb('#8ec5ff'),
      c3: hex2rgb('#b0305a'),
      a: dark ? pal.a : 1.05
    };
  }
  function hex2rgb(h) {
    h = h.replace('#', '').trim();
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    return [parseInt(h.slice(0, 2), 16) || 0, parseInt(h.slice(2, 4), 16) || 0, parseInt(h.slice(4, 6), 16) || 0];
  }
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a.toFixed(3) + ')'; }

  /* ---- size ---- */
  var W = 0, H = 0, DPR = 1;
  function resize() {
    DPR = Math.min(window.devicePixelRatio || 1, 1.5);
    W = window.innerWidth; H = window.innerHeight;
    cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR);
    cv.style.width = W + 'px'; cv.style.height = H + 'px';
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  }

  /* ---- time: keep the phase going across page loads ---- */
  var t0 = parseFloat(sessionStorage.getItem('bgT') || '0');
  if (!t0 || isNaN(t0)) { t0 = performance.now(); sessionStorage.setItem('bgT', String(t0)); }
  function secs() { return (performance.now() - t0) / 1000; }

  /* ---- scroll progress, eased ---- */
  var sNow = 0, sTarget = 0;
  function readScroll() {
    var max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    sTarget = Math.min(1, Math.max(0, (window.scrollY || window.pageYOffset || 0) / max));
  }

  /* ---- per page cross-blend: remember the previous mix for a moment ---- */
  var prevMix = null, blend = 1;
  try {
    var pm = JSON.parse(sessionStorage.getItem('bgMix') || 'null');
    if (pm && pm.key !== pageKey) { prevMix = pm.mix; blend = 0; }
  } catch (e) {}
  function mixNow() {
    if (!prevMix || blend >= 1) return targetMix;
    var m = {};
    for (var k in targetMix) m[k] = prevMix[k] + (targetMix[k] - prevMix[k]) * blend;
    return m;
  }

  /* ---- motifs (each takes the palette it draws with) ---- */
  function bloom(t, s, w, p) {
    var big = Math.max(W, H);
    var defs = [
      { x: 0.16, y: 0.20, r: 0.62, c: p.c1, a: 0.11 },
      { x: 0.86, y: 0.74, r: 0.66, c: p.c2, a: 0.09 },
      { x: 0.52, y: 0.46, r: 0.55, c: p.c3, a: 0.10 }
    ];
    for (var i = 0; i < defs.length; i++) {
      var d = defs[i];
      var x = (d.x + Math.sin(t * 0.055 + i * 2.1) * 0.10) * W;
      var y = (d.y + Math.cos(t * 0.045 + i * 1.4) * 0.10 - (s - 0.5) * 0.30) * H;
      var r = d.r * big * (0.92 + 0.08 * Math.sin(t * 0.09 + i));
      var g = ctx.createRadialGradient(x, y, 0, x, y, r);
      g.addColorStop(0, rgba(d.c, d.a * p.a));
      g.addColorStop(1, rgba(d.c, 0));
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);
    }
  }

  function curves(t, s, w, p) {
    ctx.lineWidth = 1.4;
    ctx.setLineDash([]);
    var rows = 3;
    for (var i = 0; i < rows; i++) {
      var base = H * (0.28 + i * 0.20) - (s - 0.5) * H * (0.40 + i * 0.14);
      var amp = H * (0.085 + 0.03 * i);
      var freq = 0.0045 + i * 0.0016;
      ctx.beginPath();
      for (var x = -20; x <= W + 20; x += 16) {
        var y = base
          + Math.sin(x * freq + t * (0.35 + 0.08 * i) + i * 1.7) * amp
          + Math.sin(x * freq * 2.7 + t * 0.22 + i) * amp * 0.28;
        if (x < 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = rgba(i % 2 ? p.c2 : p.c3, (0.20 + 0.05 * i) * w * p.a);
      ctx.stroke();
    }
  }

  function rings(t, s, w, p) {
    var cx = W * (0.74 + Math.sin(t * 0.04) * 0.05);
    var cy = H * (0.44 - (s - 0.5) * 0.55) + Math.cos(t * 0.05) * H * 0.04;
    var unit = Math.min(W, H);
    for (var i = 0; i < 4; i++) {
      var r = unit * (0.26 + i * 0.13) * (1 + 0.05 * Math.sin(t * 0.12 + i));
      var a0 = t * (0.16 + i * 0.05) + i * 1.1;
      var span = 1.1 + i * 0.35;
      ctx.beginPath();
      ctx.arc(cx, cy, r, a0, a0 + span);
      ctx.lineWidth = 1.6 + i * 0.3;
      ctx.setLineDash(i === 1 ? [3, 12] : i === 3 ? [16, 14] : []);
      ctx.strokeStyle = rgba(i % 2 ? p.c1 : p.c2, 0.26 * w * p.a);
      ctx.stroke();
    }
    ctx.setLineDash([]);
  }

  var NODES = 26;
  function nodes(t, s, w, p) {
    var pts = [];
    var drift = -(s - 0.5) * H * 0.45;
    for (var i = 0; i < NODES; i++) {
      var bx = rnd(i * 3 + 1), by = rnd(i * 3 + 2);
      pts.push({
        x: (bx + Math.sin(t * 0.11 + i * 1.3) * 0.035) * W,
        y: (by + Math.cos(t * 0.09 + i * 0.7) * 0.035) * H + drift,
        r: 1.6 + rnd(i * 3 + 3) * 2.0
      });
    }
    ctx.lineWidth = 1;
    ctx.setLineDash([]);
    for (var a = 0; a < NODES; a++) {
      for (var b = a + 1; b < NODES; b++) {
        var dx = pts[a].x - pts[b].x, dy = pts[a].y - pts[b].y;
        var d2 = dx * dx + dy * dy;
        if (d2 < 210 * 210) {
          var k = 1 - Math.sqrt(d2) / 210;
          ctx.beginPath(); ctx.moveTo(pts[a].x, pts[a].y); ctx.lineTo(pts[b].x, pts[b].y);
          ctx.strokeStyle = rgba(p.c2, 0.16 * k * w * p.a);
          ctx.stroke();
        }
      }
    }
    for (var j = 0; j < NODES; j++) {
      ctx.beginPath(); ctx.arc(pts[j].x, pts[j].y, pts[j].r, 0, Math.PI * 2);
      ctx.fillStyle = rgba(p.c1, 0.42 * w * p.a);
      ctx.fill();
    }
  }

  function trail(t, s, w, p) {
    var mid = H * 0.62 - (s - 0.5) * H * 0.75;
    var amp = H * 0.155;
    var span = W * 0.95;
    var x0 = -W * 0.05 + ((t * 12) % (span * 1.6)) - span * 0.3;
    ctx.lineWidth = 2;
    ctx.setLineDash([]);
    ctx.beginPath();
    var first = true;
    for (var i = 0; i <= 48; i++) {
      var f = i / 48, x = x0 + f * span;
      var y = mid + Math.sin(f * 3.2 + t * 0.30) * amp + Math.sin(f * 7.1 - t * 0.17) * amp * 0.22;
      if (first) { ctx.moveTo(x, y); first = false; } else ctx.lineTo(x, y);
    }
    ctx.strokeStyle = rgba(p.c1, 0.34 * w * p.a);
    ctx.stroke();
    /* noisy measurements around the estimate */
    for (var k = 0; k <= 44; k++) {
      var g = k / 44, px = x0 + g * span;
      var py0 = mid + Math.sin(g * 3.2 + t * 0.30) * amp + Math.sin(g * 7.1 - t * 0.17) * amp * 0.22;
      var jit = Math.sin(k * 12.9898 + Math.floor(t * 2.2) * 3.7) * 0.5 + Math.sin(k * 4.1 + t) * 0.5;
      ctx.beginPath(); ctx.arc(px, py0 + jit * amp * 0.34, 2.1, 0, Math.PI * 2);
      ctx.fillStyle = rgba(p.c2, 0.30 * w * p.a);
      ctx.fill();
    }
  }

  function paint(t, s, m, p) {
    bloom(t, s, 1, p);
    if (m.curves > 0.02) curves(t, s, m.curves, p);
    if (m.rings > 0.02) rings(t, s, m.rings, p);
    if (m.nodes > 0.02) nodes(t, s, m.nodes, p);
    if (m.trail > 0.02) trail(t, s, m.trail, p);
  }

  /* ---- steady dark bands: hero at the top, dark sections, the contact footer ----
     With html.has-art their CSS background is left to this canvas: same motifs on
     the same geometry, in the dark palette, so the art runs on underneath them. */
  var bands = [];
  function findBands() {
    bands = Array.prototype.slice.call(document.querySelectorAll('.hero, .sec.dark, .foot'));
  }
  function paintBands(t, s, m) {
    if (!bandPal) return;
    for (var i = 0; i < bands.length; i++) {
      var r = bands[i].getBoundingClientRect();
      if (r.bottom <= 0 || r.top >= H || r.width <= 0) continue;
      ctx.save();
      ctx.beginPath();
      ctx.rect(r.left, r.top, r.width, r.height);
      ctx.clip();
      ctx.fillStyle = bandPal.bg;
      ctx.fillRect(r.left, r.top, r.width, r.height);
      paint(t, s, m, bandPal);
      ctx.restore();
    }
  }

  /* ---- frame ---- */
  function draw(t) {
    if (!pal || !W) return;
    var s = sNow;
    var m = mixNow();
    ctx.fillStyle = pal.bg;
    ctx.fillRect(0, 0, W, H);
    paint(t, s, m, pal);
    if (bands.length) paintBands(t, s, m);
  }

  var last = 0, rafId = 0, running = false;
  function loop(ts) {
    if (!running) return;
    if (ts - last > 30) {                 // ~30 fps is plenty for slow art
      last = ts;
      sNow += (sTarget - sNow) * 0.07;
      if (blend < 1) blend = Math.min(1, blend + 0.022);
      draw(secs());
    }
    rafId = requestAnimationFrame(loop);
  }
  function start() {
    if (reduced.matches) { draw(secs()); return; }   // static frame, no motion
    if (running) return;
    running = true;
    rafId = requestAnimationFrame(loop);
  }
  function stop() { running = false; cancelAnimationFrame(rafId); }

  /* ---- wiring ---- */
  function rememberMix() {
    try {
      sessionStorage.setItem('bgMix', JSON.stringify({ key: pageKey, mix: targetMix }));
      sessionStorage.setItem('bgT', String(t0));
    } catch (e) {}
  }
  window.addEventListener('scroll', function () { readScroll(); if (reduced.matches) draw(secs()); }, { passive: true });
  window.addEventListener('resize', function () { resize(); if (reduced.matches) draw(secs()); });
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  window.addEventListener('pagehide', rememberMix);
  if (reduced.addEventListener) reduced.addEventListener('change', function () { stop(); start(); });
  if (window.MutationObserver) {
    new MutationObserver(function () { readPalette(); draw(secs()); })
      .observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  }

  readPalette();
  findBands();
  resize();
  readScroll();
  sNow = sTarget;
  root.classList.add('has-art');     // CSS hands the dark bands over to the canvas
  start();
})();
