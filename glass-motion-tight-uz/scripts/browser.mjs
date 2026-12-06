// browser.mjs: launch headless Chromium via Playwright. Set CHROME_PATH to force a binary.
// Newer Chromium builds dropped "old headless"; if the default launch fails we fall back to a
// chrome-headless-shell found under PLAYWRIGHT_BROWSERS_PATH (or /opt/pw-browsers, ~/.cache/ms-playwright).
// Run the scripts from the run directory: playwright is resolved from its node_modules.
import fs from 'fs';
import path from 'path';
import os from 'os';
import { createRequire } from 'module';
import { pathToFileURL } from 'url';
const { chromium } = createRequire(path.join(process.cwd(), 'index.js'))('playwright');
function findShell() {
  const roots = [process.env.PLAYWRIGHT_BROWSERS_PATH, '/opt/pw-browsers', path.join(os.homedir(), '.cache/ms-playwright'),
    process.env.LOCALAPPDATA && path.join(process.env.LOCALAPPDATA, 'ms-playwright')].filter(Boolean);   // Windows
  for (const r of roots) {
    if (!fs.existsSync(r)) continue;
    for (const d of fs.readdirSync(r).filter(d => d.startsWith('chromium_headless_shell')).sort().reverse()) {
      for (const sub of ['chrome-linux/headless_shell', 'chrome-headless-shell-linux64/chrome-headless-shell', 'chrome-mac/headless_shell',
        'chrome-headless-shell-win64/chrome-headless-shell.exe', 'chrome-win/headless_shell.exe']) {
        const f = path.join(r, d, sub); if (fs.existsSync(f)) return f;
      }
    }
  }
  return null;
}
export async function launch() {
  const args = ['--allow-file-access-from-files'];
  if (process.env.CHROME_PATH) return chromium.launch({ executablePath: process.env.CHROME_PATH, args });
  try { return await chromium.launch({ args }); }
  catch (e) {
    const shell = findShell();
    if (!shell) throw e;
    return chromium.launch({ executablePath: shell, args });
  }
}
export async function openComp(browser, file) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.log('PAGEERROR', e.message));
  page.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  await page.goto(pathToFileURL(path.resolve(file)).href); // Windows'da ham to'g'ri file:///C:/... URL
  await page.evaluate(() => window.ready);
  return page;
}
