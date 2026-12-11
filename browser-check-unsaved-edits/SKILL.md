---
name: browser-check-unsaved-edits
description: Use when checking a user's unsaved web form input.
category: browser-automation
---

# Check the user's unsaved edits in place

Rule: inspect the user's unsaved input on the tab they are already using. Do not navigate, reload or re-open the page, because that discards unsaved text.

## Steps

1. Read the current tab with read_page or find, using the same tab id.
2. If the field is empty but the user says they filled it, report exactly what the field shows and ask whether to re-enter the value. Do not navigate to "refresh" it.
3. Navigate only after the user has saved or confirmed that losing the text is fine.
4. If the text was already lost, say so plainly, apologize, and name what the user must re-enter.
