---
name: notifier-send-idempotency
description: Use when a bot sends alerts, SMS or paid provider calls and records dedupe or send state, or a retry could send twice.
category: backend-reliability
---

# Record state only after the send succeeds

Build the message, call the send, and only then persist dedupe marks, trade-book entries or last-sent times. A send that raises must leave state unchanged, so the retry starts clean.

- Key every record by a stable id (symbol, interval and bar time; news event id). A retry after a partial failure must not record the same event twice.
- Handle each due item on its own. One failed item skips only itself. Never return a marks dict from a batch where a later send can raise and throw away the earlier updates.
- A failed data fetch is not an empty result. Keep the "fetched at" marker unset until a fetch succeeds, and track retry timing separately.
- Count Telegram send errors apart from data-source errors, so a broken chat channel does not trigger "data missing" alerts.
- Write state files atomically (temp file, then replace). If a state file is corrupt on load, move it aside and log loudly. Do not silently overwrite it.
- Redact tokens and API keys from logs and tracebacks. HTTP libraries put full URLs with keys into exception text.
- Before deploying a new notifier, run a read-only review of the changed modules. It catches duplicate and phantom-state bugs that unit tests with a mocked send miss.
- Paid or one-shot provider sends (SMS, payment links, AI calls) use a stronger order: write a `sending` record with a unique attempt id BEFORE calling the provider, then `sent` or `failed` right after. Build the provider reference from a stable id (account plus queue item id), never from a clock value such as `int(now)`.
- On startup, an item still `sending` from a dead process is NOT resent automatically. Mark it `unknown` and leave a visible note for a human to check the provider's status, or query the provider's status endpoint by that reference if one exists.
- A multi-step job that pays per call (download, transcription, scoring, then the CRM write) saves each finished step's output to state first, so a retry resumes from the last finished step instead of paying the provider again.
- When two loops can run the same sender (a webhook loop and the main tick both calling `run`), guard the send with a per-account lock; the second run skips instead of sending the same due items in parallel.
- When a queue is saved after a batch of sends, merge it by stable item id, never by slicing on an index (`queue[n_old:]`). A trimmed or re-ordered queue then loses or duplicates items.
