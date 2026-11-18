---
name: shared-worktree-partial-commit
description: Use when committing only your hunk in a shared worktree.
category: git-workflow
---

# Commit only your own hunk in a shared worktree

Never `git add` a file that holds someone else's uncommitted hunks. Stage a blob that is HEAD plus only your change, then commit the index. Full steps: references/partial-commit-recipe.md.

1. Build the new content from `git show HEAD:<file>` plus your insertion.
2. `git hash-object -w --stdin` on that content, then `git update-index --cacheinfo <mode>,<hash>,<file>`.
3. Check `git diff --cached --stat` lists only your lines, then commit.
4. Confirm the other session's edits are still unstaged in the working copy.
