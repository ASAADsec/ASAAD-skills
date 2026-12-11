---
name: windows-python-console-encoding
description: Use when Python on Windows crashes printing non-ASCII text.
category: windows-shell
---

# Python output on a Windows console

The crash is the console's code page, not the data. Set UTF-8 for the process before printing non-ASCII text:

- One run: `python -X utf8 script.py` (PowerShell and Git Bash both work).
- Whole session: `$env:PYTHONUTF8 = '1'` in PowerShell.

For large output (transcripts, JSON), write it to a file with `encoding="utf-8"` and read the file, instead of printing it to the console.

Check the fix with `python -X utf8 -c "print('ўзбек ёнғоқ')"` before rerunning the long job.