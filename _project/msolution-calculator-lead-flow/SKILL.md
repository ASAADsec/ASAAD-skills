---
name: msolution-calculator-lead-flow
description: Use when editing the msolution calculator lead flow.
category: lead-funnel
---

# msolution calculator: lead order

Rule: one amoCRM lead per visitor, created when the phone is sent. Answers join that lead; never create a second one, and never fire the Meta Lead twice.

- Screen order (owner decision, 17.11): name, phone and sector on the first screen, then the 6 questions, then the result.
- `createLead()` in js/calculator.js runs once (guard `leadRequested`), sends `stage: 'create'`, and stores `state.leadId`.
- When the survey ends, the `complete` stage sends `lead_id: state.leadId || 0` and waits on `leadPromise` first, so the answers attach to the same lead (js/calculator-parts.js).
- `window.msPixelLead` and the gtag event `yoqotish_kalkulyator_lid` fire inside `createLead` only. Do not add a second fire at the end.
- The 16.11 contact-after-questions flow (commit 213724b) was reverted in calculator.js, calculator-parts.js and calculator-text.js. Re-apply it only with the owner's yes.
- Comparison planned for 20.11: the 16.11 variant had 271 clicks and 2 leads. Keep whichever brings more leads and record the result in HISTORY.md.
- Live check: read the first screen through JavaScript after deploy. Do not submit the form on the live site without the owner's OK, because it creates a real amoCRM lead.
- Every flow change gets a HISTORY.md entry (AI_RULES).

Pixel details: see `meta-pixel-verification`.
