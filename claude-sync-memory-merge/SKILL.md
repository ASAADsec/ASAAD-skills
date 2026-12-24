---
name: claude-sync-memory-merge
description: Use when sync.sh hits a memory/MEMORY.md merge conflict.
category: git-workflow
---

# claude-sync memory merge conflicts

Rule: the memory index is append-only from every machine. Keep the entry lines from both sides. Never drop one side wholesale.

1. In `~/Claude/claude-sync`, run `git status`. Conflict markers sit in `memory/MEMORY.md`.
2. Keep every entry line from both sides. Remove only the marker lines.
3. Verify: `grep -nE '^(<<<<<<<|=======|>>>>>>>)' memory/MEMORY.md` prints nothing.
4. Verify each linked `*.md` in the index exists in `memory/`.
5. `git add memory/MEMORY.md && git commit -m "sync: merge HOME-PC memory"`, then `bash sync.sh`.
6. Confirm `git status -sb` shows no ahead/behind divergence.

If sync.sh reports "pull/rebase xatosi" and a rebase is still in progress, run `git status` first. Abort with `git rebase --abort` only if the working tree has nothing unsaved. Do not force-push.
