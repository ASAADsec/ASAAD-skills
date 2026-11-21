---
name: browser-real-click-on-live-page
description: Use when a click on a live page does nothing or misfires.
category: browser-automation
---

# Real clicks on live pages

A `element.click()` from javascript_tool can report success and still do nothing: the page's handler may listen in another phase or on pointer events. Use a real pointer click at the element's visible centre.

- Before clicking, scroll the element into view and check it is visible (non-zero size, `offsetParent` not null). A ref to an off-screen control can land on a neighbouring field: the click opened nothing until the target was scrolled into view.
- If `.click()` reports ok but the UI does not change, do not retry it in a loop. Click with the computer tool at the element's coordinates, then read the page again.
- Give the click a moment to take effect, then confirm the result from the page text, not from the click call.
- Before any submit or destructive control, run one read-only check of what the click would act on.
- Refs go stale when the page re-renders (a tab bar redraws on each section change). Run `find` again right before each click. For a section already visited, navigate to its URL rather than clicking the tab again.
- Keep each browser `wait` at 10 seconds or less per action; split a longer wait into several actions.
