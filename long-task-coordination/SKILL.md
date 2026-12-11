---
name: long-task-coordination
description: Use when waiting on a background job or a long task, or when a background agent stopped after a session restart.
category: workflow
---

# Long tasks: wait on the job, keep the user posted

Never chain `sleep N` in front of another command. Wait for the job's completion, and send a progress line while tool calls run.

## Waiting on background jobs

- The shell rejects `sleep N` chained before another command. Do not work around the block with shorter sleeps.
- A standalone long sleep is blocked too (`Start-Sleep 170` alone). Poll with Monitor or run_in_background instead.
- In the browser, do not chain 25-second setTimeout waits inside javascript_exec. The auto-mode classifier denied such a batch as undermining oversight. Use short waits and re-read the page state each time.
- Start long commands with `run_in_background: true`, then wait for the completion notification and read the output file once it finishes.
- To poll a condition, use Monitor with an until-loop: `until <check>; do sleep 2; done`.
- Keep the turn open until the job exits, then report its result.

## Progress during long tool runs

- After several tool calls with no text, send one short line in the user's language: what you are doing now and what is left. One or two sentences.
- At each finished step, send its result (passed, failed, which file changed).
- Do not wait for the user to ask "what is happening?". The final report replaces the progress lines.

## Background agents after a session restart

- A background agent that was running when the session ended comes back as `stopped` with no completion record. Its work may already be committed.
- Before relaunching it, check its worktree: `git log --oneline <base>..HEAD` and `git status --short`. Commits on the branch are partial progress; keep them.
- Resume the same agent with SendMessage and state what is already committed and what remains, instead of starting the task over.
- Tell the owner which commits existed and which were resumed. Do not call the task lost until the worktree has been checked.
