---
name: csv-export-formula-guard
description: Use when exporting CSV files containing user-entered text.
category: security
---

Spreadsheet apps evaluate any cell that starts with `=`, `+`, `-`, `@`, tab, or carriage return as a formula. Neutralise such text before writing it.

- Treat a cell as a number only if the whole string parses as a number (for example `^-?\d+(\.\d+)?$`). Leave only those unprefixed.
- Every other string that starts with one of the trigger characters gets a leading apostrophe or a tab-free prefix such as `'`.
- Do not test just the first character or "digit after the sign". Inputs like `+1+HYPERLINK(...)` and `-2+cmd` pass that and still execute.
- Apply the guard to every text column, including names, notes and free-form fields that come from users or third parties.
- Add tests with those payloads, plus a leading tab and a leading carriage return, before shipping.
