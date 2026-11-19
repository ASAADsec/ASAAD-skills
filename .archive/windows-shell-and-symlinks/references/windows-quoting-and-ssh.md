# Remote commands and quoting from Windows

Running a remote command over ssh from PowerShell stacks three quoting layers: PowerShell, cmd and the remote shell. Nested `"` and `$` in `awk`, `python3 -c` or `sed` break in one of them, and a PowerShell backtick escape (`` `$2 ``) leaks into the remote command.

Recipe that keeps quotes intact:

1. Put the remote script in a PowerShell here-string (`@'...'@`).
2. Strip `\r` from it and write it to `$env:TEMP`.
3. Run it with `cmd /c "ssh host bash -s < %TEMP%\file.sh"`. A script piped to `bash -s` keeps its quotes intact; an inline `"..."` command does not.

A remote check that prints `awk: ... unterminated string` or `SyntaxError` has not run. Fix the command and rerun it before reporting the result.
