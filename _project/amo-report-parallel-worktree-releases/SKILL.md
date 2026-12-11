---
name: amo-report-parallel-worktree-releases
description: Use when merging parallel agent worktrees to master.
category: git-workflow
---

# Parallel feature agents in worktrees, then one master release

Each feature agent works in its own worktree and branch and commits only there. The coordinator cherry-picks each commit onto master, resolves conflicts, runs the full checks, pushes and deploys once, then removes the worktree and branch.

1. Brief each agent: its own worktree, the exact files it may touch, and no push, deploy, build or upload. Keep server-side and UI work in separate agents so their files do not overlap.
2. Before pulling into the shared tree: `git stash -q`, `git pull --ff-only`, cherry-pick each agent commit, then `git stash pop`. Never force-push.
3. A conflict in HISTORY.md on cherry-pick is expected. Keep both entries, newest on top, `git add` that file only, then `GIT_EDITOR=true git cherry-pick --continue`.
4. On master after the cherry-picks, run `python -m pytest -q` and `ruff check amo_report tests` before pushing.
5. Push, deploy, then `git worktree remove --force` and `git branch -D` for each agent branch.
5a. In the shared tree, stage only explicit paths (`git add <file>`), never `git add -A`, and never commit `.claude-flow/` or other tool state. Tell each agent the same rule in its brief. Check `git status` after each cherry-pick, and confirm `ci-green` records the deployed commit hash after deploy.
5b. Before the deploy, prove on tex each amoCRM API behaviour the new code relies on, with a read from the logged-in tab (for example a list sort order, a filter's match count, or a field present in a PATCH reply). Name each checked behaviour in the release report. Treat a subagent hand-back as a set of claims, not as evidence: re-check each claim against the code and the diff before cherry-picking it.
6. Do not deploy or restart the service while a live queue test is running, because the restart resets the worker (see amo-widget-live-test item 35).
7. If git reports `index.lock` exists, check `git status` and whether another git process is running before retrying. Do not delete the lock.