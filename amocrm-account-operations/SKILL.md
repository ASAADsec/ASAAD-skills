---
name: amocrm-account-operations
description: Use when changing amoCRM lead owners, triggers or tags.
category: crm-operations
---

# amoCRM account operations: measure and ask before changing owners or triggers

Measure the current state first, ask the owner for the rule, and add nothing automatic (distribution, trigger, or task) without an explicit answer.

## Lead ownership
- Count leads per responsible user in each pipeline (GET /api/v4/leads with a pipeline filter, grouped by responsible_user_id). Report both numbers before proposing anything.
- A new user has no role or group. Read the user list with role and group, confirm the new user's rights match the existing operator's, and say so.
- Ask how new leads are split: manual, round-robin trigger, or by channel. On the Usmonov project the owner chose manual and old leads stayed with the first operator.
- Sync-created contacts belong to the lead's responsible user, so a wrong owner also moves the tasks.
- After adding an operator, update the operator guide and name three owner to-dos: rename the account to a real name, agree the first-taker rule, confirm the guide scope.

## Triggers, tags and tasks
- Triggers only add. A tag trigger never removes older result tags; if one result must replace another, tell the owner or add an explicit removal step.
- amoCRM has no "on field change" trigger. Use a call-result tag as the signal.
- Do not create trigger-driven tasks unless the owner asked. Count open tasks before and after any cleanup and report both numbers.
- The "required for pipelines and stages" flag is enforced only in the UI. Tag triggers and the API bypass it, and a zero sum passes a filled check. Put a reminder on the lead instead.
- Message templates cannot be created through the API (integrations only). Add them in the UI and confirm they appear in the list.
- System won/lost stage names cannot be renamed via the API. List them as manual steps for the owner.
- A pipeline edit can detach a trigger. Re-check every trigger after a pipeline edit and report it as unverified until a real event fires it.
