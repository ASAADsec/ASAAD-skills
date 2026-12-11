---
name: amo-report-bot-restart-state
description: Use when bot state must survive a deploy restart.
category: telegram-bot
---

# amo_report bot: state that must survive a restart

The bot restarts on every deploy (71 restarts in 3 days), and in-memory dicts are lost with it.

- Transient multi-step state (wizards, date prompts) stays in memory. Losing it costs the user one retry.
- State a user must wait on across minutes (e.g. a contact request awaiting a phone number) also persists to `CACHE_DIR / "<name>.json"`. Write to a `.tmp` file and `os.replace` it, under the module's existing lock. Load lazily on first access.
- In tests, pass `tmp_path` as the path. Never let a test touch the real `CACHE_DIR`. Confirm after the run with `ls cache/<name>.json` (expect no such file).
- Log save failures as warnings. Do not raise into the user flow.
- Outbound sends that drain a queue: mark each item "sending" in the persisted state before the provider call, and save again after it. A queue saved only at the end of the tick re-sends up to a whole batch after a restart or an exception following the send (`sms.run` did this: up to 30 SMS per deploy). Give every provider call a stable reference derived from the item, never `int(now)`, so the provider can also deduplicate.
