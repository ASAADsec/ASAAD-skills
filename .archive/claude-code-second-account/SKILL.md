---
name: claude-code-second-account
description: Use when adding a second Claude Code account on Windows.
---

# Second Claude account via CLAUDE_CONFIG_DIR

Rule: one config folder per account. Point the session at the folder first, then log in. Never log a second account into the default folder.

1. Create the folder: `New-Item -ItemType Directory -Force '<config-folder>'`.
2. Set the variable for this session, single-quoted and with the full path: `$env:CLAUDE_CONFIG_DIR = '<config-folder>'`.
3. Echo it and check the path before logging in: `echo $env:CLAUDE_CONFIG_DIR`.
4. Run `claude auth login`, finish in the browser, and check that the account email in the output is the one you meant.

Pitfalls:
- Commands copied from chat can garble. A pasted `$env:__ = "$\.claude_ikkinchi"` set nothing useful and logged into the wrong folder. Retype the variable line by hand and echo it.
- The second account keeps its own config file, which holds account details. Keep it separate from the default folder.
- To give the second account the same MCP servers, copy the server list into its own config after backing it up. Do not copy account data across.
- Plugins are per account too. Install them for each config folder separately, with that folder set in `$env:CLAUDE_CONFIG_DIR` in the same window: `claude plugin marketplace add <owner>/<repo>`, then `claude plugin install <plugin>@<marketplace>`. For the default account, clear the variable with `Remove-Item Env:CLAUDE_CONFIG_DIR` first.
- If install says `Plugin "<name>" not found in marketplace "<mp>". Your local copy may be out of date`, run `claude plugin marketplace update <mp>` in that same folder, then install again. The fault was a stale local copy, not a wrong name.
- Run plugin setup from a normal PowerShell window, not from a chat tool. Restart the Claude app fully afterward so each account picks up its plugins.
