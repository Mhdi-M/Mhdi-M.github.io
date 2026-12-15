/* Shared behaviour: header, menu, page transitions, reveals, lightbox, filters, and the three canvas animations. */
{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* header state + mobile menu */
const top = document.querySelector('.top');
const onScroll = () => top && top.classList.toggle('scrolled', scrollY > 24);
addEventListener('scroll', onScroll, {passive:true}); onScroll();
const menu = document.querySelector('.menu'), nav = document.querySelector('.nav');
if (menu) menu.addEventListener('click', () => {
  const o = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', o);
});

/* page transitions: browsers without cross-document view transitions get a short fade-out */
const hasVT = 'onpagereveal' in window;
if (!hasVT && !reduce) document.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || a.target) return;
  const u = new URL(a.href, location.href);
  if (u.origin !== location.origin || u.pathname === location.pathname || !/\.html$|\/$/.test(u.pathname)) return;
  e.preventDefault(); document.body.classList.add('leaving'); setTimeout(() => location.href = a.href, 230);
});
addEventListener('pageshow', () => document.body.classList.remove('leaving'));

/* scroll reveals */
const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), {rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.reveal').forEach((el, i) => { el.style.transitionDelay = (el.dataset.d || 0) + 'ms'; io.observe(el); });

/* lightbox */
const lb = document.querySelector('dialog.lb');
if (lb) {
  const img = lb.querySelector('img'), cap = lb.querySelector('p');
  document.querySelectorAll('.gal button').forEach(b => b.addEventListener('click', () => {
    const i = b.querySelector('img'); img.src = i.src; img.alt = i.alt; cap.textContent = i.alt; lb.showModal();
  }));
  document.querySelectorAll('[data-lb]').forEach(b => b.addEventListener('click', () => {
    img.src = b.dataset.lb; img.alt = b.dataset.cap || ''; cap.textContent = b.dataset.cap || ''; lb.showModal();
  }));
  lb.addEventListener('click', e => { if (e.target === lb || e.target.closest('.x')) lb.close(); });
}

/* colour theme */
const themeBtn = document.querySelector('.theme');
const rootEl = document.documentElement;
function applyTheme(t, persist){
  rootEl.dataset.theme = t;
  if (persist) { try { localStorage.setItem('theme', t); } catch (e) {} }
  if (themeBtn) themeBtn.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
}
if (themeBtn) {
  applyTheme(rootEl.dataset.theme === 'dark' ? 'dark' : 'light', false);
  themeBtn.addEventListener('click', () => applyTheme(rootEl.dataset.theme === 'dark' ? 'light' : 'dark', true));
}

/* project filters */
const fb = document.querySelector('.filters');
if (fb) fb.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  fb.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const f = b.dataset.f;
  document.querySelectorAll('[data-cat]').forEach(c => {
    const show = f === 'all' || c.dataset.cat.split(' ').includes(f);
    c.hidden = !show; if (show) { c.classList.remove('in'); requestAnimationFrame(() => c.classList.add('in')); }
  });
});

/* helpers for canvases */
function setup(cv, draw) {
  const ctx = cv.getContext('2d'); let W = 0, H = 0, raf = 0, vis = true, t0 = performance.now();
  const size = () => { const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
  const ro = new ResizeObserver(() => { size(); if (reduce) draw(ctx, W, H, 6); }); ro.observe(cv);
  const vo = new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis && !reduce) loop(); }); vo.observe(cv);
  function loop() { cancelAnimationFrame(raf); const f = now => { if (!vis) return; draw(ctx, W, H, (now - t0) / 1000); raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); }
  size(); if (reduce) draw(ctx, W, H, 6);
}
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(2 * Math.PI * rnd());

