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
- Publishing to a public remote: never `git add -A` over a whole folder. Runtime files (ledgers, `*.lock`, caches, provenance folders) are not content. Exclude them by name, then stage explicit paths.
- Scan what is staged, not what is on disk. After staging and before commit, run the secret and host scan on `git diff --cached`. A clean folder scan did not stop a runtime ledger line from entering the stage.
- A redaction pass that rewrites a file must be followed by a rescan of every form the value takes: bare host, subdomain, full URL. A match the scan listed and nobody acted on is not clean.
- In the final report, say what the scan covered and what it did not. "No secrets found" is true only for the patterns that actually ran.
- After a deploy, request the exact URL the user named and confirm the status code before reporting it as live. A 500 found after the fact means the chain shipped a partial tree; fix it with a full commit and redeploy at once.
