---
name: mirror-sync-dry-run-first
description: Use when a mirror/robocopy /MIR sync would delete files.
category: deployment
---

# Dry-run a mirror sync before it runs

Directive: a mirror copy that deletes is destructive to the side it writes into. List its deletions first and run it only after you have read that list.

- Run the sync in list-only mode first: robocopy with `/L`, rsync with `--dry-run --delete`. Read every line that marks a deletion.
- Count the deletions. If any destination file is one you did not put there, stop. A destination written from another machine holds that machine's work, and a one-way mirror deletes it on the next run.
- For a shared destination, prefer an add-only copy (robocopy without `/MIR` or `/PURGE`). Remove a file only by a separate, named decision.
- `/XD` (or the equivalent exclude) stops a folder from being copied and purged alike. Say which effect you intended.
- After the real run, compare file counts on source and destination and report both numbers.
