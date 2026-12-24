# Private test integration and install (amoCRM)

## Creating the integration
- It is a test step and needs no moderation yes. Name the account in the report and keep it marked as a test until the owner moves it.
- Redirect link: the app's install endpoint on the deployed host. Disable hook: its disable endpoint on the same host. Name and description carry a plain test marker.
- The form shows about eight scope checkboxes (`crm`, `notifications`, `files`, `files_delete`, `users_*`, `amma`). Tick only the scopes the widget calls. The 2026-12-07 MS IIKO widget needed `crm` alone. Read the final state back from `input[name="scopes[]"]` (value and checked) before saving.
- Saving sends a 6-digit confirmation code to the account email. Stop there and ask the owner to read and enter it. Never type the code or the password yourself.
- Upload the widget icon and `widget.zip` from the fresh build folder. If the browser says only files this session may read can be uploaded, copy the file into the scratchpad and upload from there.
- The save button («Загрузить интеграцию», class `js-save-integration`) and the archive input (`input[name=widget-archive]`) can be hidden. Find them by selector, then `file_upload`.

## Install code
- The install code is single-use. If the token exchange answers 400, do not reuse the code and do not send a partial one (2026-12-08: a clipped code failed again). Delete the widget, reinstall for a fresh code, and copy the full code with javascript_tool instead of retyping it. Log amoCRM's error body on the server before the next try.
- If «Установить» gives no visible reply, read the page and the server log before clicking again. On 2026-12-08 the first click never reached the server.
- Replaying a code by hand: send it in a POST body, never a GET `?code=` query, because the access log keeps URLs. Mask it as `code=***` in every quote and log line. Treat a code that went into a URL as used.

## Verify after install (server logs)
- `journalctl -u amo_report2 --since "TIME" --no-pager | grep -v OPTIONS | grep plat`. Look for the install line with the account id, then `GET /amo/plat/me` and `/amo/plat/kb` returning 200.
- Install line but no `/amo/plat/` requests: the open amoCRM tab runs the old widget. Ask the user to hard-reload (Ctrl+F5) or reopen amoCRM, then re-check.
- The left-menu item is drawn by amoCRM itself, so its presence does not prove the widget loaded. Only the server requests do.
- A private integration's script stays off the lead card until its settings window is saved. Click «Сохранить» there, then check the module registry on the lead card (2026-12-08: the widget appeared only after this save).
- amoCRM's own «Сохранить» in that window does not run the widget's settings save. Wire the widget's `onSave` to click its own save button, so one click stores both. Confirm a single `POST /api/settings` in the server log.
- The lead card's widget container may carry no id. Search the page's widget registry for the widget's code instead. An id check gave a false negative on 2026-12-07.
- Until the public listing is live, each client gets a private integration in its own amoCRM (see the 2026-11-14 entry in HISTORY.md).
