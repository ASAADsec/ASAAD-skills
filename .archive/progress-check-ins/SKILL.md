---
name: progress-check-ins
description: Use when a long task runs many tool calls with no reply.
category: communication
---

# Give a short progress line during long tool runs

When a task has run several tool calls with no text to the user, the user cannot tell whether it is moving. Before the next tool call, send one short line in the user's language: what you are doing now and what is left. One or two sentences.

- At each finished step, send a line with its result (passed, failed, which file changed).
- Do not wait for the user to ask "what is happening?" or for a reminder.
- When the task ends, the final report replaces the progress lines.
