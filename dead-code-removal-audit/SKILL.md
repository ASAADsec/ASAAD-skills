---
name: dead-code-removal-audit
description: Use when deleting dead, unused or unneeded code.
category: code-cleanup
---

# Dead-code removal audit

"No Python importer" does not mean "nothing runs it". Before you delete a file, class, script or folder:

1. Search every reference surface, not only language imports: scheduler and service units (systemd, cron, launchd), CI workflow steps, deploy and build scripts, packaging config, docs and rules files, and string-based lookups.
2. If anything outside the code still runs or builds the target, keep it, or repoint that caller first, and name the reference in your report.
3. Remove one group per commit, together with its tests, so each step reverts cleanly.
4. After each removal, run the full test suite and the linter. An import check alone is not enough.
5. In the report, list what you kept and the external reference that kept it, so the owner can decide the rest.
