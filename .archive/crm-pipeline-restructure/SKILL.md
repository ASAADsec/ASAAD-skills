---
name: crm-pipeline-restructure
description: Use when bulk-moving amoCRM leads, stages or pipelines.
category: crm-operations
---

# Restructure CRM pipelines by API, verify by re-reading

Make each bulk CRM change through the API, then re-read it through the API before reporting it done. Use the browser UI only for what the API cannot do.

- Snapshot first: write each lead's pipeline and status ids to a file in the project before changing anything. A browser localStorage backup is invisible to the next session.
- Archive, don't delete: rename the old pipeline to an archive and move its open items before retiring any stage.
- Move in batches, then count to zero: after each step, confirm the source holds no items before starting the next step.
- Name the limits up front: stages the API cannot rename go to the owner as manual steps.
- Report what was not tested: a bot or trigger that is configured but was never fired by a real event is reported as configured and unverified.

"Saved" in the UI is not the bar; a clean re-read through the API is.
