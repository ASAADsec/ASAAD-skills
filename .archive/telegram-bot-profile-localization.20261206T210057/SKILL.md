---
name: telegram-bot-profile-localization
description: Use when a Telegram bot needs Uzbek description text.
category: telegram-bot
---

# Telegram bot profile text per language

Set the bot's description, short description and command list for each language the owner reads, and set the default (no language code) too, so other users see a sensible text.

1. Read the current values first: getMyDescription, getMyShortDescription and getMyCommands, each with and without the language code.
2. Write each language as its own call with its language code: setMyDescription, setMyShortDescription, setMyCommands. The language code applies per call, so a default and an Uzbek version are two separate writes.
3. Keep command names as they are (lowercase Latin). Translate only the descriptions. Check Telegram's length limits in the Bot API reference before writing.
4. Re-read every language after writing and report each text back to the owner.
5. Business-facing wording goes to the owner for a yes before it is published.