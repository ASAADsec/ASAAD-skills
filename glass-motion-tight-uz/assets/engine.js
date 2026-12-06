/* glass-motion engine
 * Springs, speaker-card layouts (A/B/C/D) framed from the face track, push-ins that soften
 * jump cuts, typed text and counters that survive seeking, word-by-word captions, and the
 * render/check hooks used by scripts/check.mjs and scripts/render.mjs.
 *
 * inject.mjs writes window.REEL = { FACE, SEGS, PHRASES, PLAN, ICONS, NFRAMES, FPS, FRAME_PAD, OPT }
 * before this file, and calls finalize() after the reel's beats script.
 * Beats scripts use: tl, $, spring, sp, SMOOTH, SNAPPY, MORPH, BOUNCY, EXIT, hide, blurIn, press,
 * typeInto, counter, LAY, DUR, CARD (card rects), CAPTION (caption slot tops).
 */
const REEL = window.REEL;
const OPT = REEL.OPT || {};
const FPS = REEL.FPS || 30, NFRAMES = REEL.NFRAMES, DUR = NFRAMES / FPS;
document.querySelectorAll('[data-i]').forEach(e => { e.innerHTML = REEL.ICONS[e.dataset.i] || ''; });

/* ---------------- springs (SwiftUI-style; damping 1 = no bounce) ---------------- */
function spring(response = 0.5, damping = 1, duration = response * 1.6) {
  const w = 2 * Math.PI / response, z = damping;
  const wd = w * Math.sqrt(Math.max(1e-6, 1 - z * z));
  return t => {
    if (t >= 1) return 1;
    const T = t * duration;
    if (z >= 1) return 1 - Math.exp(-w * T) * (1 + w * T);
    return 1 - Math.exp(-z * w * T) * (Math.cos(wd * T) + (z * w / wd) * Math.sin(wd * T));
  };
}
const sp = (r, d) => ({ ease: spring(r, d), duration: r * 1.6 });
const SMOOTH = sp(0.5, 1.0), SNAPPY = sp(0.35, 0.85), MORPH = sp(0.55, 0.92), BOUNCY = sp(0.5, 0.62);
const EXIT = { duration: 0.22, ease: 'power2.in' };
const $ = id => document.getElementById(id);
const tl = gsap.timeline({ paused: true });

/* ---------------- face geometry ---------------- */
const FACE = REEL.FACE, SW = FACE.W, SH = FACE.H;
const med = a => { const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; };
const BOXES = FACE.samples.filter(s => s.box).map(s => s.box);
const SAFE = [0, 1, 2, 3].map(i => med(BOXES.map(b => b[i])));          // median safe box [x,y,w,h]
const UNION_BOTTOM = Math.max(...BOXES.map(b => b[1] + b[3]));
const FC = [SAFE[0] + SAFE[2] / 2, SAFE[1] + 1.1 * (SAFE[3] / 2.05)];   // face centre (source px)

/* ---------------- speaker card layouts ---------------- */
const CARD = Object.assign({
  A: { x: 48, y: 880, w: 984, h: 992, r: 66 },     // bottom card, UI above
  C: { x: 48, y: 120, w: 984, h: 992, r: 66 },     // top card, UI below
  D: { x: 48, y: 120, w: 360, h: 480, r: 48 },     // speaker bubble, UI everywhere else
  B: { x: 0, y: 0, w: 1080, h: 1920, r: 0 },       // full screen, small UI on the chest
}, OPT.CARD || {});
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
function frame(c, k) {
  const cover = Math.max(c.w / SW, c.h / SH);
  let s = cover;
  if (k === 'D') s = Math.min(1, Math.max(cover, Math.min((c.h - 96) / SAFE[3], (c.w - 80) / SAFE[2])));
  const m = clamp((c.h - SAFE[3] * s) / 2, 20, 50);
  const ox = clamp(c.w / 2 - (SAFE[0] + SAFE[2] / 2) * s, c.w - SW * s, 0);
  const oy = k === 'B' ? clamp((c.h - SH * s) / 2, c.h - SH * s, 0) : clamp(m - SAFE[1] * s, c.h - SH * s, 0);
  return { ...c, s, ox, oy, sh: k === 'B' ? 0 : 1, gb: k === 'B' ? 1 : 0 };
}
const LAY = {}; ['A', 'B', 'C', 'D'].forEach(k => { LAY[k] = frame(CARD[k], k); });
const PLAN = REEL.PLAN;
const L = { ...LAY[PLAN[0][1]] };
PLAN.slice(1).forEach(([t, k]) => tl.to(L, { ...LAY[k], ...MORPH }, t));
const layoutAt = t => { let k = PLAN[0][1]; PLAN.forEach(([s, n]) => { if (t >= s) k = n; }); return k; };

