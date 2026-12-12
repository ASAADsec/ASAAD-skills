---
name: remotion-google-font-subsets
description: Use when Cyrillic text in Remotion shows fallback or boxes.
category: remotion-rendering
---

# Load every Google Fonts subset the text needs

Directive: when a Remotion composition loads a font with `@remotion/google-fonts`, pass every subset that covers the script in the text. The common `["cyrillic", "latin"]` pair misses extended Cyrillic letters.

- Uzbek Cyrillic letters ҳ (U+04B3), қ (U+049B), ў (U+045E) and ғ (U+0493) sit in the `cyrillic-ext` subset, not in `cyrillic`.
- Confirm the subset exists in the installed package before rendering: `grep -n "cyrillic-ext" node_modules/@remotion/google-fonts/dist/cjs/<Font>.js`.
- Fix: `subsets: ["cyrillic", "cyrillic-ext", "latin"]` in the `loadFont` call.
- Verify glyphs on one still frame that contains the extended letters before the full render. A render that completes without errors proves nothing about glyph coverage; the wrong letters only show up on screen.
