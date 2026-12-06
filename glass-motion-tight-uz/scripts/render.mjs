// render.mjs <run_dir> [workers=2] [out_dir=<run_dir>/out]
// Screenshots every frame of comp.html at 1080x1920 into numbered JPEGs, splitting the frame range across
// several pages. Encode afterwards with ffmpeg (see SKILL.md "Render").
import path from 'path';
import fs from 'fs';
import { launch, openComp } from './browser.mjs';
const [run, wArg = '2', outArg] = process.argv.slice(2);
const RUN = path.resolve(run), OUT = path.resolve(outArg || path.join(RUN, 'out'));
fs.mkdirSync(OUT, { recursive: true });
const browser = await launch();
const probe = await openComp(browser, path.join(RUN, 'comp.html'));
const N = await probe.evaluate(() => window.NFRAMES), FPS = await probe.evaluate(() => window.FPS);
await probe.close();
const workers = Math.max(1, +wArg), per = Math.ceil(N / workers), t0 = Date.now();
let done = 0;
await Promise.all([...Array(workers)].map(async (_, w) => {
  const from = w * per, to = Math.min(N, from + per);
  if (from >= to) return;
  const page = await openComp(browser, path.join(RUN, 'comp.html'));
  // play the timeline up to the range start so every tween records its start values in order
  for (let f = 0; f < from; f += 3) await page.evaluate(t => window.renderAt(t), f / FPS);
  for (let f = from; f < to; f++) {
    await page.evaluate(t => window.renderAt(t), f / FPS);
    await page.screenshot({ path: path.join(OUT, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 });
    if (++done % 90 === 0) console.log(`${done}/${N} frames, ${((Date.now() - t0) / done).toFixed(0)} ms/frame`);
  }
}));
await browser.close();
console.log(`rendered ${N} frames to ${OUT} in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
