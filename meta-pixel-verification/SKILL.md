---
name: meta-pixel-verification
description: Use when checking the Meta pixel on the calculator pages.
category: analytics
---

# Meta pixel verification (msolution_website)

Verify the pixel on the live domain, not on localhost. A local or 127.0.0.1 page loads fbevents.js and the signals config (both 200) but sends no `/tr` event hit, so an empty event list locally proves nothing.

Rules:
- The pixel ID lives in `js/meta-pixel.js` as `META_PIXEL_ID`. An empty value means nothing loads. Accept digits only (5–20 of them).
- Automatic events must stay off in Events Manager. The hand-coded `fbq('track','Lead')` would otherwise be doubled.
- The code also calls `fbq('set','autoConfig',false,<ID>)` before `init`, so the switch is off in the page itself, not only in Events Manager.
- The Lead event fires once, when the phone is sent (inside `createLead` in js/calculator.js, guarded by `leadRequested`), not at the end of the survey. Check on the live domain that `fbq` is a function and the first screen loads before judging the event.
- Send only sector and language to Meta through `msPixelLead`. Never add name or phone to the params.
- Local test: stub `js/amo-lead.php` with `page.route`, confirm `typeof fbq === 'function'`, and read request status codes with `requestfinished`. Do not treat an empty event list as a failure or a pass.
- Live test: after the deploy is live (see msolution-deploy-gate), submit the calculator in UZ and RU and check Events Manager. A real submission creates a real amoCRM lead, so get the user's OK first.
- Record the pixel change in HISTORY.md, as AI_RULES requires for behaviour changes.