---
name: amo-status-rule-recheck
description: Use when an amoCRM rule is keyed on a lead status.
category: amocrm-automation
---

# Re-check the trigger status at the moment of action

A rule that fires "on won" must test the lead's current status immediately before it writes. Testing only at the scheduled tick lets a sale reverted in the same minute still get a follow-up task.

1. For every action keyed on a status, read the lead's current `status_id` right before the write. If it is no longer the trigger status, stop and log a reason (for example `unwon`).
2. Apply the check only to rules that have no stage of their own. A rule triggered by "moved into stage X" is expected to fire after the lead moves on, so it stays unchanged.
3. Add a regression test for the reverted case (won, then back to an open stage in the same minute) that asserts no task is posted and the stop reason is logged, plus one stage-trigger case that must still act.
4. Record the live case in `docs/amomarket/QA.md` with the lead id and the stop reason, and the change in `HISTORY.md`.
