// inject.mjs <run_dir> <beats.html> [out=comp.html]
// Builds one self-contained composition page in <run_dir> from:
//   assets/template.html + assets/base.css + assets/engine.js (this skill)
//   <beats.html>: optional <style> blocks, the reel's UI markup (mark animated elements and captions with data-ui,
//                 icons as <span class="ico" data-i="lucide-name">), and one <script> with the GSAP beats
//   <run_dir>/face.json, segments.json, words_cut.json, plan.json  (plan: [[t,"B"],[2.2,"C"],...])
//   <run_dir>/phrases.txt (optional, one caption phrase per line, in spoken order)
//   <run_dir>/fixes.json  (optional, caption spelling fixes: {"Claud":"Claude","time line,":"timeline,"})
//   <run_dir>/frames/NNNNN.jpg (cut footage at 30 fps) and <run_dir>/node_modules (gsap, lucide-static)
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
const SKILL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [runArg, beatsArg, outArg = 'comp.html'] = process.argv.slice(2);
if (!runArg || !beatsArg) { console.error('usage: node inject.mjs <run_dir> <beats.html> [out.html]'); process.exit(1); }
const RUN = path.resolve(runArg);
const rd = f => fs.readFileSync(path.join(RUN, f), 'utf8');
const has = f => fs.existsSync(path.join(RUN, f));

