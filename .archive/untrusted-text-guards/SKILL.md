---
name: untrusted-text-guards
description: Use when exporting user text to CSV, or ingesting secrets.
category: security
---

# Guard untrusted text where it leaves or enters the system

Neutralise or redact user and third-party text before it is written: at CSV export, and at knowledge-base ingest. Test with hostile payloads, not clean samples.

## CSV export: formula injection

Spreadsheet apps evaluate any cell that starts with `=`, `+`, `-`, `@`, tab or carriage return as a formula.

- Treat a cell as a number only if the whole string parses as one (for example `^-?\d+(\.\d+)?$`). Leave only those unprefixed.
- Prefix every other string that starts with a trigger character with a leading apostrophe.
- Do not test only the first character or the digit after the sign: `+1+HYPERLINK(...)` and `-2+cmd` pass that check and still execute.
- Apply the guard to every text column, including names, notes and free-form fields.
- Add tests with those payloads, plus a leading tab and a leading carriage return.

## Knowledge-base ingest: redact secret values

A credential value must never reach the stored copy or the index. Keep the label and the account name and replace only the value, so the entry stays useful ("login: ali", "parol: [YASHIRILDI]").

- Redact at ingest, before the file is written and before indexing. Search snippets, backups and exports then stay clean.
- Match labels first (parol, password, pass, token, api key, kalit, secret), then known secret shapes such as provider key prefixes and long base64 or hex runs. Review the matches; labels catch most cases.
- Test by feeding a fake secret through the ingest path, then asserting the raw string is absent from every output and the index, and that its label survived.
- Keep the redaction function in one module that every ingest path imports, so no path can skip it.
