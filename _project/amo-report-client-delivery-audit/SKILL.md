---
name: amo-report-client-delivery-audit
description: Use when a client got no bot report, or /start was skipped.
category: bot-operations
---

# Diagnose a client whose bot delivery silently did nothing

Classify each client by the delivery path before touching any code or settings.

- No report chat set: a setup problem, not a bug.
- Report chat unreachable: `getChat` returns 400 or 403, meaning the bot was removed or the group was deleted.
- Linked manager who never pressed /start: the bot cannot DM them.
- Network error during a probe: unknown, not a problem. Do not report it as one.

Steps:
1. Read the client's report chat id and linked managers from the org config.
2. Probe each chat from the server as the user that owns the data directory (`sudo -u <owner>`), so file permissions match the bot's. Copy the probe script over with scp, run it, then delete it from the server.
3. Report the problem set. Do not change a client's settings or alert configuration.
4. The company owner (`life.act_tg`) gets the problem and the fix steps, at most once per problem set per week. Keep that dedupe state on disk so a deploy does not resend.

Standing user preference: do not enable or change any client's alerts or settings without asking.
