---
name: scripted-edit-verification
description: Use when a script edits files before a commit or deploy.
category: git-workflow
---

# Check a scripted edit landed before committing it

An in-place edit script can print a traceback and still let the shell chain continue. A failing `assert` inside `python - <<EOF` exits non-zero, but a following `;` or `git add` still runs, so the commit can carry only the version bump and none of the code.

Rule: confirm the change by its content, then commit.

1. Make the script fail hard: `set -e`, or chain the steps with `&&`. Give every `assert` a message that names the anchor it could not find.
2. After the edit, grep the file for the exact new symbol or line and check the count you expect. Do not trust the script's own `print('ok')`. A helper defined twice in one file (for example `def day()` in two places) makes an anchor-based edit hit the wrong copy or fail; expect a count of 1 and stop if the grep finds 2.
   For a value repeated across many pages or locales, first list every occurrence with grep, covering each copy form (for example `350+`, `6 лет`, `6 yil`). Replace with an assert that checks the expected hit count per file, then grep the whole tree for the old value and expect zero. A first pass that replaced one copy missed another spelling of the same claim on one Russian page, and only a post-edit grep caught it.
   A pattern-based removal can take its neighbour with it. After deleting a block by regex, also check that every neighbouring block id you expect is still present, not only that the target is gone.

Removing a feature is a sweep, not one deletion. When the owner says a thing is not needed, delete it outright, not hide it. Before calling it gone, grep every form the feature takes: element and CSS ids, JS config lists and key maps, server-side tool or enum lists, i18n keys in every locale file, catalog and description copy, knowledge-base texts, and tests that name it. Expect zero hits or a listed exception. Then check the live page for the text itself, not only the element id: a text-node walk found the phrase still in an "about" description block after the badge element was gone.
3. Only then run the checks and stage the files. Use `&&` so a failed grep stops the commit.
4. After committing, `git show --stat HEAD` must list the code file, not only the version or changelog file. A version-only commit means the edit failed.
5. If a wrong commit was made, fix it with a second commit and say so. Do not rewrite pushed history without asking.

Line endings on Windows: when a script rewrites a text file, read and write it with `newline=""` (for example `open(p, encoding="utf8", newline="")`). A default text-mode write can turn CRLF into LF and make every line of an HTML page appear changed. After the edit, `git diff -U0 -- <files> | grep -E "^\+"` must show only the intended new lines, and `git diff --stat` must show a count close to the number of lines you meant to edit. A large count means the line endings or the anchors went wrong: stop and inspect before committing.

A reload-and-dump rewrite of a JSON file changes every line. Splice the new text at its anchor and keep the original formatting. If `git diff --stat` shows far more lines than you meant to edit, revert with `git checkout -- <file>` and redo the edit before committing.

A script run as `python -` (stdin) has no `__file__`. Pass the target path explicitly, or the script fails on its first helper lookup.

Stage files by name. Never `git add -A` in a shared worktree.
