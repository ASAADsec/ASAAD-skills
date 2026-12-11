---
name: amo-widget-no-native-dialogs
description: Use when amo widget code calls confirm() or alert().
category: widget-development
---

# Never use native browser dialogs in amo widget code

The amoMarket reviewer rejects any widget that calls `window.confirm`, `alert` or `prompt`. Version 4 was sent back for this.

- Confirm destructive actions inside the widget panel with a two-step control: the first click arms the button and changes its label, the second click performs the action.
- Grep the whole widget for `confirm(`, `alert(`, `prompt(` before every release. Comments that mention them are flagged too, so reword those.
- Add a regression test that fails if any of these names appears in script.js, then run the widget tests before building the archive.
- After changing script.js, bump the version, rebuild the archive, and check that the uploaded archive contains the new code before submitting for review.
- A refused action (a blocked stage move, a failed save) must state its reason inside the widget panel and near the control, in the account language. An inline line the user can miss does not count. Native dialogs stay banned, so use the panel for the message.
