---
name: git-stale-index-lock
description: Use when git fails with index.lock File exists errors.
category: git-workflow
---

# Stale git index.lock

A leftover `.git/index.lock` blocks every command that writes the index. Remove it only after confirming no git process is alive.

1. Check for a live git process: `Get-Process git -ErrorAction SilentlyContinue` in PowerShell, or `pgrep -a git` in bash. If one is running, wait for it to finish. Do not touch the lock.
2. Check the lock's age: `(Get-Item .git/index.lock).LastWriteTime` in PowerShell, or `ls -l .git/index.lock` in bash. A lock from an ended session is stale; a lock written moments ago while a process runs is not.
3. With no live process, remove the lock: `Remove-Item .git/index.lock` or `rm .git/index.lock`. Then retry the failed command.
4. If the retry reports `You have unstaged changes`, commit or stash those changes first. The lock was not the only blocker.
5. In the report, name the lock you removed and its age, so the owner can see why it was there.
