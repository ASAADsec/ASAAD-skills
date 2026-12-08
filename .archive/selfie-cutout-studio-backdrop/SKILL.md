---
name: selfie-cutout-studio-backdrop
description: Use when cutting a person out of a photo onto a backdrop.
category: image-editing
---

Cut the person out with rembg, keep only the largest connected region (this drops sky and fence fragments), and composite onto a vertical gradient that matches the studio backdrop of the reference photo.

## Steps
1. Run `python -I scripts/cutout_backdrop.py <src> <out-prefix> [top_r,g,b] [bottom_r,g,b]`. `-I` isolates the run from the working directory. It writes `<out-prefix>-640.png` and `<out-prefix>-224.webp`.
2. Sample the top and bottom colours from the reference photo's backdrop and pass them in. The defaults are light grey.
3. Check the result: hair edges, the shoulder cut-off, and whether the square crop keeps the head with headroom.
4. A selfie at arm's length distorts the face. If the result looks wrong, ask for a photo at eye height against a plain wall before retrying.
5. The script stops with a message when no person is found. Retry with a clearer photo rather than loosening the mask threshold.
