---
name: amo-widget-change-guards
description: Use when editing leadwatch responsible or deadline guards.
category: widget-development
---

# Background guards read amoCRM's change log, not a stored snapshot

Find who changed a lead from amoCRM's events (`/api/v4/events`), never from a map the widget kept on earlier ticks. A map only knows leads it has already seen, so a change made before deploy or between two ticks is silently missed. A live test on tex caught exactly that.

- Query `entity_responsible_changed` for leads with `filter[created_at][from]` set to the last tick. For each lead take the earliest event: `value_before` holds the owner to restore, `created_by` holds the actor.
- `created_by` 0 means a robot or integration (distribution, copies, our own revert). Never revert those, or the guard loops on itself.
- Skip actors listed in `exempt`. The first tick only records the baseline and reverts nothing.
- Revert with a PATCH on the lead, then add a note (`note_type: common`) in the account language.
- The deadline lock works the same way on the task `complete_till`. Live on tex: the old deadline came back about 81 seconds after the change, inside the 2-minute tick.
- Telegram lead notices show only the user's tags. Hide the service tags `notmerge`, `merged` and `dubl`.
- Prove a guard on tex with a real change made by a real user, following `amo-widget-live-test`. A fake-client unit test alone does not count.
