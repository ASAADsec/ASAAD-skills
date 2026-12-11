---
name: amo-widget-i18n-keys
description: Use when editing amo_report widget UI strings in uz/ru/en, or when the user says screens still show Russian: also translate labels the widget injects into amoCRM's own pages (menus, list headers, stage names, sort options), checked live on each page.
category: widget-development
---

# Widget strings: every key in uz, ru and en

Every `t('key')` call in `platform/script.js` needs a value in all three language objects (uz, ru, en). Add the key to all three in the same edit, next to its neighbours in each block.

- Adjust texts only through a scripted replace that asserts the anchor occurs exactly once; hand edits across the three blocks drift.
- After any edit, run `python scripts/audit_i18n.py platform/script.js` from the repo root. It lists keys used but never defined (`missing`) and keys defined in fewer than three languages (`partial`). Both lists must be empty.
- Check the JS still parses: `python -c "import esprima;esprima.parseScript(open('platform/script.js',encoding='utf-8').read())"`.
- The audit is a heuristic: a key defined outside a language block counts as defined. Confirm a flagged key by reading the three blocks.
- Native dialogs count as UI strings. alert, confirm and prompt text goes through `t('key')` in all three language blocks; hardcoded Russian in those dialogs was missed until live QA of 0.4.71.
- Translate amoCRM's own page text only by exact whole-node match. A substring rule also rewrote a client's name containing "Bugun" in the uz interface. Never let a label rule touch user data such as contact or company names.
- Find untranslated amoCRM chrome by sweep, not by guessing: after the uz pass, run `javascript_tool` on the live account that walks text nodes, keeps those matching `/[А-Яа-яЁё]/`, and skips contact, lead, company, note and field values. Add each interface string found as an exact whole-node entry. Pipeline menu items such as «Поиск дублей», «Массовые действия» and the sort labels were missed by code review and found only by this sweep.
- Exact-match dictionaries also miss text that carries punctuation. The copyright footer «© 2026 Все права защищены |» and the widget's own left-menu title «Платформа» stayed Russian on 0.4.110 until the edge-character set gained «©» and «|» and the title was added. When a whole-node entry does not match, check the characters around the text in the DOM before adding a new key.
- Our own fields and buttons count as interface strings too. LTV, purchase count, average check and the task-check label kept their Russian names until a live sweep. Sweep the lead card, the pipeline list headers and the widget's own menu entry, not only the pages changed in the release.
- Do not report «all Uzbek» from a partial pass. The owner's check («haliham hamma yozuv o'zbekcha BO'LMAGAN») came after a release that looked complete. A release is uz-complete only after the sweep has run on each amoCRM page the widget touches.
- Brand and product names stay Latin in every language block and in the KB. The uz form, catalog and KB said «Google Таблица» for «Google Sheets» until a uz sweep of 0.4.95 caught it. After a uz edit, check the uz block and `kb_uz.json` for Cyrillic words that are not Uzbek UI text, fix `kb_uz.json` and regenerate the KB pages instead of editing html.
- Names the widget writes into amoCRM are interface strings too: custom field names and stage names our modules create. On the tex/msolution uz check of 0.4.109–0.4.111 the pipeline list headers and the module-created field labels stayed Russian after the uz switch. Fix the code that writes those names, then check the existing records too, since a name created earlier does not change by itself. Check the pipeline list headers and one lead card's field labels after every uz release.
- Server-side error messages are a separate set: every text passed to `PlatformError` needs an entry in both `amo_report/platform/errors_ru.py` (double-quoted dict, Russian value) and `amo_report/platform/errors_en.py` (single-quoted dict, English value). Add the key next to an existing neighbour in each file, then grep both files for it.
