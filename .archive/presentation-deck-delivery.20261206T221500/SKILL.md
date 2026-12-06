---
name: presentation-deck-delivery
description: Use when building a .pptx deck, slides PDF, or sales deck.
category: presentation-build
---

# Presentation deck delivery: source-faithful content, build, and a look at every render

Every slide comes from the source's own content, nothing ships partial, and every render is checked before handover.

## Content rules
- Code on a slide is a complete, runnable listing. If it does not fit one slide, split it across consecutive slides at natural breaks. Never trim a function or drop main() silently; if something is left out, say so in the reply and the notes.
- Fix every incomplete code slide in the same pass.
- Speaker notes are in the language the user presents in, one short paragraph per slide.
- Match the source's orthography (for Uzbek Latin: ş, ç, ö, ğ and apostrophes as the source uses them). Check spelling against the source text.
- Report the slide count from the saved file after the final build, never from the build log.

## Build (pptxgenjs)
- Run `node build.js` from the deck folder. If a helper cannot resolve pptxgenjs, set NODE_PATH to the project's node_modules first.
- Validate before rendering; success prints "All validations PASSED!".
- Keep build.js and the deck in the project folder. Render scratch goes elsewhere.

## Visual QA on Windows
- Run scripts/export-pptx-png.ps1 with the deck path and a scratch output folder. It copies the deck, opens the copy in PowerPoint through COM, and exports 1280x720 PNGs.
- Exported names follow the PowerPoint locale. Match slides by index, not by English name.
- If Presentations.Open fails on the original, open a copy in a plain folder.
- Look at each PNG for text overflow, touching labels, code spilling past its box, and dead space. Fix in build.js, rebuild, and re-export only the changed slides.
- Do not write render scratch into the user's Documents folder. If a protected-path cleanup fails, tell the user the exact stray path.

## PDF export and sales decks
- HTML slides to PDF with headless Chrome, with the page-count and visual check: references/html-deck-pdf-export.md.
- MS Platforma sales decks and price sheets: take prices from the live catalog and follow references/ms-platforma-sales-deck.md.