// ---- beats file
const beatsSrc = fs.readFileSync(path.resolve(beatsArg), 'utf8');
const styles = [...beatsSrc.matchAll(/<style>([\s\S]*?)<\/style>/g)].map(m => m[1]).join('\n');
const scripts = [...beatsSrc.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n');
const markup = beatsSrc.replace(/<style>[\s\S]*?<\/style>/g, '').replace(/<script>[\s\S]*?<\/script>/g, '');

// ---- data
const face = JSON.parse(rd('face.json'));
const segs = has('segments.json') ? JSON.parse(rd('segments.json')) : [{ src: [0, 0], at: 0 }];
const plan = JSON.parse(rd('plan.json'));
const frames = fs.readdirSync(path.join(RUN, 'frames')).filter(f => /^\d+\.jpg$/.test(f)).sort();
if (!frames.length) throw new Error('no frames in ' + path.join(RUN, 'frames'));
const pad = frames[0].length - 4, NFRAMES = frames.length, FPS = 30, DUR = NFRAMES / FPS;

// ---- caption phrases from the cut word timeline
// o'zbek imlosi: o'/g' -> oʻ/gʻ (U+02BB), so'z ichidagi apostrof -> tutuq belgisi ʼ (U+02BC)
const uz = s => s.normalize('NFC').replace(/([oOgG])[ʻʼ'‘’`´]/g, '$1ʻ').replace(/(?<=[\p{L}\p{N}])[ʼ'’`´](?=\p{L})/gu, 'ʼ');
const fixes = Object.fromEntries(Object.entries(has('fixes.json') ? JSON.parse(rd('fixes.json')) : {}).map(([k, v]) => [uz(k), v]));
const raw = JSON.parse(rd('words_cut.json'));
const W = [];
for (let i = 0; i < raw.length; i++) {
  const w = { ...raw[i], w: uz(raw[i].w) }, nx = raw[i + 1] && uz(raw[i + 1].w);
  if (nx && fixes[`${w.w} ${nx}`]) { w.w = fixes[`${w.w} ${nx}`]; w.end = raw[i + 1].end; i++; }
  else if (fixes[w.w]) w.w = fixes[w.w];
  w.w = uz(w.w);
  W.push(w);
}
// taqqoslash uchun: harf va raqamlar (lotin, kirill), apostrof turlari e'tiborsiz
const norm = s => s.normalize('NFC').toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
const MAXCH = (has('options.json') && JSON.parse(rd('options.json')).CAP_CHARS) || 24; // bir qatordagi harf chegarasi
let groups = [];
if (has('phrases.txt')) {
  const lines = rd('phrases.txt').replace(/^﻿/, '').split('\n').map(s => uz(s.trim())).filter(Boolean);
  let wi = 0;
  for (const line of lines) {
    const n = line.split(/\s+/).length, ws = W.slice(wi, wi + n); wi += n;
    if (ws.map(w => norm(w.w)).join(' ') !== line.split(/\s+/).map(norm).join(' '))
      throw new Error(`phrases.txt line "${line}" does not match words "${ws.map(w => w.w).join(' ')}"`);
    groups.push(ws);
  }
  if (wi !== W.length) throw new Error(`phrases.txt covers ${wi} of ${W.length} words`);
} else {
  let cur = [];
  W.forEach((w, i) => {
    cur.push(w);
    const nx = W[i + 1];
    const punct = x => /[.,?!:;…»"]$/.test(x);
    const chars = ws => ws.map(x => x.w).join(' ').length;
    // o'zbek so'zlari uzun (qo'shimchalar): 4 so'z yoki ~24 harf, qaysi biri oldin to'lsa; 5-so'z faqat tinish
    // belgisidan oldin yolg'iz so'z qolmasin deb, va u ham harf chegarasidan oshmasa
    const full = nx && chars([...cur, nx]) > MAXCH;
    if (!nx || punct(w.w) || nx.start - w.end > 0.3 || full || (cur.length >= 4 && !punct(nx.w)) || cur.length >= 5) { groups.push(cur); cur = []; }
  });
}
const changes = plan.map(p => p[0]);
const layAt = t => { let k = plan[0][1]; plan.forEach(([s, n]) => { if (t >= s - 1e-6) k = n; }); return k; };
const phrases = groups.map(ws => ({
  words: ws.map(w => ({ w: w.w.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/'/g, '&rsquo;'), start: w.start })),
  start: ws[0].start, end: ws[ws.length - 1].end,
}));
groups.forEach(ws => { const s = ws.map(w => w.w).join(' '); if (s.length > MAXCH + 4) console.warn(`uzun subtitr (${s.length} harf), phrases.txt da boʻling: "${s}"`); });
phrases.forEach(p => {
  p.lay = layAt(p.start);
  const lc = changes.filter(t => t <= p.start + 1e-6).pop();
  let tin = p.start - 0.06;
  // wait for the layout morph to clear the slot; from full screen (B) the face sweeps through the slot for longer
  const wait = layAt(lc - 1e-3) === 'B' && p.lay !== 'B' ? 0.75 : 0.38;
  if (lc > 0 && p.start - lc < wait + 0.07) tin = Math.max(tin, lc + wait);
  p.tin = +Math.max(0, tin).toFixed(3);
});
phrases.forEach((p, i) => {
  const nx = phrases[i + 1];
  let tout = nx ? Math.min(nx.tin, p.end + 0.6) : DUR + 1;
  const nc = changes.find(t => t > p.start);
  if (nx && nc != null) tout = Math.min(tout, nc - 0.14);           // gone before the card starts moving
  p.tout = +tout.toFixed(3);
});

// ---- icons + gsap
const icons = {};
for (const n of new Set([...markup.matchAll(/data-i="([a-z0-9-]+)"/g)].map(m => m[1]))) {
  const f = path.join(RUN, 'node_modules/lucide-static/icons', n + '.svg');
  if (!fs.existsSync(f)) { console.warn('missing lucide icon:', n); continue; }
  icons[n] = fs.readFileSync(f, 'utf8').replace(/<!--[\s\S]*?-->/, '').replace(/\s+/g, ' ').trim();
}
const gsapJs = fs.readFileSync(path.join(RUN, 'node_modules/gsap/dist/gsap.min.js'), 'utf8');
const REEL = { FACE: face, SEGS: segs, PLAN: plan, PHRASES: phrases, ICONS: icons, NFRAMES, FPS, FRAME_PAD: pad,
  OPT: has('options.json') ? JSON.parse(rd('options.json')) : {} };

let html = fs.readFileSync(path.join(SKILL, 'assets/template.html'), 'utf8');
const put = (k, v) => { html = html.split(k).join(v); };
put('/*CSS*/', fs.readFileSync(path.join(SKILL, 'assets/base.css'), 'utf8') + '\n' + styles);
put('<!--UI-->', markup);
put('FIRSTFRAME', '0'.repeat(pad));
html = html.replace('/*GSAP*/', () => gsapJs).replace('/*REEL*/{}', () => JSON.stringify(REEL))
  .replace('/*ENGINE*/', () => fs.readFileSync(path.join(SKILL, 'assets/engine.js'), 'utf8'))
  .replace('/*BEATS*/', () => scripts);
fs.writeFileSync(path.join(RUN, outArg), html);
console.log(`wrote ${path.join(RUN, outArg)}: ${NFRAMES} frames (${DUR.toFixed(2)}s), ${phrases.length} caption phrases, ${Object.keys(icons).length} icons`);
phrases.forEach((p, i) => console.log(String(i).padStart(3), p.lay, p.tin.toFixed(2), '→', p.tout.toFixed(2), p.words.map(w => w.w).join(' ')));
