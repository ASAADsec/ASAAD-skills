---
name: amocrm-trigger-tag-task-limits
description: Use when setting amoCRM triggers, tags or auto-tasks.
category: crm-operations
---

# amoCRM triggers: check their limits, and do not auto-create tasks by default

Before adding a trigger, confirm what it can and cannot do. Do not add a trigger that creates tasks unless the owner asked for it.

- Triggers only add. A tag trigger adds its tag and never removes older result tags, so a lead keeps every tag it ever got. If one result must replace another, tell the owner or add an explicit removal step.
- amoCRM has no "on field change" trigger. Use a call-result tag as the signal instead.
- Tasks from triggers pile up fast. Ask before creating any. If a backlog exists, count open tasks before and after cleanup and report both numbers.
- The "required for pipelines and stages" flag is enforced only in the UI. Tag triggers and the API bypass it, and a zero sum passes a "filled" check. Add a reminder on the lead rather than trusting the flag.
- Message templates cannot be created through the API, which accepts integrations only. Add them in the UI, then confirm they appear in the list.
- System won/lost stage names cannot be renamed via API. List them as manual steps for the owner.
- A trigger can detach when the owner edits its pipeline. Re-check every trigger after a pipeline edit, and report it as unverified until a real event fires it.
