---
name: run-script-without-exec-bit
description: Use when a script fails with exit 126 or Permission denied.
category: shell-tooling
---

# Run a script through its interpreter when it is not executable

Exit 126 means the file exists but lacks the execute bit, so `./script` cannot start. Run it as `bash script` (or `python3 script`) in the same call instead.

- Pick the interpreter from the shebang or the file extension.
- Do not chmod the file as a workaround unless the user asked for the mode change.
- If the script must run directly from a hook or cron, set the mode in git (`git update-index --chmod=+x`) and tell the user.
