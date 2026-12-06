---
name: wait-for-background-jobs
description: Use when waiting on a background job to finish.
category: workflow
---

# Waiting on background jobs

The shell rejects `sleep N` chained in front of another command. Do not work around the block with shorter sleeps.

- Start long commands with `run_in_background: true`, then wait for the completion notification and read the output file once it finishes.
- To poll a condition, use Monitor with an until-loop, for example `until <check>; do sleep 2; done`.
- Keep the turn open until the job exits, then report its result.
