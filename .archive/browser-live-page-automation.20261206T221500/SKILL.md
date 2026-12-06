---
name: browser-live-page-automation
description: Use when a React form fill or live-page click misfires.
category: browser-automation
---

# Browser live-page automation: act, then verify from the page

Trust the page text and the read-back values, never the click call or the script's own "ok". Re-read the page after every action.

## Filling React forms by script
- Plain `el.value = x` changes the DOM but not React's state, so the field looks filled and submits empty. Use the prototype's native setter, then dispatch input and change events:
  ```
  const s = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
  s.call(el, text); el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true}));
  ```
  Use HTMLInputElement.prototype for single-line inputs.
- Pick elements by placeholder or label text, never by position. Print the filtered list first, fill by index, print it again.
- Read back each field's length and first 40 characters against the source before any submit. A mismatch means stop.
- javascript_tool results containing hrefs with query strings come back as `[BLOCKED: Cookie/query string data]`. Return counts and booleans, and read visible text with get_page_text.
- After a session limit interrupts a multi-step page job, re-read the live page (tabs, then page text) before acting. Do not trust the last step in the transcript.

## Real clicks on live pages
- `element.click()` can report success and do nothing, because the page's handler listens in another phase or on pointer events. Scroll the element into view, check it is visible (non-zero size, offsetParent not null), then use a real pointer click at its visible centre.
- If `.click()` reports ok but the UI is unchanged, do not retry it in a loop. Click at the coordinates, then re-read the page.
- Before any submit or destructive control, run one read-only check of what the click would act on.
- Refs go stale after a re-render: run find again right before each click. For a visited section, navigate to its URL instead of clicking the tab again.
- Do not act on repeated cards by index; each save re-renders the list. Find the card by its visible name and re-read after each step.
- A ref for a button can resolve to a group spanning every card. Pick the smallest container that holds exactly one wanted button.
- Keep each browser wait at 10 seconds or less per action.
- Scroll with the computer tool at scroll_amount 10 or less per call. A larger value is rejected with an input validation error. Split a long scroll into several calls and re-read the page after each one.

## Claude in Chrome not connected, or screenshot timeouts
- Do not report a live check as passed while no browser is paired. Label code-only checks as code-only and list every outstanding live check.
- Run the connection steps in order (confirm the listed browser is the one you drive, retry the list once, check the account, give the owner the exact fix). Screenshot timeouts, multi-browser selection, login redirects, and the Escape-key workaround are in references/chrome-extension-connection.md.
