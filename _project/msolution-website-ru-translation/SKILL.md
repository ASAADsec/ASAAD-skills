---
name: msolution-website-ru-translation
description: Use when adding Russian text or js/til dictionaries.
category: i18n
---

# msolution website: Russian text goes through js/til dictionaries

- A page shows the UZ/RU switch only if its path matches the section regex in `js/theme.js` (the line `if (tag && /^\/(sotuv|realizator|kirish|...)(\/|$)/.test(location.pathname))`). A new section such as `/hub/` must be added to that regex first, or no switch appears and the dictionary never loads.
- `js/til.js` translates by exact text match. `T` maps a whole text node to its Russian string; `R` holds regex rules. Add entries to `js/til/ru-umumiy.json` (shared), or to the section file (`ru-sotuv.json`, `ru-realizator.json`, `ru-boshqa.json`). `boshqa` plus `sotuv` load on every page that is not sotuv or realizator.
- Keep a live value out of a translated label: write the label alone in its own element and the number beside it, so the label text equals the dictionary key exactly.
- Find untranslated strings with `python -I scripts/til_missing.py <root>`, where the root is the repo directory. Then add the missing pairs to the JSON file.
- After editing, check the JSON parses and run `node --check` on the touched JS. Then run the e2e suite (see msolution-e2e-run).
- A delegated translation batch can put wrong meanings beside correct ones (one batch added about 330 pairs). Read the added pairs for meaning, not only for presence. Keep one Russian value per Uzbek source text and delete the duplicate from the weaker file.
- On Windows, set `PYTHONIOENCODING=utf-8` before running Python that prints Uzbek or Russian text, because the console default (cp1251) raises UnicodeEncodeError. Write multi-line Python to a file rather than a bash heredoc, which mangles `\'` escapes.

- Standalone print windows (platform quote, payslip, quiz certificate, reconciliation act) open as separate pages where `js/til.js` and `kabinet/assets/i18n.js` never run, so they stay Uzbek even with RU selected. Do not rely on the til dictionaries there: give the page a small two-language table keyed by `LANG` (as `js/platforma.js` `kp()` does with `KPT`), or pass each fixed label through `I18N.tr()` in the kabinet page and add the pair to the kabinet dictionary. Values the user typed (names, companies, periods) stay untranslated.

Reference: scripts/til_missing.py
- `til.js` looks a text up only after `norm()`: curly apostrophes (‘ ’ ʻ ʼ `) become `'` and whitespace collapses. Write dictionary keys with a straight `'` (`o'rnatish`, not `o‘rnatish`), or the entry never matches.
- Not every page uses `til.js`. The sales calculator (`/sotuv/07f927c383/`, `calc-text.js`, own UZ/RU buttons) and the client cabinet (`kabinet/assets/i18n.js`) have their own dictionaries; the site landing pages have `/ru/` copies. E2E_TIL leftovers from those pages (and from `/`) are false positives: the sweep sees them in Uzbek because their language switch is separate. Filter them out before translating; most remaining leftovers are test data, internal keys and brand names.
