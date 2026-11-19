---
name: windows-shell-and-symlinks
description: Use when Windows symlinks fail, or heredoc/ssh edits break.
category: windows-system
---

# Windows shell pitfalls: symlinks, file edits, quoting

On Windows, verify that a mechanism actually worked. Symlinks can silently become copies, and shell-escaped edits can silently change or drop content. Read the result back before the next step.

## Symlinks in Git Bash

- Check Developer Mode: `reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock" //v AllowDevelopmentWithoutDevLicense` should report `0x1`. Without it, link creation can fail.
- Set `export MSYS=winsymlinks:nativestrict` before `ln -s`. It makes real links, and a failure becomes an error instead of a silent copy.
- Pass Windows-style paths: `ln -s "$(cygpath -w "$target")" "$link"`.
- Confirm with `ls -la` that the entry shows as a link with the expected target. A plain file or directory where a link should be is a failure.
- Check `cmd //c "mklink /?"` before scripting around mklink. From PowerShell use `cmd /c mklink /J` for junctions.

## File edits

- For any replacement, use the Edit tool with an exact `old_string`. It needs no escaping and fails loudly if the match is not unique.
- Do not write file content through any heredoc (`cat > f <<'EOF'`, `python - <<'PY'`, `printf` chains): backslashes and `\n` in the content change in transit, and `\n` can land as a real line break. Write the file with the Write tool or use Edit, then read it back. If a script is unavoidable, write it to a `.py` file in the scratchpad with Write and run that file. Create it right before the run, because the scratchpad can be cleared mid-session.
- Avoid `sed` expressions containing `\/`, `\\` or `\n` sent over ssh or through PowerShell. Use the Edit tool for any multi-line change.
- Inline JS or HTML written from bash with single quotes or nested escapes breaks: a `'` in the content closes the string and the file ends up half-written. Use double-quoted JS strings for UI text, or Edit, and read the file back before the next step.
- After a scripted edit to Python source, run `python -m py_compile` on each changed file before pytest.
- A multi-line bash `git commit -m "...\n\n- item"` keeps `\n` literal. Write the message with Write, run `git commit -F` on that file, then check `git log -1 --format=%B`.
- After each attempt, read or grep the file before the next step. An aborted script leaves the file unchanged, so a silent no-op looks like success.
- Shell working directories reset between calls, so use absolute paths in each command.

## Remote commands over ssh

Running ssh from PowerShell stacks three quoting layers. Use the file-based recipe in references/windows-quoting-and-ssh.md, and treat a remote check that printed an error as not run.
