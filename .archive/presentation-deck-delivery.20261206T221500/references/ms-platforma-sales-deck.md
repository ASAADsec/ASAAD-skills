# MS Platforma sales decks and price sheets

Take every price and bundle figure from the live catalog, never from an older deck. The owner changes prices in the cabinet, so a deck built from old numbers quotes the wrong total. Sources: the quote code in amo_report/platform/catalog.py and the owner's price overrides.

Before a deck goes to a client:

- Check the bundle discount. The ready-made "−50%" bundles charge half the sum of their paid modules, and a module the owner made free in the cabinet must count as bought. As of 2026-11-19 the full_sets check still treated owner-free modules as paid, so only the sales-automation bundle got the discount. Fix it, or state the gap to the owner before sending.
- Keep the Uzbek and Russian decks in step: same slide count, same cover logic. Mirror every edit.
- Free modules are "O'rnatishda" / "В установке" (included in install), not "bepul" / "бесплатно". The trial is a 14-day test period, not a free trial.
- The cover leads with the owner's chosen line, for example "amoCRM endi o'zbekcha" / "amoCRM теперь на узбекском".
- Screenshots from a live account: check for TEST fields and technical user names; crop them out or retake the shot.
- Use only real client results and real numbers. Ask the owner for a case or an offer rather than inventing one.
- Normalise apostrophes to the right single quotation mark (U+2019) throughout.
- Visual check before handover: render each slide and look for overflow (the HTML-to-PDF recipe is in references/html-deck-pdf-export.md).
- In the reply, give the full Desktop paths of the PDFs and list open items, such as banner images that still show an old module count.
