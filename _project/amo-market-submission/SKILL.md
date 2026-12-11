---
name: amo-market-submission
description: Use when sending an amoMarket listing to moderation, and only after the user's explicit yes for that exact build; never submit on your own initiative.
category: marketplace-listing
---

# amoMarket submission

Prepare the whole listing first and show the owner exactly what will be sent. Click «Отправить на проверку» or «Отозвать» only after the owner's explicit yes in this turn.

## Pre-submit checklist

- Description: `widget.description` in `platform/i18n/ru.json` and `en.json` must be at most 400 characters. `build.py` prints the length and lists moderation errors. The tour description is a separate, short field.
- Gallery and icon: images must be at most 300 KB. Convert PNG to JPEG if larger.
- Counts: module count, widget count, slide text and icon text must all match the release. Grep the gallery, icon and EN tour sources for old numbers, not just the card text.
- Uzbek forms: scan each module page for leftover Cyrillic (for example «Таблица» in a Google Sheets form) with `javascript_tool` before submitting.
- Upload: the browser `file_upload` tool only accepts paths inside the project working folder. Copy the built zip there before uploading.
- Old public widgets: the public version is frozen on moderation, but the server catalog serves every live client. Before a release that adds modules, confirm the server hides any module that the already-approved widget version cannot show (send the widget's version with `/amo/plat/me`, gate catalog entries by a `since` version). Check this in the code and on the live account, not from the release notes. A public version that shipped with 34 modules served by the server, while the moderated widget had 31, showed a gap that was caught only after submission.

## Version state

- A version «На проверке» cannot be edited.
- To change it, the owner chooses between waiting for moderation or «Отозвать» and re-submitting as the next version via «+ Добавить версию».
- When the owner has chosen to wait, do not withdraw. Queue the next version (the module-complete build) and submit it only after the moderation answer arrives, and only on the owner's yes. Withdrawing to add modules gives up the queue place, so the owner decides it, not the agent.
- Record the resulting status string with its timestamp in memory.
