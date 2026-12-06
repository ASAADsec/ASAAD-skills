# HTML slides to PDF with headless Chrome, and a visual check

Use when pdftoppm is missing. Render print HTML with headless Chrome, count pages, and look at the pages before delivering. Do not rely on the Read tool for a PDF in that case.

1. Build one standalone print file per language. Set `@page { size: W px H px; margin: 0 }`, make each slide a fixed-size section with `page-break-after: always`, inline the deck CSS, and strip presenter-only elements such as notes.
2. Render: `chrome --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=ABSOLUTE_OUT.pdf file:///ABSOLUTE_PRINT.html`. Remote web fonts may fail offline; check the text after rendering.
3. Count pages from the PDF bytes with the regex `/\/Type\s*\/Page[^s]/` and compare with the slide count.
4. To look at the pages without pdftoppm, screenshot the print HTML with `--window-size=1920,TALL_HEIGHT --screenshot`, downscale with PIL, and Read the PNG. Check text fit and edge clipping.
5. Report each output as a full absolute path.
