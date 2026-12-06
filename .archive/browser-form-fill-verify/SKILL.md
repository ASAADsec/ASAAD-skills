---
name: browser-form-fill-verify
description: Use when a script must fill a React form in a browser.
category: browser-automation
---

# Fill React form fields by script, then read them back

Set controlled inputs through the native value setter and dispatch input and change events. Read every field back and compare it with the source before any submit click.

- Plain `el.value = x` changes the DOM but not React's state, so the field looks filled and submits empty. Use the prototype setter:
  ```
  const s = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
  s.call(el, text); el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true}));
  ```
  Use `HTMLInputElement.prototype` for single-line inputs.
- Pick the element by its placeholder or label text, never by position. Several fields can share one placeholder. Print the filtered list (index, placeholder, current length) first, fill by index, then print it again.
- Read back before submitting: compare each field's length and first 40 characters with the source file. Any mismatch means stop, not submit.
- A `javascript_tool` result that contains link hrefs with query strings comes back as `[BLOCKED: Cookie/query string data]` with nothing else. Return counts, booleans and text instead, and read visible text with `get_page_text`.
- After a session limit interrupts a multi-step page job, re-read the live page (tab list, then page text) and note which fields and uploads are already in place before acting. Do not trust the last step in the transcript.
- Confirm the outcome from the page after submit, not from the click. Reload only after the result is confirmed.
