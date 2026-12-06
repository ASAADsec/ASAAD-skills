# Claude in Chrome: connection and screenshot failures

A live browser check cannot run while no browser is paired. Do not report it as passed.

1. First check whether the one listed browser is the one you already drive: run javascript_tool with `navigator.userAgent` and `navigator.brave`. If it matches, the connection is fine and the fault is elsewhere. Do not ask the owner to click Connect again.
2. Call the browser-list tool once more after a short pause. A transient failure clears on retry.
3. If it still lists no browsers, check the account: the extension and the app must be signed in with the same account. A mismatch looks like a paired-but-empty list.
4. Give the owner the exact fix: sign out in the extension, sign in with the app's account, open the side panel once, then ask to retry.
5. Continue with code-level checks meanwhile and label them code-only. List every live check still outstanding.
6. Screenshot timeout (CDP Page.captureScreenshot): open a fresh tab with tabs_create_mcp and screenshot there; close the frozen tab afterwards. If a fresh tab also times out, the window is backgrounded or minimized: ask the owner to bring Chrome forward and leave it alone, and verify through innerText meanwhile. Do not retry the same tab in a loop. A zoomed screenshot with save_to_disk fails the same way.
7. With two paired browsers, a screenshot works only in the browser that owns the active tab. If the screenshot shows another app's window, the owner's browser is behind it: call list_connected_browsers, select_browser for the browser the owner has open, then tabs_context_mcp and screenshot there. Conclude the window is backgrounded only after the selected browser also fails.
8. After the owner gives the fix, poll the browser list at most once per owner reply. Do not re-diagnose or re-poll between replies.
9. For structured data in a logged-in single-page app, read the JSON endpoints from the tab: javascript_tool with a same-origin fetch that sends the header the app uses (for amoCRM: `X-Requested-With: XMLHttpRequest`), then `.json()`.
10. Off-screen refs (`(off-screen)`) must be scrolled into view (scroll_to) before left_click.
11. browser_batch has no `key` action; a batch step with action key fails with `unknown tool "key"` and aborts the batch. To press Escape, dispatch it from javascript_tool: `document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',keyCode:27,bubbles:true}))`.
12. A navigate that lands on a /login URL means the controlled profile is not signed in to that site, even when connected. Tell the owner to sign in there; do not type credentials yourself.
13. Modal flows that stay open between items bleed readings into each other. Reload or reopen the page per item and read each one alone.
14. `Claude in Chrome is not connected` with toolCallFailureCause no_extension_selected means the extension is paired to another browser. Stop the browser-tool loop, ask the owner to connect the extension in the browser they use, wait for the reply, then call tabs_context_mcp once with createIfEmpty true.
15. On a settings grid of repeated cards, do not climb a fixed number of ancestors: climb until the ancestor holds exactly one action button, then read that card's heading. Read each form's heading from the form itself.
16. A javascript_tool loop over many items can exceed the tool timeout and lose the run. Store results on window, run about 10 items per call, read the stored array at the end.
17. Verify an amoCRM custom select with a real left_click on the ref, not a dispatched event; only a real click proves the list opens and its search works.