/* caption slot tops per layout (override with OPT.CAPTION) */
const CAPTION = Object.assign({
  A: CARD.A.y - 122,
  C: CARD.C.y + CARD.C.h + 26,
  B: Math.round(UNION_BOTTOM * LAY.B.s + LAY.B.oy + 72),
  D: null, // D captions sit beside the bubble, vertically centred on it
}, OPT.CAPTION || {});

/* push-in: alternate 1.00 / 1.035 across silence-cut segments + slow 2% drift inside each */
const SEGS = REEL.SEGS || [{ at: 0 }];
function zoomAt(t) {
  if (OPT.ZOOM === false) return 1;
  let i = 0; SEGS.forEach((s, j) => { if (t >= s.at) i = j; });
  const s = SEGS[i], len = (SEGS[i + 1] ? SEGS[i + 1].at : DUR) - s.at;
  return 1 + (i % 2) * 0.035 + 0.02 * Math.min(1, (t - s.at) / len);
}
function applyLayout(t) {
  const c = $('card').style, m = $('cam').style;
  c.left = L.x + 'px'; c.top = L.y + 'px'; c.width = L.w + 'px'; c.height = L.h + 'px'; c.borderRadius = L.r + 'px';
  c.boxShadow = `0 2px 6px rgba(0,0,0,${(.06 * L.sh).toFixed(3)}), 0 24px 60px rgba(0,0,0,${(.14 * L.sh).toFixed(3)})`;
  const z = zoomAt(t), s = L.s, fx = FC[0] * s, fy = FC[1] * s;
  m.width = SW * s + 'px'; m.height = SH * s + 'px'; m.left = L.ox + 'px'; m.top = L.oy + 'px';
  m.transform = `translate(${fx * (1 - z)}px,${fy * (1 - z)}px) scale(${z})`;
  $('gradB').style.opacity = L.gb;
}

/* ---------------- helpers for beats ---------------- */
const hide = (...ids) => ids.forEach(i => gsap.set($(i), { opacity: 0 }));
// NOTE: filter tweens must use a non-overshooting ease (SMOOTH or spring(r,1)); an overshoot
// produces blur(-x px), which the browser rejects, so the blur freezes mid-way.
function blurIn(el, t, o = {}) {
  tl.fromTo(el, { opacity: 0, y: o.y ?? 24, filter: 'blur(12px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', ...SMOOTH, ...o.to }, t);
}
function press(el, t) {
  tl.to(el, { scale: 0.96, duration: 0.07, ease: 'power1.out' }, t);
  tl.to(el, { scale: 1, ...SNAPPY }, t + 0.07);
}
const TYPERS = [];
// typeInto: text appears in span #spanId at ~18 chars/s from t0; placeholder #phId hides while typing;
// caret #caretId shows from t0-0.3 until done; everything clears at clearAt (sent).
function typeInto(spanId, phId, caretId, text, t0, clearAt = 1e9, cps = 18) {
  const o = { n: 0 }, d = text.length / cps;
  const tw = gsap.to(o, { n: text.length, duration: d, ease: 'none' });
  tl.add(tw, t0);
  TYPERS.push({ span: $(spanId), ph: phId && $(phId), caret: caretId && $(caretId), o, text, t0, clearAt, end: t0 + d });
  return t0 + d;
}
const COUNTERS = [];
// counter: element text rolls from -> to (rounded) + suffix; several counters may target one element.
// group = true: o'zbekcha raqam yozuvi, minglik guruhlar ingichka bo'shliq bilan (12 500 soʻm); yillar uchun false qoldiring.
const groupNum = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
function counter(el, from, to, t, dur, ease = 'none', suffix = '%', group = false) {
  const o = { v: from }; const tw = gsap.to(o, { v: to, duration: dur, ease });
  tl.add(tw, t); COUNTERS.push({ el, o, t, suffix, from, group });
}
function applyDynamic(t) {
  const byEl = new Map();
  COUNTERS.forEach(c => { if (t >= c.t || !byEl.has(c.el)) byEl.set(c.el, c); });
  byEl.forEach((c, el) => { const n = Math.round(t >= c.t ? c.o.v : c.from); el.textContent = (c.group ? groupNum(n) : n) + c.suffix; });
  TYPERS.forEach(T => {
    const active = t >= T.t0 && t < T.clearAt;
    T.span.textContent = active ? T.text.slice(0, Math.round(T.o.n)) : '';
    if (T.ph) T.ph.style.display = active ? 'none' : 'inline';
    if (T.caret) T.caret.style.opacity = (t >= T.t0 - 0.3 && t < Math.min(T.clearAt, T.end + 0.4)) ? 1 : 0;
  });
}

