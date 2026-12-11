---
name: chrome-extension-live-check
description: Use when Claude in Chrome is not connected, a screenshot times out, or a live click misfires.
category: browser-automation
---

# Live browser checks: connection, screenshots, real clicks

A live browser check cannot run while no browser is paired. Do not report it as passed.

0. First check whether the one listed browser is the one you are already driving. Run javascript_tool with `navigator.userAgent` and `navigator.brave`. If the listed browser matches, it is connected and the fault is elsewhere. Do not ask the owner to click Connect again.
1. Call the browser-list tool once more after a short pause; a transient failure clears up on retry.
2. If it still returns no browsers, check the account: the extension and the app must be signed in with the same account. A mismatch looks like a paired-but-empty list.
3. Tell the user the exact fix: sign out in the extension, sign in with the app's account, open the side panel once, then ask to retry.
4. Continue with code-level checks in the meantime and label them as code-only. List every live check still outstanding.
5. If a screenshot times out (CDP `Page.captureScreenshot`), first open a fresh tab with tabs_create_mcp and screenshot there: the old tab can be frozen while the window is fine. Close the frozen tab afterwards. Only if a fresh tab also times out is the window in the background or minimized: ask the owner to bring the Chrome window forward and leave it alone, and verify through DOM text (innerText) in the meantime. Do not retry the same tab in a loop. When a screenshot still times out, read the state from the page instead: `innerText` from javascript_tool, and `read_network_requests` for the requests that matter. A zoomed screenshot with `save_to_disk` fails the same way, so do not keep retrying it. When two browsers are paired, a screenshot works only in the browser that owns the active tab; check which one that is. If the screenshot shows a different app's window (for example a Tex SMS page), the owner's browser is behind it: select that browser and have the owner bring its window forward, because the screenshot captures only the foreground window. Call list_connected_browsers, then select_browser for the browser the owner has open (in this episode the owner's Brave, not Chrome), then tabs_context_mcp and screenshot there. A screenshot that fails in one browser can succeed in the other; do not conclude the window is backgrounded until the selected browser has also failed.
6. After the fix is given, poll the browser list at most once per owner reply. When the owner says it is connected or asks to recheck, run the list once and continue; do not re-diagnose or re-poll between replies. The owner's signal is the trigger, not a timer.
7. For structured data in a logged-in single-page app, read it from the tab instead of screenshots: javascript_tool with a same-origin `fetch` to the app's own JSON endpoints, sent with the header the app itself uses (for amoCRM: `X-Requested-With: XMLHttpRequest`), then `.json()`. Element refs that report `(off-screen)` must be scrolled into view (`scroll_to`) before `left_click`; a click on an off-screen ref can silently miss.
8. browser_batch has no `key` action. A batch step `{"name":"key","input":{"action":"key","text":"Escape"}}` fails with `unknown tool "key"` and aborts the rest of the batch. To press Escape or any key, dispatch the event from javascript_tool instead: `document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',keyCode:27,bubbles:true}))`.
9. A navigate that lands on a `/login` URL (or a login form) means the controlled browser profile is not signed in to that site, even when the browser itself is connected. Do not conclude the site is down or that the check failed. Tell the owner that this browser needs a login to that site, ask them to sign in there, then navigate again once they reply. Do not type credentials yourself.
10. When a page reads a modal-driven flow in one pass (for example a popup that stays open after each item), the readings bleed into each other. Reload or re-open the page for each item and read it alone before moving to the next.
11. When tabs_context_mcp or browser_batch returns `Claude in Chrome is not connected` with `toolCallFailureCause: no_extension_selected`, the extension is paired to a browser other than the one the owner is using (for example Brave, not Chrome). Do not keep calling browser tools in a loop. Ask the owner to open their browser and connect the extension there, then wait for their reply. After the reply, call tabs_context_mcp once with `{"createIfEmpty": true}`; a returned `availableTabs` list means the connection is live.
12. When probing many repeated cards on one page (for example a settings grid where each card has its own «Настроить» button), do not climb a fixed number of ancestors from the button and check its text: the ancestor can wrap the whole grid, so every card reads as the same one. Climb until the ancestor contains exactly one action button, then read the heading from that card. After opening each form, read its heading from the form itself; a text slice taken after `← Назад` can still show the previous form's heading, and then every probe reports the same name.
13. A javascript_tool loop that opens and checks many items can exceed the tool timeout and lose the whole run. Store results on `window`, run them in chunks of about 10 items per call, and read the stored array at the end.
15. If a browser action (file_upload, click, navigate) answers "target tab is outside the session's tab group", the tab id is stale. Re-list with tabs_context_mcp, then act on a tab from that list, or open a new one with tabs_create_mcp. Do not reuse the old id.
16. A screenshot that shows another app's window means that window covers the tab. Bring the browser window forward with computer-use before the next screenshot, then verify the widget version from the page (`performance.getEntriesByType('resource')`), not from the screenshot alone.
14. Verify a click on an amoCRM custom select with a real `left_click` on the ref, not a dispatched event. The page's own handlers and the widget's capture-phase listener can behave differently, and a real click is the only proof the list opens and its search field works.
17. A javascript_tool result that includes a URL with a query string can come back as `[BLOCKED: Cookie/query string data]`, even when the code only reads page text. Do not return `location.href` or raw text that carries query parameters; read the specific element text instead, or use a screenshot. Also, browser_batch can be moved to the background when the owner sends a message mid-run. Keep batches short, and read the result from the task notification rather than re-running the batch.

## File uploads

- `file_upload` rejects a single file over about 10 MB, and a batch totalling over about 10 MB fails too. One file per call under the limit works.
- Do not split, compress or re-encode a file to get it under the limit. Tell the owner which file goes where and have them upload the original.
- Assigning a File through DataTransfer to a site's file input left the input empty in one case. Do not count that as an upload; check the page's own preview or the input's value after any upload.

## Real clicks on live pages

- `element.click()` from javascript_tool can report success and still do nothing, because the handler listens in another phase or on pointer events. Use a real pointer click at the element's visible centre.
- Before clicking, scroll the element into view and check it is visible (non-zero size, `offsetParent` not null). An off-screen ref can land on a neighbouring field.
- If `.click()` reports ok but the UI does not change, do not retry it in a loop. Click at the element's coordinates, then read the page again.
- Confirm the result from the page text after a moment, not from the click call.
- Before any submit or destructive control, run one read-only check of what the click would act on.
- Refs go stale when the page re-renders. Run `find` again right before each click; for a section already visited, navigate to its URL.
- Keep each browser `wait` at 10 seconds or less per action.
- A wheel `scroll` on a virtualized grid (Ads Manager tables and similar) can report success while the columns stay put. Drag the horizontal scrollbar instead: `left_click_drag` along its track, then screenshot or read the text again. Columns that stay hidden after a scroll call are not missing data; re-check after the drag.
- Tabs opened for a task are yours to clean up: close each with tabs_close_mcp before you finish, unless the owner asked to keep it open.
- Do not act on repeated cards by index: each save re-renders the list and the indices shift. Find the card by its visible name and re-read the page after each step.
- A button ref can resolve to a parent group spanning every card. Pick the smallest container whose text holds exactly one wanted button, and check its name matches the row you mean.
