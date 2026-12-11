---
name: amo-widget-queue-scenario-test
description: Use when testing amo lead queue or SLA live on tex.
category: live-testing
---

# amo-widget-queue-scenario-test

Directive: to prove a queue or timer module works on tex, create the real condition, wait for the scheduler, read the result from the API, then restore. Do not claim a live check from code reading or unit tests alone.

## Procedure

1. Record the baseline: active flags of the distribution managers and the target pipeline.
2. Queue case: switch every distribution manager to inactive, create a test lead in the pipeline via API, then wait at least two scheduler cycles. Check the cycle interval first. Read `/api/v4/leads/{id}` and `/api/v4/leads/{id}/notes?limit=20`. Expected: no responsible user assigned, lead still waiting, no SLA alert.
3. Reactivate the managers. Wait one cycle. Expect the lead to be assigned and a distribution note to appear.
4. Settings toggles: change the value, save, reload, confirm it persisted, then restore the original value.
5. Restore everything you changed before reporting.

## Pitfalls

- A lead still in the distribution queue must not run the first-response SLA clock. A timer that does is a bug. The clock starts when a manager is assigned, and the alert is charged to the current responsible.
- One cycle is not enough to judge queue behavior.
- Report what you observed on tex separately from what tests show. Say "not tested live" for anything you did not run.
