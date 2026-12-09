---
name: telegram-mini-app-ui
description: Use when building Telegram Mini App menu or cart screens.
category: frontend-design
---

# Telegram Mini App screens

Judge a Mini App screen at 375 px wide inside Telegram, not in a desktop browser. Fix it there before calling it done.

- Icons: one set of inline SVG line icons with one stroke width. Emoji render differently on each phone and make the screen look like a template.
- Ask only what is new. A value the bot already collected (phone, name, location) shows once as a compact row with a change link. No input for it appears later in the flow.
- Delete labels that explain nothing. A heading over a row the user does not need reads as clutter.
- Say a status once. When a banner already states it (for example, location sent), drop the matching row below it; the same sentence twice reads as a bug.
- One accent colour from the business's brand settings, with a fixed fallback. Use it for the primary button, the active chip (a light tint of the accent with accent text) and the Telegram header colour.
- Type: one geometric sans. Body weight 500, titles 700 to 800.
- Cart: show the floating bottom bar only when the cart has items. When an item is in the cart, its quantity stepper spans the full row beneath the price.
- A named benchmark ("make it like X") sets the quality bar. Do not trim the work to save tokens or time. Afterwards, list which parts still differ. If the owner calls a screen AI-looking (emoji, grey placeholder boxes, letter squares), rebuild it from the benchmark in one pass; patching the existing screen keeps the same look.
- Verify: screenshot each state at 375×812 in a mobile viewport, then reset the viewport to desktop. Reopen the live Mini App from its bot before reporting.
- Telegram keeps the old Mini App page after a deploy until the user closes and reopens it. Send no-cache headers, and tell the user to reopen before judging the new screen.
- Before a live check, run a local demo that injects a fake Telegram initData and walks the full flow in a mobile viewport.
