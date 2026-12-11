---
name: amo-report-tg-team-routing
description: Use when a tg_notify alert sends team totals or pay.
category: telegram-bot
---

# amo_report Telegram: team totals never reach per-manager chats

`value.chats()` ignores each chat's `users` filter. A team message sent through it reaches every notify chat, including chats set up for one manager. Pass the message kind explicitly; never default to all chats.

- Team-level messages (boss digest, bonus monthly table, low-balance warnings, anything naming several managers or their pay) go only to chats with no user filter.
- Per-lead alerts (payment received, SMS failure, low AI score, followup notices) go only to chats whose filter is empty or contains the lead's responsible user.
- Escape owner and contact text for parse_mode=HTML and truncate by visible length. On a Telegram 400 "can't parse entities", resend once as plain text.
- When a group becomes a supergroup, the API returns `migrate_to_chat_id`. Store the new id in account state under the account lock, then resend once.
- A digest that is resent after a migration must not send twice. Keep the digest idempotent.
- Filtering can leave a team message with no destination. If every notify chat of an account has a user filter, team totals and pay tables reach nothing. Do not let that drop silently: the widget settings must show a warning naming the message kind, and the release note must say an unfiltered team chat is needed.
- Before shipping a routing change, list each account's notify chats and their filters, and tell the owner which accounts will stop receiving team reports.
- A routing fix must cover every call site. grep for `value.chats(` and for each sender that carries team or pay text. The 0.4.101 privacy audit found a boss report, the monthly bonus table, the SMS balance and the monthly result still reaching all chats after the first fix, so a single fixed path proves nothing.

Record the per-caller classification (team or per-lead) in the release HISTORY entry.