---
name: amocrm-marketplace-publish-verify
description: Use when publishing or verifying the amoCRM widget build, or when creating the private test integration in amoCRM (widget.zip upload, scope checkboxes, confirmation code).
category: deployment
---

# amoCRM marketplace widget: publish and verify

Never assume which build is in moderation or live. Confirm it from the project history and the archive, then tell the user what was checked.

Moderation is a separate yes. A request to publish, verify or ship the widget does not authorize sending it to amoMarket moderation. Upload and withdraw requests («yukla», «otzyv qil») do not authorize «Отправить на проверку» either: the submit click needs a yes that names the version. The owner also wants a new archive tested on the tex private integration before it goes to moderation: on 2026-12-06, right after a 2.4.13 submission had gone through, the owner wrote «BRINCHI TEKSHIR KEYIN YUBORMAIZ» (test first, do not send after). Test on tex first, then ask for the yes. Stop before «Отправить на проверку» and ask for an explicit yes that names the version. The owner has stopped a moderation submission with «yoq moderatsiyaga meni ruxsatimsiz chiqarma» (do not send me to moderation without my permission), so the yes must come from the current conversation.

## Which build went to moderation

- Grep `HISTORY.md` for the submission entries (`amoMarket version`, `moderat`, `withdraw`) and open the card the submission used in `docs/amomarket/card_platforma_<ver>.md`.
- Read the archive actually built: `unzip -p dist/platform/public-ru/widget.zip manifest.json | grep '"version"'`.
- If the archive version differs from the version the submission names, stop and ask the owner before publishing. Publishing ships the moderated archive, not the newest build.
- Fixes made after the moderated version need a new moderation round. Say so explicitly.

## Visual review on tex before a moderation yes

- When a build changes how screens look (logo, icons, tabs, colours, borders), the owner wants a visual check before the moderation yes, not only a text or console check. The owner's words in this thread: «dizayn ko'rinishi gui ui/ux ga qarash kerak» (look at the design: GUI, UI/UX).
- Install the new archive on the tex test integration, then screenshot every screen that changed on the live tex page, in the theme the owner uses (the tex run was dark theme). Read each screenshot for contrast, overlaps with cards or deal rows, and leftover text. Send the screenshots to the owner with a short list of what still needs fixing.
- If the browser screenshot fails because the Chrome window is behind others, bring it to the front first (computer use), then screenshot again. Do not report a screen as checked until its screenshot exists.

## Card text before a moderation yes

- amoMarket moderation rejects the word «бесплатно» in Russian listing text. Write «тестовый период» (test period) for a free trial, and check the card, «Что нового» and the moderator text for it before asking for the yes.

