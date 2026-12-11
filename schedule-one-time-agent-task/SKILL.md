---
name: schedule-one-time-agent-task
description: Use when scheduling a browser or connector task.
category: scheduling
---

# Scheduled agent tasks that use a browser or connectors

A task created in a session without a saved permission mode runs in the default mode and may pause to ask. Each run also starts with no memory of the conversation.

- Write the prompt to stand alone: the account or property, the tool family to use, the exact checks in order, the output language, and what to do if a connector is not connected (report it; do not sign in).
- If the task is read-only, say so and list what it must not change.
- A run that needs the browser stops at Chrome's permission prompt when no one is there, and then nothing is checked. Do not schedule a browser check unattended: run it live in the session, or tell the user to click "Run now" once so the approval is stored before the first scheduled run.
- Tell the user: click "Run now" once in the app to pre-approve the tools. Approvals granted during a run are stored on the task and reused on later runs.
- Report the fire time with its timezone.
- Scheduled tasks run only while the app is open; a due task that was missed runs on next launch.