---
name: claude-code-configuration
description: Use when adding a Claude Code allow rule, second account, local MCP server, or plugin marketplace.
category: setup
---

# Claude Code local configuration: permission rules and extra accounts

Change one setting at a time: back the file up first, then read it back. Never widen a permission beyond the exact command the user named.

## Permanent Bash allow rules

1. Read the user's rules first. If they say where `allowedTools` lives, follow that. In one session the rule that worked was `permissions.allow` in `~/.claude/settings.json`.
2. Copy the file to a `.bak` name before editing.
3. Add one `Bash(...)` entry per exact command prefix, for example `Bash(npm test)`. Skip entries already present. Write the JSON with indent 2 and `ensure_ascii=False`.
4. Read the file back and print the allow list.
5. Confirm with the next matching command. A PreToolUse hook returning `{"permission":"allow"}` with decision source `user_permanent` means the rule is live. A classifier can still block; report that and do not retry through another route.
6. A rule removes only the permission prompt. It does not replace an owner-approval gate the project's own skill sets. Never use the dangerously-skip-permissions flag.
7. A classifier-blocked gate (for example marking unverified CI commits green, or bypassing a required check) is not cleared by the user's word alone. Ask the user to approve that exact command, add a narrow rule for that one command, rerun it, and name it in the reply.

## Second account via CLAUDE_CONFIG_DIR

Rule: one config folder per account. Point the session at the folder, then log in. Never log a second account into the default folder.

1. Create a dedicated folder, for example `.claude-second` under the user profile: `New-Item -ItemType Directory -Force` on that path.
2. Set the variable for this session, single-quoted and with the full path: `$env:CLAUDE_CONFIG_DIR = '...'`.
3. Echo the variable and check the path before logging in.
4. Run `claude auth login`, finish in the browser, and check that the account email in the output is the one you meant.
5. Plugins are per account. In the same window, with the variable set, run `claude plugin marketplace add owner/repo`, then `claude plugin install plugin@marketplace`. For the default account, run `Remove-Item Env:CLAUDE_CONFIG_DIR` first.
6. To give the second account the same MCP servers, copy only the server list into its config after backing it up. Never copy account data.

Pitfalls:

- Commands copied from chat can garble. A pasted variable line set nothing useful and logged into the wrong folder. Retype it by hand and echo it.
- If install says the plugin is not found in the marketplace and the local copy may be stale, run `claude plugin marketplace update MARKETPLACE` in that same folder, then install again. The fault was the stale copy, not the name.
- Run plugin setup from a normal PowerShell window, not from a chat tool. Restart the Claude app fully afterward so each account picks up its plugins.
- Sharing one skills tree across accounts: back up the second account's existing skills folder, then replace it with a junction to the shared repo's skills folder. Point the sync script at that account with its config-folder parameter (`-ConfigDir`) so the account's session-start and stop hooks run against the same repo.
- Syncing more than skills (Windows, checked 2026-12-08): back up each folder you replace with an `.eski-<stamp>` suffix, then junction the `plugins` and `projects` folders to the primary profile, and link `CLAUDE.md` (symlink, or a copy if symlinks are refused). Merge any colliding project folder with a non-overwriting robocopy (see robocopy-merge-without-overwrite) rather than replacing it. `settings.json` can only be a copy: it goes stale when the primary changes, so re-copy after each change and say so. Never share `.credentials.json` or `.claude.json`; the second account keeps its own login and its own MCP server list.
- Verify a second account through its own CLI with its config variable set. If the account's default model is metered (for example a Pro plan asking for extra usage credit), retry the check with a cheaper model, and name that model in the report.
- An account whose config maps every Anthropic tier to a non-Anthropic model ID (for example Gemini) cannot be checked through the Claude CLI: it rejects those IDs. Check the account's skills folder on disk and say that the CLI check was not run.

## Register a local HTTP MCP server

1. Start the app that serves the MCP first; the server only listens while the app runs.
2. Register at user scope so every project sees it: `claude mcp add --scope user --transport http NAME URL --header "X-Client-Id: ..."`, then check with `claude mcp get NAME`.
3. `× Failed to connect` with `ECONNREFUSED` means nothing is listening on that port. Start the app, confirm the port with `Test-NetConnection 127.0.0.1 -Port <port>`, then run `claude mcp get` again.
4. Its tools appear only in new conversations. An open conversation keeps the tool list it started with, so tell the user to start a new one.

## Install plugin marketplaces from GitHub

Register the marketplace, read its real plugin names, install `<plugin>@<marketplace>`, and verify. Never assume the repo name is the plugin name.

1. Register each repo: `claude plugin marketplace add <owner>/<repo>`. The registered marketplace name can differ from the repo name; read the success line.
2. Read plugin names from `.claude-plugin/marketplace.json` (`plugins[].name`). The install id is `<plugin>@<marketplace>`.
3. Before enabling, read each `hooks/hooks.json`. Hooks run in every project; if the token cost is not worth it, install and then `claude plugin disable <id>`, and tell the owner.
4. Install with `claude plugin install <id>`, then confirm with `claude plugin list`.
5. Plugin skills appear only after Claude Code restarts. Say so in the final reply.
6. If the owner says to install after other work, defer every install to the last step.
