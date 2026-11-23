---
name: live-change-safety
description: Use when testing on a live account or retiring a bot.
category: change-safety
---

# Change live systems only after reading, testing safely, and proving the replacement

Before changing or disabling anything live, read its current state, test where the test cannot hurt, and confirm the replacement runs. If any part cannot be read, leave the old thing on.

## Testing a rule on a live account or record

- Do not change a live account's settings to test a rule. Use a dedicated test user, test record or sandbox. If none exists, ask the owner before any change.
- If a change cannot be avoided: record the exact current value, make the single change, run the check and capture the result, restore the original and re-read it, then report the change and the restore.
- Restoring a whole backup file overwrites every change made since the backup. Restore only the fields you changed, after re-reading the live state.
- Admin accounts bypass deny rules, so a test run as an admin can pass for the wrong reason. Test as a non-admin, or switch the admin exemption off for the test and restore it afterwards: read, change, test, restore, re-read.
- Edits made through a browser form (not an API call) must end saved or discarded, and the tab closed. A page with unsaved changes blocks the close and leaves the test record half-edited. Restore through the API, re-read, then close the tab. If the close is refused, say so and name the unsaved field.
- Server-side rules can act after a delay. A test record moved against a rule may snap back about a minute later, so re-read it before concluding.
- Do not disable or delete another widget or rule until its rules have been read and copied into your own module. If they cannot be read, leave it on and report that.

## Retiring an old bot, notifier or widget

- List every rule, trigger and message the old automation carries. Confirm each one runs in the new place. Only then disable the old one.
- If any part cannot be read (locked settings, a protected window, a missing export), leave it enabled, name the unreadable part, and ask the owner for it. Do not disable on the assumption that the rest is covered.
- Report four counts: rules moved, rules verified running, rules unknown, and what stays enabled and why.
- Scheduled timers are outbound paths too. List every timer the old system registered (daily, weekly and monthly report jobs in the episode) and confirm each is deleted, not only paused, before reporting it as retired.
- Before the switch, check the new system's duplicate-send guard. It can still count the retired account as active and block or mis-route the new sends. Read the guard's data for that account.
- After the switch, read the server log for sends per group. The retired path must show zero, and the new path must show the expected count. A success message in the console is not proof.
- Cover every outbound path, not only the scheduled jobs: uninstall hooks, button and voice replies in client chats, callbacks, and widget web routes. A kill switch that stops the jobs but leaves a survey or a reply running still speaks to clients.
- A switch that answers "gone" on a route must let the owner's own sessions through (cabinet, admin). Before listing a route as retired, grep the front-end calls that hit it, and run one owner-session request to confirm it still works.
- Do not list a path as "kept" from a summary or a subagent report alone. Name the route or guard you checked and how you checked it.
- The one-time notice to clients goes out with the owner's approval of its text and its timing, in working hours unless the owner says otherwise, and before the switch changes behavior.

## Proving a rule change against live data without writing

- Before deploying a rule change, run the old rule and the new rule side by side over every live record in read-only mode (GET calls or a copy of the data). Write nothing to live records.
- Report counts across the full set, not a sample: records that give the same result under both rules, records that change, and each change the owner did not expect. Name the accounts that were read.
- Deploy only after the owner has seen those counts and agrees with the changes.
- A new settings shape (for example a new scheme or group of rules) can be tested on live data in memory: pass it as an argument to the compute function, leave the saved settings untouched, then GET the saved settings again and confirm they did not change. Report the in-memory result as a test, not as saved configuration.

## Tightening a live secret or config rule

- Before adding a minimum length, format or required character to a live secret (an API key, a token, a password salt), read the current value's length and shape from the live config without printing the value. A stricter rule can reject the existing secret on the next request and lock every user out.
- If the current shape cannot be read, do not add the rule. Leave the live check as it is, name the unknown, and ask the owner for the current length or a rotation window.
- Report the new rule only after confirming the existing secret passes it, and say which read showed that.

## Sending to a live group or chat through the GUI

- Before pressing send, read back the exact text in the input field with a zoomed screenshot. A clipboard paste can carry other content from earlier in the session.
- If the field shows anything other than the intended message, clear it and retype or re-paste, then re-check. Do not send and fix afterwards: a live group cannot take a message back.
- Send one test message to a test chat or test topic first. Confirm the real destination before sending to the live one.
