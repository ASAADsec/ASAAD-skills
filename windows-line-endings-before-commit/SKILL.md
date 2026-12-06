---
name: windows-line-endings-before-commit
description: Use when Windows Python edits cause whole-file git diffs.
category: git-workflow
---

# Windows line endings before a commit

Python open(path, "w") on Windows writes CRLF. A tracked file in an LF repo then shows a whole-file diff even when the code change is one line.

- After any scripted rewrite on Windows, check git diff --stat. A change far larger than the edit is the symptom.
- Write with open(path, "w", newline="\n"), or convert CRLF to LF before staging.
- After the rewrite, count carriage returns in the working file (grep -c with a CR pattern); the count should be 0 before the file is staged.
- Do not rely on git to normalize line endings unless the repo has a .gitattributes file that says so.