---
name: amo-self-write-echo-loop
description: Use when a polling amoCRM rule re-runs on its own writes.
category: amocrm-automation
---

# Self-write echo loops in amoCRM rules

A rule that polls leads and compares `updated_at` treats its own PATCH as a human edit, so it writes the same field again on the next tick. Fix it at the write path; do not refuse the formula.

1. Save the `updated_at` returned in the PATCH response (the `_embedded` entry `{id, updated_at}`) with the rule's per-lead state. On the next tick, skip a lead whose current `updated_at` is not newer than the saved value. Only a human edit re-runs the rule.
2. Add a per-(rule, lead) cooldown of 5 minutes. Stage rules, delayed rules and the incoming webhook share it; a repeated webhook answers `fired: 0`.
3. Compare the value as it is stored: date fields by the local (Tashkent) day, money fields by the whole number actually written. A value of 120.4 that is stored as 120 otherwise counts as changed on every tick.
4. Keep self-referencing formulas (`now()`, `[updated_at]`, "days since last edit") working. Do not refuse them on save.
5. Before deploying, probe tex with a real PATCH on one test lead and confirm the response carries `updated_at`. Do not rely on the docs or memory for this field.
