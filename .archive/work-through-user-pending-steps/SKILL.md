---
name: work-through-user-pending-steps
description: Use when user does a manual step; keep working the rest.
category: workflow
---

# Keep working while the user does a manual step

- When the user takes a step onto themselves, do not stop the whole task. Continue every item that does not depend on that step.
- For open questions the user did not answer, take the safest default (one that cannot damage live data or send messages), implement it, and list each choice with its reason in the final report so it can be reversed.
- Never invent the result of the pending step. Mark only the dependent items as waiting, and name the exact input needed.
- Still stop and ask for: money-spending or irreversible actions, publishing or deploying to live systems, and anything that bypasses a protection gate.
- Report only what was observed: "staged" or "pushed" is not "working". Verify live state before saying a feature works.
