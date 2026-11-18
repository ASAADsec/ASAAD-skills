---
name: redact-secrets-before-kb-ingest
description: Use when storing ingested text: redact passwords and keys.
category: security
---

# Redact secret values before text enters a knowledge base

A credential value never reaches the stored copy or the index. Keep the label and the account name, and replace only the value, so the entry stays useful ("login: ali", "parol: [YASHIRILDI]").

- Redact at ingest, before the file is written and before indexing. Search snippets, backups and later exports then stay clean.
- Match on labels first (parol, password, pass, token, api key, kalit, secret), then on known secret shapes such as provider key prefixes and long base64 or hex runs. Review the matches, because labels catch most cases.
- Test it: feed a fake secret through the ingest path, then assert the raw string is absent from every output file and the index, and that its label survived.
- Keep the redaction function in one module that every ingest path imports, so a second path cannot skip it.