- Before asking for the yes, check that the listing card (`docs/amomarket/card_platforma_<ver>.md`, plus its screenshots) matches the archive you are about to submit. Module counts, feature lists and the version are the usual drift.
- Example: a 2.0.0 build had 34 modules while the card still said 31. Update the card, or flag it as a required step, before naming the version to the owner.
- Report the mismatch to the owner. Do not submit the stale card.
- The card can sit in a separate technical account, not in the account you are logged into. In the MS PLATFORM episode the logged-in tex account showed another product's app (msolution_tgchat), while the card lived in the «msplatforma» technical account. Find the account from the docs before you look for the card, and name it in the report.
- The «Что нового» text must match the module prices in the code. Since 2.4.19 the «Описание после установки» carries no prices (owner, 2026-12-06: say the job each module takes off the manager's hands; prices are visible in the module catalog). Check the prices against the code before the moderation yes; a stale price is the same drift as a stale module count. The live test account can also show different prices than the code: on 2026-12-06 the tex catalog listed SLA $4 and repeat sales $4.50 while the code default was 9 for both. Read the price the server actually serves on the tex catalog page, find which one is right, and ask the owner before writing the card text.

## Publishing

- The agent may drive amoCRM's card page in the connected browser, but only after the moderation yes. Agent-side upload has reached amoMarket: on 2026-12-06 the browser upload of `widget.zip` answered 202 and the card showed «На проверке 06.12.2026 21:21» with the new version. Confirm the version on the card before reporting; the owner may still ask to upload by hand. Give the steps for «Опубликовать» and check that the listing appears on amoMarket.
- Before uploading the public archive, unzip it and check the version in `manifest.json` and the new feature's code in `script.js`. Only then ask for the moderation yes, and name the version the check confirmed.
- Archive file name: the form expects exactly `widget.zip`. A versioned name (`widget_2.0.3.zip`) produced «amoCRM не смог проверить архив» while the upload carried on. Put the built file in a folder named for the version, keep the name `widget.zip`, and hand over that path.
- Confirm an uploaded archive by byte size and by unzipping, not by searching its bytes. Version strings sit inside deflated data, so a grep over the raw zip returns false even for the right build. Compare the byte count with the local file and run `testzip` on the local copy. To check the archive the card actually serves, fetch its «Архив виджета» link from the logged-in tab (`fetch(href,{credentials:'include',cache:'no-store'})`) and compare `arrayBuffer().byteLength` with the local file. On 2026-12-06 both were 473254 bytes.

- The amoMarket gallery's first slide is rendered by the repo's slide script (`slides2.py` in `docs/amomarket`). After a module-count change, re-render it and upload it; the script falls back to JPEG above 300 KB, so check which format went up.
- After «Отправить на проверку», the card should show «На проверке <date>» with an «Отозвать» button, and «Что нового» should hold the text. Do not reload between filling the fields and submitting; re-check after the page reloads.
- Banner images that still show the old module count are not changed by a text update. List them as open items in the report.
- Uploading an archive to the test account's private integration (the custom-code field of the install form) is not amoMarket publishing. It needs no moderation yes, but name the account in the report and keep it marked as a test until the owner moves it.
- Wait for the user's confirmation before verifying anything.

## Server deploy does not update clients

- A widget change pushed to the server does not reach amoCRM customers. Customers load `script.js` from the zip listed on amoMarket, so a fix reaches them only after a new archive is published and moderated.
- In the report, separate the two: server deployed (true) and clients updated (false until the archive is published). Do not claim a fix reached customers because the server shows it.

## Activation defaults

- A newly activated account starts with every module off. Enable a module only when the owner picks it.
- A module the owner did not pick stays off after install or activation. Turn it on later, by hand, when the owner asks.

## Editing a version that is already in moderation

- The listing text of a version in moderation cannot be edited in place. Click «Отозвать» on that version first, then «Добавить версию» for a new one. The withdrawn version stays in the list as «Отозвана c <date> <time>»; the new draft gets its own id.
- The «Что нового» text belongs to the new version. Fill it after the archive upload and before submitting, then re-read the card text (name, description, module prices) against the archive.
- The form has a second text box, «Что нового (для модератора)» (`textarea[name=moderate_text]`). It is separate from the public «Что нового» and has no length limit shown. Fill it in the same pass. Set the value, dispatch input, change, keyup and blur events, then read `.value.length` back. It should tell the reviewer how to test the widget (a demo iiko account or a contact for one), not only what changed.
- A withdrawal resets the moderation queue. Say in the report that the version was withdrawn and resubmitted, and when.

## Private test integration: creating it in amoCRM

- Creating the tex private integration is a test step. It needs no moderation yes, but name the account in the report and keep it marked as a test.
- Redirect link: the app's install endpoint on the deployed host. Disable hook: its disable endpoint on the same host. Set the name and a plain description that carries the test marker.
- The form shows about eight scope checkboxes (for example `crm`, `notifications`, `files`, `files_delete`, `users_*`, `amma`). Tick only the scopes the widget actually calls. The 2026-12-07 MS IIKO widget needed `crm` alone. Read the final state back from the page (`input[name="scopes[]"]`, value and checked) before saving.
- Saving sends a 6-digit confirmation code to the account email. Stop there and ask the owner to read the code and enter it. Never type the code or the password yourself.
- Upload the widget icon and `widget.zip` from the fresh build folder. If the browser answers "only files this session is allowed to read can be uploaded", copy the file into the session scratchpad and upload from there, as in the next section.
- The install form's authorization code is single-use. If the token exchange answers 400, do not reuse the code and do not send a partial one: on 2026-12-08 a clipped code was sent and the exchange failed again. Delete the widget and reinstall for a fresh code, copying the full code from the page with javascript_tool instead of retyping it. Have the server log amoCRM's error body before the next try.
- If «Установить» gives no visible reply, read the page and the server log before clicking again. On 2026-12-08 the first click never reached the server.
- When you replay an install code by hand, do not put it in a URL query string. A GET with `?code=` writes the code into the server's access log. Send it in a POST body, mask it as `code=***` in every quote and log line, and treat a code that went into a URL as used.

## Archive upload from the browser (2026-11-22)

- The browser file upload worked when the archive was first copied into the session scratchpad and uploaded from there. The form answered 202, and the card then showed the archive link under «Архив виджета». Confirm that link on the card before reporting the upload as done.
- This does not change the moderation yes rule above: the owner must still name the version before the agent submits.
- Before uploading to the tex private integration, copy the archive from the fresh build folder (`dist/platform/private/widget.zip`) and compare its size with the build output. Do not reuse a file from an older scratchpad folder (e.g. a `priv-2.4.13` copy when the build is 2.4.19). After the save, read `script.js?v=` from the page and the server log `v=` counts; a page still on the old version is not the new build.

## Browser cache hides a new widget build

- The browser caches the widget script by its `?v=` query string. After a change, bump the version in the manifest and rebuild. A reload at the same version keeps running the old file.
- A normal navigation or F5 can keep the old runtime even after the bump, while the served script is already new. Hard-reload (Ctrl+Shift+R), then read `performance.getEntriesByType('resource')` and confirm a `plat/runtime` entry carries `v=<new version>`. Judge the change only after that check; a page still on the old `v=` is not testing the new build.
- After loading the live install window, read the browser console filtered to the script (`onlyErrors`, pattern `script\.js`). A `ReferenceError` names the version in the URL, which confirms the new file is the one running.
- `node --check` and the unit tests passed while the live widget threw `ReferenceError: $box is not defined`. A syntax check does not catch undefined names; only the loaded page does.
- Images the widget shows need their own version query too. After the 1.0.10 upload, an updated logo under the same path still showed the old picture until the widget referenced `logo_small.png?v=<version>`. Read the served `src` (`img.getAttribute('src')`) and `naturalWidth` from the settings page to confirm.
- In the install window, the save button («Загрузить интеграцию», class `js-save-integration`) and the archive input (`input[name=widget-archive]`) can be hidden. Find them by selector or `find`, then `file_upload`. Confirm the new build by fetching `script.js?v=<version>` with `cache:'no-store'` and checking a string only the new build contains. When several `/upl/<id>/widget/script.js` files are loaded (the tex account had three), check each one and match the new build's string; the first resource entry may belong to another widget. On 2026-12-08 the first match reported `marker: false`, and the MS IIKO build was the third file.

## Line endings before the build

- The moderation check rejects a widget script with CRLF line endings: `ERRORS (moderation would reject this): - script.js: CRLF line endings (must be LF)`. Python on Windows (`open(p,'w').write(...)`) writes CRLF, so an edit made that way can pass the unit tests and still fail the archive check.
- Before the build, count carriage returns in each edited widget file: `grep -c $'\r' platform/script.js` must print 0. Normalize with `sed -i 's/\r$//' <file>`.
- Check the committed copy too: `git show HEAD:<file> | grep -c $'\r'`. A CRLF commit makes the whole file show as changed, so normalize, then read `git diff --stat` for the real line count.

## Verify after install (server logs)

- `journalctl -u amo_report2 --since "<time>" --no-pager | grep -v OPTIONS | grep plat` — look for the install line with the account id, then `GET /amo/plat/me` and `/amo/plat/kb` returning 200.
- If the install line exists but no `/amo/plat/` requests follow, the open amoCRM tab is probably running the old widget. Ask the user to hard-reload (Ctrl+F5) or reopen amoCRM, then re-check the logs.
- The left menu item is drawn by amoCRM itself, so its presence does not prove the widget loaded. Only the server requests do.
- A private integration's widget script stays off the lead card until its settings window is saved. Click «Сохранить» in that window, then check the module registry on the lead card; on 2026-12-08 the widget appeared only after this save.
- amoCRM's own «Сохранить» in that window does not run the widget's settings save. Wire the widget's `onSave` to click its own save button so one click stores both. Confirm a single `POST /api/settings` in the server log after clicking amoCRM's button.
- The lead card's widget container may carry no id. Search the page's widget registry for the widget's code instead: an id check gave a false negative on 2026-12-07, when the widget was registered and running.
- Until the public listing is live, each client gets a private integration in its own amoCRM (see the 2026-11-14 entry in HISTORY.md).

## Public install with no left-menu item

- If the account has the widget installed and active but amoCRM draws no left-menu item, the client cannot reach the module. Reinstalling does not fix it, and a server deploy does not fix it.
- Fix in the widget, not the server: the public package must add its own menu button when the menu has no `/widget_page/<code>` link, and must not add one where amoCRM already shows its item. Ship it as a new archive version, with a test for the public build.
- Until that archive is uploaded and moderated, say the account stays without a menu entry. Do not claim it is fixed.

## Payment type on the listing (2026-12-08)

- For a paid app where the owner takes the subscription outside amoCRM, set «Тип оплаты» to «Внешняя оплата». «Бесплатно» on a paid widget is a wrong listing. Keep «Продавать через amoCRM» off in that case.
- The card text must state the same external price and trial as the code, then check it against the archive before the moderation yes.

## Listing card: gallery slots and secret screenshots (2026-12-08)

- Each gallery slot has its own file input (`input[type=file][name=tour_image]`). Uploading into an occupied slot replaces the picture already there. To add a picture, list the inputs with their `value` and slot caption, then upload into the one whose value is empty. Confirm the slot count afterwards.
- Gallery slides can show in a different order from the one intended. Check the order after the upload and name any difference in the report.
- Confirm each listing image by byte size against the local file, as with the archive.
- The «Ключи» tab shows the secret key in a modal when it is generated. Do not take screenshots while that modal is open. If one was taken, tell the owner and offer to rotate the key before the next install.
