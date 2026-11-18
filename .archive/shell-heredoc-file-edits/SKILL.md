---
name: shell-heredoc-file-edits
description: Use when editing files with heredocs in Windows shells.
category: windows-tooling
---

# Edit files with the Edit tool, not an escaped heredoc

A multi-line edit passed through a shell heredoc breaks on Windows: backslashes and `\n` change in transit, and an aborted script writes nothing.

- For a replacement, use the Edit tool with an exact `old_string`. It needs no escaping and fails loudly if the match is not unique.
- If a script is unavoidable, write it to a `.py` file in the scratchpad with the Write tool and run that file. Do not inline it with `python - <<'PY'`.
- Avoid `sed` expressions containing `\/` or `\\` sent over ssh or through PowerShell; the quoting layers stack. A `\n` in a `sed` replacement also failed twice on a Python file, so use the Edit tool for any multi-line change.
- Running a remote command over ssh from PowerShell (`cmd /c "ssh host \"...\""`) stacks three quoting layers: PowerShell, cmd, and the remote shell. Nested `"` and `$` in `awk`, `python3 -c` or `sed` break in one of them, and a PowerShell backtick escape (`` `$2 ``) leaks into the remote command. Put the remote script in a PowerShell here-string (`@'...'@`), strip `\r`, write it to `$env:TEMP`, then run `cmd /c "ssh ... bash -s < %TEMP%\file.sh"`. A script piped to `bash -s` keeps its quotes intact.
- A remote check that prints an error (`awk: ... unterminated string`, `SyntaxError`) has not run. Fix the command and rerun it before reporting the result.
- After each attempt, check the file (grep or read) before the next step. An aborted script leaves the file unchanged, so a silent no-op looks like success.
- After any scripted edit to Python source, run `python -m py_compile` on each changed file before pytest. A replacement that wrote a real newline inside a string literal showed up only as a collection-time `SyntaxError: unterminated string literal`, after two tries.
- Shell working directories can reset between calls, so put absolute paths in each command.
- A multi-line `git commit -m "...\n\n- item"` in bash keeps `\n` as two literal characters, since double quotes do not expand it. Write the message to a file with the Write tool and run `git commit -F <absolute path>`, or pass one `-m` per paragraph. Check the result with `git log -1 --format=%B`.
- The scratchpad can be cleared mid-session. Create each helper script with Write right before the command that runs it, and never reference a script that has not been written in this session; a run against a missing file fails with "can't open file".
