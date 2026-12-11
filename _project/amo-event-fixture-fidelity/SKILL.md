---
name: amo-event-fixture-fidelity
description: Use when amoCRM created_by or event fixtures are written.
category: testing
---

# Build amoCRM event fixtures from a real payload

Copy the field shape from a real amoCRM response, not from memory. A synthetic event without the field passes tests and fails live.

- Known fact: amoCRM returns `created_by = 0` for robot or automation-created events. A robot check filters on `0` alone.
- Before writing the fixture, fetch one real event from the account (read-only) and copy its fields.
- Add one test for a robot event (`created_by = 0`) and one for a human user id.
- Before shipping a change that alters counts, measure its effect on the account's last 7 days of real events, not only on the tests.
