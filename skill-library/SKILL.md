---
name: skill-library
description: Use when a task needs a skill, plugin or mod that is not installed - search the local ASAAD library of ~300 source repos (top GitHub skills, plugins and hooks, 14.12.2026), then enable just the one needed.
---

# Skill library (on demand)

The full library lives in `~/Claude/asaad-skills/_library/` (mirrored to github.com/ASAADsec/ASAAD-skills). It is not loaded every session on purpose: thousands of extra skills would crowd every prompt. Enable only what the task needs.

1. Find candidates. `INDEX.md` lists every source repo with stars, licence and status. The full ranked lists (10 000 skills, 500 plugins, 500 mods, with links) are in `~/.claude/research/claude-ecosystem-2026-12-14/` (`skills.csv`, `plugins.csv`, `mods.csv`).
   - Quick search: `grep -ril "<keyword>" ~/Claude/asaad-skills/_library/*/ --include=SKILL.md | head`
2. Read the candidate's `SKILL.md` and the repo's `SOURCE.md` (source, commit, licence) before using it. Check scripts for network calls or shell commands that do not match the skill's purpose.
3. Enable one skill: copy its folder (the one holding `SKILL.md`) to `~/.claude/skills/<name>/`. It is picked up in the next session.
4. Plugins with hooks or MCP servers: install from the source repo instead (`claude plugin marketplace add <owner>/<repo>` then `claude plugin install <plugin>@<marketplace>`), so hooks and servers are wired correctly.
5. Repos marked "faqat havola" (link only) have no licence that allows copying; use them from GitHub directly if needed.
6. Remove a skill that turned out not useful (`~/.claude/skills/<name>/`), so the list stays short.
