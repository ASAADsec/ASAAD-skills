---
name: amo-widget-switch-row-label-click
description: Use when adding a switch row to a widget settings page.
category: widget-ui
---

# Switch row: the label text toggles the switch

In the module settings page, a switch row is `.msplat-ld-sw` holding `label.msplat-sw` (the switch) and a `span` (the text). Clicking only the switch is not enough: users click the text first.

Rule:
- Keep one delegated handler on the settings page (`$b.on('click', '.msplat-ld-sw > label.msplat-sw + span', ...)`) that triggers a click on the checkbox inside the previous `label.msplat-sw`. Do not add per-row handlers.
- Skip it when the checkbox is disabled (`.prop('disabled')`).
- Give the text `cursor:pointer;user-select:none` in the same CSS string that styles `.msplat-ld-sw`.
- Keep the switch and its text in that markup order, or the selector breaks.

Verify live on tex: click the text, read `checked` before and after, then click again to restore the original value. Do not save the settings page during the check.

Ship it as a patch version with a HISTORY.md entry.