/* 1. Home: live Kalman filter on a streaming signal, with a ±2σ band */
const kf = document.getElementById('kf-live');
if (kf) {
  const N = 160, R = 0.18 ** 2, Q = 0.00012; const pts = [];
  let x = [0, 0], P = [[0.05, 0], [0, 0.01]], k = 0;
  const truth = i => Math.sin(i * 0.045) * 0.55 + Math.sin(i * 0.013 + 1) * 0.35 + Math.sin(i * 0.11) * 0.06;
  function step() {
    const z = truth(k) + gauss() * 0.18;
    x = [x[0] + x[1], x[1]];
    P = [[P[0][0] + P[1][0] + P[0][1] + P[1][1] + Q, P[0][1] + P[1][1]], [P[1][0] + P[1][1], P[1][1] + Q]];
    const S = P[0][0] + R, K = [P[0][0] / S, P[1][0] / S], y = z - x[0];
    x = [x[0] + K[0] * y, x[1] + K[1] * y];
    P = [[(1 - K[0]) * P[0][0], (1 - K[0]) * P[0][1]], [P[1][0] - K[1] * P[0][0], P[1][1] - K[1] * P[0][1]]];
    pts.push({z, e: x[0], s: Math.sqrt(P[0][0]), t: truth(k)}); if (pts.length > N) pts.shift(); k++;
  }
  for (let i = 0; i < N; i++) step();
  let acc = 0, last = 0;
  setup(kf, (c, W, H, t) => {
    acc += Math.min(.1, t - last) * 22; last = t; while (acc > 1) { step(); acc--; }
    const X = i => 20 + (i + (1 - acc)) * (W - 40) / (N - 1) - (W - 40) / (N - 1), Y = v => H * .48 - v * H * .34;
    c.clearRect(0, 0, W, H);
    c.strokeStyle = 'rgba(255,255,255,.07)'; c.lineWidth = 1;
    for (let g = 1; g < 6; g++) { c.beginPath(); c.moveTo(0, g * H / 6); c.lineTo(W, g * H / 6); c.stroke(); }
    c.beginPath(); pts.forEach((p, i) => c.lineTo(X(i), Y(p.e + 2 * p.s * 1.4)));
    for (let i = pts.length - 1; i >= 0; i--) c.lineTo(X(i), Y(pts[i].e - 2 * pts[i].s * 1.4));
    c.fillStyle = 'rgba(255,134,163,.16)'; c.fill();
    pts.forEach((p, i) => { const a = Math.min(1, i / 20); c.fillStyle = `rgba(142,197,255,${.75 * a})`; c.beginPath(); c.arc(X(i), Y(p.z), 2.6, 0, 7); c.fill(); });
    c.beginPath(); pts.forEach((p, i) => c.lineTo(X(i), Y(p.e)));
    c.strokeStyle = '#fff'; c.lineWidth = 2.6; c.lineJoin = 'round'; c.shadowColor = 'rgba(255,134,163,.9)'; c.shadowBlur = 12; c.stroke(); c.shadowBlur = 0;
    const p = pts[pts.length - 1], px = X(pts.length - 1), py = Y(p.e);
    c.fillStyle = '#ff86a3'; c.beginPath(); c.arc(px, py, 5, 0, 7); c.fill();
    c.strokeStyle = 'rgba(255,134,163,.5)'; c.beginPath(); c.arc(px, py, 9 + (t * 8 % 10), 0, 7); c.stroke();
  });
}

/* 2. Research: a robot drives a floor plan, LiDAR rays hit walls, and it records BLE signal strength */
const ld = document.getElementById('lidar');
if (ld) {
  const walls = [[.04,.06,.96,.06],[.96,.06,.96,.94],[.96,.94,.04,.94],[.04,.94,.04,.06],[.38,.06,.38,.42],[.38,.6,.38,.94],[.62,.36,.96,.36],[.62,.36,.62,.66],[.7,.94,.7,.72]];
  const beacons = [[.12,.14],[.88,.14],[.5,.5],[.12,.86],[.86,.84]];
  const path = [[.18,.78],[.18,.24],[.3,.2],[.5,.24],[.52,.5],[.5,.78],[.8,.8],[.84,.52],[.8,.22],[.5,.16],[.3,.5],[.18,.78]];
  const L = []; let tot = 0; for (let i = 1; i < path.length; i++) { const d = Math.hypot(path[i][0]-path[i-1][0], path[i][1]-path[i-1][1]); L.push(d); tot += d; }
  const pos = s => { s = s % tot; for (let i = 0; i < L.length; i++) { if (s <= L[i]) { const f = s / L[i], a = path[i], b = path[i+1]; return [a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f, Math.atan2(b[1]-a[1], b[0]-a[0])]; } s -= L[i]; } return path[0].concat(0); };
  const trail = []; let lastDrop = -1;
  function ray(x, y, a, W, H) {
    let best = 2; const dx = Math.cos(a), dy = Math.sin(a);
    for (const w of walls) { const x1 = w[0]*W, y1 = w[1]*H, x2 = w[2]*W, y2 = w[3]*H;
      const den = dx*(y2-y1) - dy*(x2-x1); if (Math.abs(den) < 1e-9) continue;
      const t = ((x1-x)*(y2-y1) - (y1-y)*(x2-x1)) / den, u = ((x1-x)*dy - (y1-y)*dx) / den;
      if (t > 0 && u >= 0 && u <= 1 && t < best*W) best = t / W; }
    return best * W;
  }
  setup(ld, (c, W, H, t) => {
    c.clearRect(0, 0, W, H);
    const s = t * .085, [rx, ry, ra] = pos(s), X = rx*W, Y = ry*H;
    const drop = Math.floor(s / .035); if (drop !== lastDrop) { lastDrop = drop;
      let rssi = 0; beacons.forEach(b => rssi += 1 / (1 + 40 * ((b[0]-rx)**2 + (b[1]-ry)**2))); trail.push([rx, ry, Math.min(1, rssi)]); if (trail.length > 140) trail.shift(); }
    trail.forEach(([a, b, v], i) => { c.fillStyle = `hsla(${200 - v*200},90%,${60 + v*10}%,${.25 + .6*i/trail.length})`; c.beginPath(); c.arc(a*W, b*H, 4.5, 0, 7); c.fill(); });
    beacons.forEach(([a, b], i) => { const ph = (t * .7 + i * .37) % 1;
      c.strokeStyle = `rgba(142,197,255,${.55*(1-ph)})`; c.lineWidth = 1.5; c.beginPath(); c.arc(a*W, b*H, 6 + ph*46, 0, 7); c.stroke();
      c.fillStyle = '#8ec5ff'; c.beginPath(); c.arc(a*W, b*H, 4.5, 0, 7); c.fill(); });
    c.lineWidth = 1;
    for (let k = 0; k < 72; k++) { const a = ra + k * Math.PI * 2 / 72 + t * .6, d = ray(X, Y, a, W, H);
      c.strokeStyle = 'rgba(255,134,163,.13)'; c.beginPath(); c.moveTo(X, Y); c.lineTo(X + Math.cos(a)*d, Y + Math.sin(a)*d); c.stroke();
      c.fillStyle = 'rgba(255,170,190,.95)'; c.fillRect(X + Math.cos(a)*d - 1.5, Y + Math.sin(a)*d - 1.5, 3, 3); }
    c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 2.5; c.lineCap = 'round';
    walls.forEach(w => { c.beginPath(); c.moveTo(w[0]*W, w[1]*H); c.lineTo(w[2]*W, w[3]*H); c.stroke(); });
    c.save(); c.translate(X, Y); c.rotate(ra);
    c.fillStyle = '#2a1520'; c.strokeStyle = '#fff'; c.lineWidth = 2; c.beginPath(); c.roundRect(-13, -10, 26, 20, 6); c.fill(); c.stroke();
    c.fillStyle = '#ff86a3'; c.beginPath(); c.arc(0, 0, 4.5, 0, 7); c.fill(); c.fillStyle = '#fff'; c.fillRect(9, -3, 4, 6); c.restore();
  });
}

