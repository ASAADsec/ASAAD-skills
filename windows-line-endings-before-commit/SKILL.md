---
name: windows-line-endings-before-commit
description: Use when Windows Python edits cause whole-file git diffs.
category: git-workflow
---

# Windows line endings before a commit

Python open(path, "w") on Windows writes CRLF. A tracked file in an LF repo then shows a whole-file diff even when the code change is one line.

- After any scripted rewrite on Windows, check git diff --stat. A change far larger than the edit is the symptom.
- Write with open(path, "w", newline="\n"), or convert CRLF to LF before staging.
- After the rewrite, count carriage returns with a byte read, not grep: `python -I -c "import sys; print(open(sys.argv[1],'rb').read().count(b'\r'))" path/to/file`. `grep -c $'\r'` can silently count every line containing the letter r when the $'...' escape is not expanded (seen: 9296 "matches" on a file that held zero CRs). The count should be 0 before the file is staged.
- Do not rely on git to normalize line endings unless the repo has a .gitattributes file that says so.