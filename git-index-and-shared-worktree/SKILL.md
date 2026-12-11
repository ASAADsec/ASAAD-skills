---
name: git-index-and-shared-worktree
description: Use when git fails with index.lock File exists errors or Filename too long on git add, when a git stash, pull --rebase, cherry-pick, worktree remove or branch delete runs in a shared worktree, or to commit only your own hunk in a shared worktree, or when subagents edit one checkout in parallel.
category: git-workflow
---

# Git index locks and shared-worktree commits

Never clear a git lock while a git process is alive, and never `git add` a file that holds another session's uncommitted hunks.

Staged files are not private: the index is shared by every session on the worktree, so another session's plain `git commit` sweeps everything staged into its own commit. Stage, check `git diff --cached --stat`, and commit in one step, or commit with explicit paths (`git commit -- <paths>`). If a staged file has already been swept into someone else's commit, tell that session and the owner; do not rewrite the shared history to undo it. Before any commit, run `git status`: if any path shows `UU`, `AA` or `DD`, stop. Put the gate in the same command as the commit, so an `&&` chain cannot skip it: `test -z "$(git status --porcelain | grep -E '^(UU|AA|DD)')" && test ! -e .git/MERGE_HEAD && git commit -m "..."`. A failed gate stops the chain before the commit. Another session's merge is half-finished, and a plain commit completes that merge and pushes it. Wait for that session or tell the owner. An empty `git diff --cached --name-only` does not prove the index is clean: unmerged paths are not staged, so check `git status --porcelain` for `^UU|^AA|^DD` and `.git/MERGE_HEAD` together, and re-check after the commit before pushing. A commit that already swept a merge into history is not undone here; report it to the owner and the other session.

## Parallel subagents on one checkout

- Split the work by path so no two agents touch the same file. Each brief lists the directories that agent owns and says it must not run `git add`, `git commit` or `git push`.
- Subagents report the files they changed. The primary session reads each diff, runs the full test suite, then commits with explicit paths (`git commit -- <paths>`) so no other session's hunks are swept in.
- After a session restart a background agent's report can be missing. Run `git status` and `git diff --stat` first to see what is actually on disk, then resume the agent with a message that lists what is done and what is not. Do not assume the work is missing or finished.

## Stale index.lock

1. Check for a live git process: `Get-Process git -ErrorAction SilentlyContinue` in PowerShell, or `pgrep -a git` in bash. If one runs, wait for it. Do not touch the lock.
2. Check the lock's age: `(Get-Item .git/index.lock).LastWriteTime` in PowerShell, or `ls -l .git/index.lock` in bash. A lock from an ended session is stale; a lock written moments ago while a process runs is not.
3. With no live process, remove it: `Remove-Item .git/index.lock` or `rm .git/index.lock`, then retry the failed command.
4. If the retry reports `You have unstaged changes`, commit or stash those first. The lock was not the only blocker.
5. In the report, name the lock removed and its age.

## Commit only your own hunk in a shared worktree

1. Build the new content from `git show HEAD:<file>` plus your insertion, written to a scratch file.
2. `git hash-object -w --stdin` on that content, then `git update-index --cacheinfo <mode>,<hash>,<file>`.
3. Check `git diff --cached --stat` lists only your lines, then commit.
4. Confirm the other session's edits are still unstaged in the working copy.

## Push from a clean worktree when the main one holds another session's commits

When the local branch has commits the remote lacks (`git log --oneline origin/master..master` shows them), do not push that branch and do not reset it. Branch a worktree from the remote tip, commit there, and push only that branch to master:

1. `git worktree add -b <topic> <dir> origin/master`
2. Edit and commit inside `<dir>`, then `git push origin <topic>:master`.
3. `git worktree remove <dir>`, then `git branch -d <topic>`. `-d` warns that the branch is not merged into HEAD; that is expected, because the local master was left as it was.

## Sync with an explicit ref

`git pull --rebase` can fail with `fatal: Cannot rebase onto multiple branches`, and `--autostash` adds more risk. Run `git fetch -q origin && git rebase origin/main` instead, then confirm with `git status -sb` that the branch is no longer ahead or behind.

## Never stash to sync a shared worktree

`git stash` takes every session's uncommitted edits, not only yours. Do not use `git stash; git pull; git stash pop` on a worktree another session may be using. Instead, pull into a separate worktree or branch, or commit your own paths first. Never append `2>/dev/null` to `git stash pop`: a failed pop must be seen. The same holds for `cherry-pick` and `worktree remove`: `>/dev/null 2>&1` hides conflicts and failures. Read the exit status, then `git status --short` for `UU` or `AA`, before the next step. After any stash, check `git stash list` and `git status` and confirm the other session's files are back before you report.

## Windows long paths in a shared worktree

- `git add -A` aborts when a path is too long for Windows (`Filename too long`), and nothing gets staged. Excluding that folder with a pathspec (`git add -A -- . ':!<dir>'`) stages the rest, but the excluded folder's deletions stay unstaged.
- With those deletions unstaged, `git pull --rebase` refuses (`You have unstaged changes`). Do not use `--autostash` in a shared worktree; it stashes every session's edits.
- Verify the sync with `git rev-list --left-right --count HEAD...origin/main` after the push, not with the pull's exit code.
- Untested: `git config core.longpaths true` may clear the error on Windows. Try it on a copy before the shared repo.
- Runtime trash folders are the usual source. A synced skills tree can hold `skills/.trash/<deep-id>/...` entries whose paths exceed the limit, and the stop-hook sync then fails with `Filename too long` on `git add` and `You have unstaged changes` on the pull. Trash is not a skill: add the runtime trash folder to the synced repo's `.gitignore` (and remove it from the index with `git rm -r --cached`), then re-run the sync and verify it as above.

Full recipe, including how to get the current mode: references/partial-commit-recipe.md.
