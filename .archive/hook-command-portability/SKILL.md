---
name: hook-command-portability
description: Use when writing Claude Code hook commands in settings.
category: claude-code-config
---

# Hook commands must run under plain sh

Hook commands run through `/bin/sh -c`. On Debian-family systems that is dash, so bash-only syntax fails. `disown` is the common case: `... & disown; exit 0` prints `disown: not found` on every session end, even when the exit code is 0, so the failure stays hidden.

- Background a job with `nohup <cmd> >log 2>&1 </dev/null &`, and drop `disown`. `setsid` is the other option.
- Test the exact command string with `sh -c '<command>'` before saving it to settings.
- Check the hook's stderr after the first real session end, not only its exit code.
