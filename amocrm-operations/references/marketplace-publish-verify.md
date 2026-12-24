# amoMarket widget: moderation, publish and verify details

## Which build went to moderation
- Grep HISTORY.md for `amoMarket version`, `moderat` and `withdraw`. Open the card the submission used at `docs/amomarket/card_platforma_VERSION.md`.
- Read the archive actually built: `unzip -p dist/platform/public-ru/widget.zip manifest.json | grep '"version"'`.
- If the archive version differs from the version the submission names, stop and ask the owner. Publishing ships the moderated archive, not the newest build.
- Fixes made after the moderated version need a new moderation round. Say so explicitly in the report.

## Moderation yes
- The owner's yes must come from the current conversation and name the version. Owner words on record: «yoq moderatsiyaga meni ruxsatimsiz chiqarma» (do not send me to moderation without my permission).
- Owner rule from 2026-12-06: test the new archive on the tex private integration first («BRINCHI TEKSHIR KEYIN YUBORMAIZ»). Then ask.
- Stop before the «Отправить на проверку» click.

## Visual review before a moderation yes
- When a build changes how screens look (logo, icons, tabs, colours, borders), the owner wants a visual check, not only a text or console check.
- Install the archive on the tex test integration. Screenshot every changed screen on the live tex page in the dark theme the owner uses. Read each one for contrast, overlaps with cards or deal rows, and leftover text. Send the screenshots with a short fix list.
- If the screenshot fails because the Chrome window is behind others, bring it forward with computer use and screenshot again. A screen is not checked until its screenshot exists.

## Card text and listing
- amoMarket moderation rejects the word «бесплатно» in Russian listing text. Write «тестовый период» for a free trial. Check the card, «Что нового» and the moderator text.
- The card must match the archive: module counts, feature lists, version. Example: a 2.0.0 build had 34 modules while the card said 31. Update the card or flag it, and never submit a stale card.
- The card can sit in a separate technical account, not the one logged in. Find the account from the docs first and name it in the report.
- «Что нового» must match the module prices in the code. Since 2.4.19 «Описание после установки» carries no prices. The live tex catalog can show different prices from the code (2026-12-06: SLA $4 and repeat sales $4.50 on the catalog, code default 9 for both). Read the price the server serves, then ask the owner before writing card text.
- Paid app with billing outside amoCRM: set «Тип оплаты» to «Внешняя оплата» and keep «Продавать через amoCRM» off. «Бесплатно» on a paid widget is a wrong listing.
- «Что нового» belongs to the new version. Fill it after the archive upload and before submitting, then re-read the card text against the archive.
- Moderator text: the textarea `textarea[name=moderate_text]` is separate from the public «Что нового» and shows no length limit. Set the value, dispatch input, change, keyup and blur events, then read `.value.length` back. It should tell the reviewer how to test the widget (a demo iiko account or a contact for one).
- Gallery: each slot has its own file input (`input[type=file][name=tour_image]`). Uploading into an occupied slot replaces the picture. List the inputs with their value and caption, upload into an empty one, confirm the slot count, check the order, and confirm each image by byte size.
- The «Ключи» tab shows the secret key in a modal when generated. Take no screenshot while it is open. If one was taken, tell the owner and offer to rotate the key before the next install.
- Banner images with the old module count are not changed by a text update. List them as open items.
- The amoMarket first slide is rendered by `slides2.py` in `docs/amomarket`. After a module-count change, re-render and upload it. The script falls back to JPEG above 300 KB, so check which format went up.

## Archive file, checks and upload
- The form expects exactly `widget.zip`. A versioned name (`widget_2.0.3.zip`) produced «amoCRM не смог проверить архив». Put the build in a folder named for the version and keep the name `widget.zip`.
- Before the yes, unzip the archive: check the `manifest.json` version and the new feature's code in `script.js`. Name the version the check confirmed.
- Confirm an uploaded archive by byte size and by unzipping. Do not grep the raw zip: version strings sit in deflated data. Run `testzip` on the local copy. To check the archive the card serves, fetch its «Архив виджета» link from the logged-in tab with `fetch(href,{credentials:'include',cache:'no-store'})` and compare `arrayBuffer().byteLength` with the local file (2026-12-06: both 473254 bytes).
- Copy the archive from the fresh build folder (`dist/platform/private/widget.zip`) and compare its size with the build output. Never reuse an older scratchpad copy (a `priv-2.4.13` copy when the build was 2.4.19).
- If the browser answers «only files this session is allowed to read can be uploaded», copy the file into the session scratchpad and upload from there. That upload answered 202 on 2026-11-22.
- Line endings: the moderation check rejects CRLF in `script.js`. Before the build run `grep -c $'\r' platform/script.js`; it must print 0. Normalize with `sed -i 's/\r$//' FILE`. Check the committed copy with `git show HEAD:FILE | grep -c $'\r'`, then read `git diff --stat` for the real line count. Read and write files with `newline=""` so endings survive.

## Publishing (only after the yes)
- The agent may drive the card page in the connected browser after the yes. Browser upload of `widget.zip` answered 202 on 2026-12-06 and the card showed «На проверке DATE» with the new version. Confirm the version on the card before reporting, because the owner may upload by hand.
- Give the steps for «Опубликовать» and check the listing appears on amoMarket.
- After «Отправить на проверку» the card should show «На проверке DATE» with an «Отозвать» button and the «Что нового» text. Do not reload between filling the fields and submitting. Re-check after the page reloads.
- Wait for the user's confirmation before verifying anything.

## Editing a version already in moderation
- Its listing text cannot be edited in place. Click «Отозвать» on that version first, then «Добавить версию». The withdrawn version stays listed as «Отозвана c DATE TIME» and the new draft gets its own id.
- A withdrawal resets the moderation queue. Say in the report that the version was withdrawn and resubmitted, and when.

## Server deploy does not update clients
- Customers load `script.js` from the zip listed on amoMarket. A server deploy does not reach them.
- In the report separate: server deployed (true) and clients updated (false until the archive is published and moderated). Never claim a fix reached customers because the server shows it.
- A public install with no left-menu item cannot be fixed by reinstalling or by a server deploy. Fix it in the widget: add the menu button only where amoCRM shows no `/widget_page/CODE` link. Ship a new archive version with a test for the public build. Until it is moderated, say the account stays without the entry.

## Activation defaults
- A newly activated account starts with every module off. Enable a module only when the owner picks it, and only by hand when asked later.

## Browser cache hides a new widget build
- The browser caches the widget script by its `?v=` query. Bump the version in the manifest and rebuild. A reload at the same version keeps the old file.
- A normal navigation or F5 can keep the old runtime. Hard-reload (Ctrl+Shift+R), then read `performance.getEntriesByType('resource')` and confirm a `plat/runtime` entry carries `v=NEW_VERSION`.
- Read the console filtered to the script (`onlyErrors`, pattern `script\.js`). A `ReferenceError` names the version in the URL.
- `node --check` and unit tests passed while the live widget threw `ReferenceError: $box is not defined`. Only the loaded page catches undefined names.
- Images need their own version query: `logo_small.png?v=VERSION`. Read `img.getAttribute('src')` and `naturalWidth` from the settings page to confirm.
- When several `/upl/ID/widget/script.js` files load (the tex account had three), check each for the new build's string. On 2026-12-08 the first match reported `marker: false`; the MS IIKO build was the third file.
