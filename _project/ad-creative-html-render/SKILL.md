---
name: ad-creative-html-render
description: Use when rendering ad creative HTML with prices or numbers.
category: creative-production
---

# Ad creative HTML render

- Separate thousands groups with U+00A0 (non-breaking space), e.g. `1 300`. A normal space let the browser break "1" and "300" onto two lines.
- Write the escape from Python, not sed. Run a Python heredoc that asserts the old string exists once, then replaces it with `"\\u00a0"`. A sed attempt left literal `00a0` in the source.
- After each render, view the full PNG and the 4:5 crop. Confirm each number stays on one line and the CTA is inside the safe zone.
- A strike-through over a price must leave the digits readable: use a thin, semi-transparent line, not a thick opaque bar. A struck number that cannot be read fails the render.
- Check every number typed into a copy change, not only the first render. A plain space in newly edited text re-breaks "1 300" onto two lines; use U+00A0 in the edit too.
- Keep output file names stable so the owner can compare versions.