/* ---------------- captions + render hooks (called after the beats) ---------------- */
function finalize() {
  const caps = $('caps');
  (REEL.PHRASES || []).forEach((p, i) => {
    const k = p.lay, el = document.createElement('div');
    const len = p.words.map(w => w.w.replace(/&\w+;/g, '\'')).join(' ').length;
    el.className = 'cap' + (k === 'B' ? ' onB' : '') + (k === 'D' ? ' left' : '') + (len > 24 ? ' long' : '');
    el.id = 'cap' + i; el.setAttribute('data-ui', '');
    el.innerHTML = p.words.map(w => `<span class="w">${w.w}</span>`).join('');
    if (k === 'D') {
      const d = CARD.D, left = d.x + d.w + 32;
      Object.assign(el.style, { left: left + 'px', width: (1032 - left) + 'px', top: d.y + 'px', height: d.h + 'px',
        whiteSpace: 'normal', display: 'flex', flexWrap: 'wrap', alignContent: 'center' });
    } else Object.assign(el.style, { left: '0px', width: '1080px', top: CAPTION[k] + 'px' });
    caps.appendChild(el);
    gsap.set(el, { opacity: 0 });
    // opacity: short and non-overshooting, so it never overlaps the fade-out tween on the same property
    tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.18, ease: 'power1.out' }, p.tin);
    tl.fromTo(el, { y: 18 }, { y: 0, ...SNAPPY }, p.tin);
    tl.fromTo(el, { filter: 'blur(10px)' }, { filter: 'blur(0px)', ease: spring(0.3, 1), duration: 0.48 }, p.tin);
    const spans = el.querySelectorAll('.w');
    p.words.forEach((w, j) => tl.to(spans[j], { color: k === 'B' ? '#FFFFFF' : '#000000', duration: 0.08 }, Math.max(p.tin, w.start - 0.02)));
    tl.to(el, { opacity: 0, duration: 0.06, ease: 'power1.in' }, p.tout);
  });
  tl.set({}, {}, DUR);

  const CAM = $('cam'), pad = REEL.FRAME_PAD || 5;
  let lastFrame = -1;
  window.renderAt = async t => {
    const f = Math.min(NFRAMES - 1, Math.max(0, Math.floor(t * FPS + 1e-6)));
    if (f !== lastFrame) {
      CAM.src = `frames/${String(f).padStart(pad, '0')}.jpg`;
      try { await CAM.decode(); } catch (e) { }
      lastFrame = f;
    }
    tl.seek(t, false); applyLayout(t); applyDynamic(t);
  };
  function faceRect(t) {
    const smp = FACE.samples.reduce((a, b) => Math.abs(b.t - t) < Math.abs(a.t - t) ? b : a);
    if (!smp.box) return null;
    const r = CAM.getBoundingClientRect(), k = r.width / FACE.W;
    const [x, y, w, h] = smp.box; return { x: r.left + x * k, y: r.top + y * k, w: w * k, h: h * k };
  }
  window.checkFace = async t => {
    await window.renderAt(t); const f = faceRect(t); if (!f) return [];
    const pad = 40, bad = [];
    document.querySelectorAll('[data-ui]').forEach(el => {
      const cs = getComputedStyle(el);
      if (+cs.opacity < .05 || cs.display === 'none') return;
      const r = el.getBoundingClientRect();
      if (r.width < 1 || r.height < 1) return;
      if (r.right > f.x - pad && r.left < f.x + f.w + pad && r.bottom > f.y - pad && r.top < f.y + f.h + pad)
        bad.push((el.id || el.className) + '@' + t.toFixed(2));
    });
    return bad;
  };
  window.showFace = t => { const f = faceRect(t), d = $('dbg'); if (!f) return;
    Object.assign(d.style, { display: 'block', left: f.x + 'px', top: f.y + 'px', width: f.w + 'px', height: f.h + 'px' }); };
  window.hideFace = () => { $('dbg').style.display = 'none'; };
  window.DUR = DUR; window.NFRAMES = NFRAMES; window.FPS = FPS;
  window.ready = document.fonts.ready.then(() => true);
}
