---
name: amo-guard-write-safety
description: Use when a guard reverts, notes or reopens amoCRM leads.
category: amocrm-automation
---

# amoCRM guards that write back: safety rules

A guard that reverts a stage move, adds a note, or reopens a task changes live customer records. Before deploying one, prove its trigger on live data and attribute every move correctly.

## Attribute each move by who made it
- Read the stage-change event's `created_by`, not the lead's last editor.
- `created_by` 0 means a robot, Digital Pipeline, Salesbot or an integration. Do not revert these by default; put robot handling behind a setting that is off by default.
- A user id means a human moved the card. Forward-only and no-skip rules apply to these only.
- Record our own writes (variant results, paylink stage move, triggers, the guard's own revert) so the guard never reverts itself in a loop.
- Read stage history from the event feed with a cursor. On first enable, set the cursor and do not judge the backfill.

## Check the premise before deploy
- Query live data for the exact field the guard reads, for example `result.text` on closed tasks, and count how many records would trigger. Ship only if the count matches the intent.
- Confirm attribution live: tally `created_by` over `lead_status_changed` events before trusting the rule.
- An API PATCH made by an agent or script is recorded with `created_by` 0 (robot). The guard does not revert robot moves, so a guard test that moves the deal by PATCH proves nothing. Make the move with a real click on the stage in the card, and check that the event shows the owner's user id before judging the guard.

## Open items
- Reopening a task through the API is not verified live. Treat it as untested until checked on the live account.
