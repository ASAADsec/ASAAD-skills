---
name: poll-event-cursor-no-skip
description: Use when polling event feeds that have a page size limit.
category: api-integration
---

Store the position of the last event actually processed, never the wall-clock time of the poll.

- Persist `cursor = (timestamp, id)` of the last handled event; use id as the tiebreaker for events sharing a second.
- Each tick: read the oldest events after the cursor in ascending order, up to the page cap, process them, then advance the cursor only to the last processed event.
- Never set the cursor to `now` after a capped read; that silently drops everything beyond the cap.
- If the API cannot sort ascending, narrow the time window and page from the oldest end.
- Before writing cursor logic, probe the real endpoint's boundary semantics on a live account. Do not assume: amoCRM `/api/v4/events` treated `filter[created_at][from]` as inclusive and `filter[created_at][to]` as EXCLUSIVE, and returned newest-first with no order parameter. Use `to = end + 1` to mean "up to and including end".
- A fake events client used in tests must model the same boundary semantics as the live API. Tests that pass against a fake with the wrong inclusivity prove nothing; a regression test must fail under the wrong assumption.
- Verify the live probe result before deploying; do not deploy cursor code on a subagent's unverified report.
- Keep backfill guards: on first enable, set the cursor to the current head and do not replay history.
- Put this in one shared helper and reuse it across consumers.
- A whole-base scan with a page cap (for example 200 pages of 250) must not report "done" when it stops at the cap. Save its own cursor (`updated_at`, then id) between ticks, keep going until the end, and report progress as "partial" until the cursor reaches the end.

Tests before trusting it: a burst larger than the cap is processed exactly once across several ticks; same-second ties are neither duplicated nor lost; a restart mid-burst resumes from the saved cursor; the backfill guard holds.
