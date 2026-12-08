---
name: git-add-failure-stops-chain
description: Use when chaining git add into commit, push or deploy.
category: git-workflow
---

# A failed git add must stop the chain

A `git add` with one missing pathspec stages nothing, and the exit status is non-zero. Joining the next step with `;` runs commit, push and deploy anyway, on a tree that is missing the change.

- Chain every step after `git add` with `&&`. Never use `;` between staging and committing or shipping.
- A `set -e` at the top of the call did not stop the chain in a Windows Git Bash session: the commit still ran after a failed `git add` (msolution, 06.12). Use `&&` even when `set -e` is set.
- Stage paths you have just confirmed exist (`ls` or `git status --short` first). After `git mv`, stage the new path, not the old one.
- After `git commit`, run `git show --stat HEAD` and check that every file you meant to change is listed, including the new side of a rename. Push only after that check.
- After a deploy, request the exact URL the user named and confirm the status code before reporting it as live. A 500 found after the fact means the chain shipped a partial tree; fix it with a full commit and redeploy at once.
