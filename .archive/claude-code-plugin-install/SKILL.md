---
name: claude-code-plugin-install
description: Use when installing Claude Code plugin marketplaces.
category: claude-code
---

# Install Claude Code plugins from a GitHub marketplace

Register the marketplace, read its real plugin names, install `<plugin>@<marketplace>`, and verify. Never assume the repo name is the plugin name.

1. Register each repo: `claude plugin marketplace add <owner>/<repo>`. The marketplace name it registers can differ from the repo name. Read the success line.
2. Read the plugin names from `.claude-plugin/marketplace.json` in the cloned repo (`plugins[].name`). The install id is `<plugin>@<marketplace>`, for example `last30days@last30days-skill`.
3. Before enabling, read each `hooks/hooks.json`. Hooks run automatically: a PostToolUse matcher on `Bash` fires after every command in every project. If the token cost is not worth it, install and then `claude plugin disable <id>`, and tell the owner.
4. Install with `claude plugin install <id>`. Success reads `Successfully installed plugin: <id> (scope: user)`.
5. Confirm with `claude plugin list`.
6. Plugin skills appear only after Claude Code restarts. Say so in the final reply.
7. If the owner says to install after the other work, defer every install to the last step.
