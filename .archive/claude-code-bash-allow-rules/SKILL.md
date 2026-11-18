---
name: claude-code-bash-allow-rules
description: Use when adding a permanent Claude Code Bash allow rule.
category: setup
---

# Narrow Bash allow rules in Claude Code

Add permanent Bash allow rules only for the exact command prefixes the user named. Never allow a wildcard over the host, the shell, or the deploy target.

1. Read the user's rules first. If they say `allowedTools` lives in `~/.claude.json`, follow that. In the session that produced this note, the rule that worked was `permissions.allow` in `~/.claude/settings.json`.
2. Copy the file to a `.bak` name before editing.
3. Add one `Bash(<exact prefix>)` entry per command. Skip entries already in the list. Write JSON with `indent=2` and `ensure_ascii=False`.
4. Read the file back and print the allow list.
5. Confirm with the next matching command: a PreToolUse hook returning `{"permission":"allow"}` and a decision source of `user_permanent` means the rule is live. A classifier can still block a command; report that and do not retry through another route.
6. A rule removes the permission prompt only. It does not replace any owner-approval gate the project's own skill sets. Never add the dangerously-skip-permissions flag.
7. A classifier that blocks a gate (for example, marking unverified CI commits green, or bypassing a required check) is not cleared by the user's word alone. Do not retry through another command or route. Ask the user to approve the exact command, then add a narrow `Bash(<exact prefix>)` rule for that one command and rerun it. Name in the reply which command is now permanently allowed.
