---
name: msolution-kb-pages
description: Use when editing msolution KB pages or kb_shots.json.
category: documentation
---

# msolution knowledge base: regenerate from amo_report, never hand-edit

- Articles are generated. Edit `docs/kb_site.py` or `platform/kb_shots.json` in amo_report, then run `python docs/kb_site.py <path-to-msolution_website>`. It rewrites about 58 pages under platforma/baza and ru/platforma/baza. Hand edits to those index.html files are lost on the next run.
- Each screenshot entry in kb_shots.json needs uz, ru and en alt text. Keep the manifest LF. If git warns about CRLF, normalize it, then `git diff --stat` should show only the added lines.
- Match sizes to sibling screenshots: full-page shots about 1160px wide, panel crops 264px to 534px. Upscale a panel crop 5/4 when it sits beside 264px siblings.
- Every article and sub-page needs a way back: article → «← Barcha modullar», module list → «← orqaga» to /platforma/. The owner found KB pages without one, so check navigation on each new page.
- Images load from the live site, so a new screenshot shows only after msolution-site-release deploys. Missing new images after a generator run means "not deployed yet", so check the live URL before debugging the generator.
- When the owner asks for fresh KB screenshots at the end of a QA round, take them only after the widget version is live on tex, then run the generator. Check that `git diff --stat` shows only the new image entries and the version line. Bump the version line on each KB page you change.
- Prepare each screenshot from its source capture before it goes in: trim the browser chrome and edge margins first (the 2026-11-16 captures needed about 60 px cut from the left and 40 px from the right), resize to 1160 px wide with LANCZOS, and save as JPEG quality 85 with optimize into `platforma/baza/img/`. Name the file after its module (e.g. `ltv-1.jpg`, `note_guard-1.jpg`), add the entry to kb_shots.json, then rerun the generator. Confirm the page references it with `grep -c "img/<name>"` on the page's index.html.