/* 3. Projects: step responses settling as a PID controller is tuned */
const pid = document.getElementById('pid');
if (pid) {
  const sim = (kp, ki, kd) => { let y = 0, v = 0, I = 0, e0 = 1; const out = [];
    for (let i = 0; i < 400; i++) { const e = 1 - y; I += e * .02; const u = kp*e + ki*I + kd*(e - e0)/.02; e0 = e;
      const a = (u - 1.2*v - 2*y) / 1; v += a*.02; y += v*.02; out.push(y); } return out; };
  const sets = [[14, 2, .2], [9, 4, .9], [6, 5, 1.6], [4.5, 5.5, 2.4]].map(g => sim(...g));
  setup(pid, (c, W, H, t) => {
    c.clearRect(0, 0, W, H);
    const X = i => 30 + i * (W - 60) / 399, Y = v => H - 40 - v * (H - 90) * .62;
    c.strokeStyle = 'rgba(255,255,255,.07)'; for (let g = 0; g < 6; g++) { c.beginPath(); c.moveTo(0, g*H/6); c.lineTo(W, g*H/6); c.stroke(); }
    c.setLineDash([6, 6]); c.strokeStyle = 'rgba(255,255,255,.45)'; c.beginPath(); c.moveTo(X(0), Y(1)); c.lineTo(X(399), Y(1)); c.stroke(); c.setLineDash([]);
    c.fillStyle = 'rgba(255,255,255,.6)'; c.font = '600 12px Schibsted Grotesk, sans-serif'; c.fillText('setpoint', X(399) - 52, Y(1) - 8);
    const cyc = 4.2, k = Math.floor(t / cyc) % sets.length, f = Math.min(1, (t % cyc) / 2.6);
    sets.forEach((s, j) => { if (j > k) return; const n = j === k ? Math.floor(f * 399) : 399;
      c.beginPath(); for (let i = 0; i <= n; i++) c.lineTo(X(i), Y(s[i]));
      const last = j === sets.length - 1;
      c.strokeStyle = j === k ? (last ? '#fff' : '#ff86a3') : `rgba(255,134,163,${.12 + .1*j})`; c.lineWidth = j === k ? 2.8 : 1.6; c.stroke();
      if (j === k) { c.fillStyle = '#fff'; c.beginPath(); c.arc(X(n), Y(s[n]), 4.5, 0, 7); c.fill(); } });
    c.fillStyle = 'rgba(255,255,255,.75)'; c.font = '600 13px Schibsted Grotesk, sans-serif';
    c.fillText(['Aggressive gains: overshoot','Adding derivative action','Less overshoot, faster settling','Tuned: smooth and on target'][k], 30, 30);
  });
}

const y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
}
