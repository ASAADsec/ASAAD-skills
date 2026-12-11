---
name: amo-report-bot-command-menu
description: Use when editing bot command menu or web_app buttons.
category: telegram-bot
---

# amo_report bot: command menu and web_app buttons

- The Telegram command list holds at most 10 entries, set per language (`""` and `ru`). Keep `MENU_CODES` at or under 10. A test asserts this.
- Commands removed from the menu still work when typed. Keep them listed in /help.
- A `web_app` button is accepted only in private chats. Add it only when `chat_id > 0`, or the group call fails.
- Choose menu entries from real usage. Count command calls in the server logs first. Use the counts to justify changes in the code comment.
- After deploying a menu change, verify the live list with getMyCommands over ssh (token from bot.json). It must match `MENU_CODES`. See also `amo-report-bot-deploy`.
