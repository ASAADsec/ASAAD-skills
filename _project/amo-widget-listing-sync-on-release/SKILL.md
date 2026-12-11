---
name: amo-widget-listing-sync-on-release
description: Use when a widget release changes module count or features.
category: widget-release
---

# Listing copy moves with the widget

A module count or feature claim lives in several places on the amoMarket listing. Changing only the widget leaves stale copy the owner will notice.

Before a new version goes to moderation:
1. Grep the listing source for the old number and its variants (`23 виджета`, `и ещё 12 модулей`, `23 модуля`) in both the description fields and the slide generator. Replace all of them with the live count.
2. Regenerate gallery slides that show the count, and replace the old uploaded image (delete the old one; an added image sits next to it).
3. Fill «Что нового» for the version and check the uploaded archive version matches the build (`manifest.json` version and zip size).
4. The same count lives on the public site (msolution_website): the home page in uz and ru, /platforma, /me, the KB index and the FAQ. Replace it there in the same release. Regenerate the KB pages with `python amo_report/docs/kb_site.py msolution_website`, bump the `?v=` stamps with `bump-version.sh`, and add a HISTORY.md entry.
5. Read the final listing text back once before any submit.

Moderation actions are owner-gated: withdrawing a version (отозвать) or «Отправить на проверку» only after the owner says «yubor». Prepare everything, then ask.
