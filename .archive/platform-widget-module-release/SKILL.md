---
name: platform-widget-module-release
description: Use when bumping the widget version or adding a module.
category: deployment
---

# Release a MS PLATFORM module or widget version

Rule: a new module or a version bump is not done until every copy of the module count and version agrees and the widget builds. Find the copies by grep before editing, not after a test fails.

1. Grep every module-count copy before editing: `grep -rn "34 мод\|34 modul\|34 module\|34 ta modul" platform/ docs/kb_site.py amo_report --include=*.js --include=*.json --include=*.py`. Known copies: `platform/script.js` (taglines in ru, uz and en), `platform/i18n/ru.json`, `platform/i18n/en.json`.
2. Bump the version in `platform/manifest.json`, then `grep -rn "<old version>" platform/ --include=*.json --include=*.py` and expect zero hits.
3. Add the new module's settings screenshot entry to `amo_report/platform/kb_shots.json`. `tests/test_platform_kb_shots.py` requires every module article to have one, so the test fails without it.
4. Add a `HISTORY.md` entry (date, what changed, why), since project convention is one per user-visible change.
5. Build with `python3 platform/build.py` and confirm the printed version in `dist/platform/*/widget.zip`.
6. Run `.venv/bin/python -m pytest -p no:warnings -q`. Scope any lint fix to the changed files (see scripted-edit-verification), then `git status --short` before staging.

Reference: the 2.4.4 release (Meta Conversions API module) followed this order.