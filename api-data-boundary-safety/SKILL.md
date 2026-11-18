---
name: api-data-boundary-safety
description: Use when parsing text fields that may contain the separator, or polling paged event feeds that have a page size limit.
category: api-integration
---

# Keep external data boundaries exact

A wrong field count or a skipped page raises no error, so verify the boundary with real values before trusting the code.

## Text-protocol field separators

- Choose a separator that cannot occur in any field, or escape or reject it at write time.
- Test with a real value containing the separator, such as a job name `XAU/USD|45min`. Assert the exact field count the reader expects.
- Build the reader's test input in the same layout the live consumer receives. A fake with a different layout proves nothing.

## Polling paged event feeds

- Persist `cursor = (timestamp, id)` of the last event actually processed. Use id as the tiebreaker for events sharing a second.
- Each tick: read the oldest events after the cursor in ascending order, up to the page cap, process them, then advance the cursor only to the last processed event.
- Never set the cursor to `now` after a capped read. That silently drops everything beyond the cap.
- If the API cannot sort ascending, narrow the time window and page from the oldest end.
- Probe the live endpoint's boundary semantics before writing cursor logic. Do not assume inclusivity, and do not deploy cursor code on an unverified report.
- Test fakes must model the same boundary semantics as the live API. A regression test must fail under the wrong assumption.
- On first enable, set the cursor to the current head and do not replay history. Keep this logic in one shared helper.
- A whole-base scan with a page cap must not report "done" at the cap. Save its cursor between ticks and report "partial" until the end.

## Worked example: amoCRM events

- `/api/v4/events` treated `filter[created_at][from]` as inclusive and `filter[created_at][to]` as EXCLUSIVE, and returned newest-first with no order parameter. Use `to = end + 1` to mean "up to and including end". Probe these semantics on a live account before writing the cursor.
- Do not deploy cursor code on a subagent's unverified report of the endpoint.
- Keep the backfill guard: on first enable, set the cursor to the current head and do not replay history.

Tests before trusting a cursor: a burst larger than the cap is processed exactly once across several ticks; same-second ties are neither duplicated nor lost; a restart mid-burst resumes from the saved cursor; the backfill guard holds.

Test set, and the endpoint probe example: references/event-feed-cursor-details.md.
