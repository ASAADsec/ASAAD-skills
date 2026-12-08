---
name: pptx-deck-from-source
description: Use when building a .pptx deck or lecture slides.
category: presentation-build
---

# Building a deck from a source lecture

Directive: every slide comes from the source's own content, and no code or text is shipped partial. A reader who stops here has the rule.

## Content rules
- Code on slides is a complete, runnable listing. If it does not fit one slide, split it across consecutive slides at natural breaks (includes and struct, then functions, then main()). Never trim a function or drop main() silently. If something is left out, say so in the reply and the notes.
- Fix every incomplete code slide in the same pass. Do not offer to fix the rest later.
- Speaker notes are written in the language the user presents in, one short paragraph per slide, so the user can read them aloud.
- Match the orthography of the source (for Uzbek Latin: ş, ç, ö, ğ and apostrophes as the source uses them). Check spelling against the source text, not from memory.
- Report the slide count from the saved .pptx after the final build, never from the build log or an earlier build.

## Build (pptxgenjs)
- Run `node build.js` from the deck folder. If a helper script cannot resolve pptxgenjs, set NODE_PATH to the project's node_modules first.
- Validate the output before rendering; success prints "All validations PASSED!".
- Keep build.js and the deck in the project folder. Render copies go to scratch.

## Visual QA on Windows
- Run `scripts/export-pptx-png.ps1 -Pptx <deck> -OutDir <scratchpad folder>`. It copies the deck, opens the copy in PowerPoint through COM, and exports 1280x720 PNGs.
- Exported file names follow the PowerPoint locale (the episode got "Слайд{i}.PNG"). Match by slide index, not by English name.
- If Presentations.Open fails on the original file, open a copy in a plain folder instead.
- Look at each PNG for text overflow, labels touching, code spilling past its box, and dead space. Fix in build.js, rebuild, and re-export only the changed slides.
- Do not write render scratch into the user's Documents folder. Remove-Item on protected paths is refused, and the stray folder then stays behind. If that happens, tell the user its exact path.
