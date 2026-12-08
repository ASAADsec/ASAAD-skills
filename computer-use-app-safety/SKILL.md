---
name: computer-use-app-safety
description: Use when tapping or clicking through a chat or desktop app.
category: computer-use
---

# Computer use in chat and desktop apps

Take a fresh screenshot before every tap, tap one target at a time, and stop as soon as the target or the next screen is not what you expected.

## Before the first tap
- If the screenshot reports a window as hidden (not in the session allowlist), call request_access with the exact process basename it names, then screenshot again. Do not click a neighbouring window in its place.
- A bot's reply keyboard or menu buttons can appear and disappear between screenshots. When they move, stop, re-screenshot, and tap only what is visible now.

## Personal data
- Never send a phone number, email, address, location, or code to a bot, form, or third party unless the owner has said yes to that exact share.
- Before the first tap in a bot, check that the @username in the chat header is the handle the owner gave. If the named bot does not answer `/start`, stop and ask the owner for the handle. Do not open a look-alike bot with a similar name to keep going. On 2026-12-09 the agent left @BelissimoPizza_bot, which did not answer `/start`, for the similarly named @belissimobot, and the phone share that followed happened in that second bot's mini-app.
- A mis-tap that sends one is an incident. Say so at once: what was sent, to whom. Then stop before any further tap.
- A bot asking for a phone number, location, or SMS code is a stop point. Ask the owner first.
- A share-phone or share-location dialog, including one opened inside a bot's mini-app, gets no taps at all. Its «Отмена» / «Cancel» button can still send the number. On 2026-12-08 a tap on such a button in the Bellissimo bot flow sent the owner's Telegram number; the agent reported it at once and stopped.

## Writes
- When exploring a live bot or shop, do not place an order or submit a form unless asked. An owner note such as «faqat zakazs berma» (only don't place an order) means exactly that.
- Batch several taps only on a screen that does not change between them. Otherwise tap, screenshot, confirm.

## Known limits
- Telegram Desktop cannot send a location. Check a location button on a phone, and say in the report that the desktop run did not cover it.
