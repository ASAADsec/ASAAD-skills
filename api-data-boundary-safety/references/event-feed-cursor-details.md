# Event feed cursor: probe and test details

## Worked probe example (amoCRM `/api/v4/events`)

- `filter[created_at][from]` is inclusive.
- `filter[created_at][to]` is EXCLUSIVE.
- Results come back newest-first with no order parameter, so page from the oldest end using a narrowed window.
- To mean "up to and including end", pass `to = end + 1`.

Re-probe any endpoint on a live account; boundary semantics differ between APIs.

## Tests to run before trusting cursor code

- A burst larger than the page cap is processed exactly once across several ticks.
- Same-second ties are neither duplicated nor lost.
- A restart mid-burst resumes from the saved cursor.
- The backfill guard holds: first enable does not replay history.
