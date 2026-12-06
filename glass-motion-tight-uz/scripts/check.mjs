// check.mjs <run_dir> [snapshot times, comma separated] [--no-check]
// 1) runs checkFace(t) every 0.1s over the whole reel: any UI/caption within 40px of the face safe box is listed;
//    the render must not start until this prints "all clear".
// 2) saves debug snapshots (face box drawn in red) to <run_dir>/debug/snap_<t>.jpg for the times given.
import path from 'path';
import fs from 'fs';
import { launch, openComp } from './browser.mjs';
const [run, snapArg = ''] = process.argv.slice(2);
const noCheck = process.argv.includes('--no-check');
const RUN = path.resolve(run);
const browser = await launch();
const page = await openComp(browser, path.join(RUN, 'comp.html'));
const DUR = await page.evaluate(() => window.DUR);
let fails = 0;
if (!noCheck) {
  const bad = [];
  for (let i = 0; i * 0.1 <= DUR; i++) {
    const b = await page.evaluate(t => window.checkFace(t), +(i * 0.1).toFixed(2));
    bad.push(...b);
  }
  fails = bad.length;
  console.log(bad.length ? 'FACE OVERLAPS (fix before rendering):\n' + bad.join('\n') : 'checkFace: all clear');
}
const snaps = snapArg.split(',').filter(s => s && !s.startsWith('--')).map(Number);
if (snaps.length) fs.mkdirSync(path.join(RUN, 'debug'), { recursive: true });
for (const t of snaps) {
  await page.evaluate(async t => { await window.renderAt(t); window.showFace(t); }, t);
  await page.screenshot({ path: path.join(RUN, 'debug', `snap_${t.toFixed(2)}.jpg`), type: 'jpeg', quality: 70 });
}
await browser.close();
process.exit(fails ? 2 : 0);
