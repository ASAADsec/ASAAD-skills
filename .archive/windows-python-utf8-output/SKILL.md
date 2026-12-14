---
name: windows-python-utf8-output
description: Use when Python on Windows shows Cyrillic as mojibake.
category: windows-tooling
---

# Python UTF-8 output on Windows

Set UTF-8 at the interpreter or in each file call. Never judge non-ASCII text by what the console shows.

- `python -I` ignores every `PYTHON*` environment variable, including `PYTHONIOENCODING`. `PYTHONIOENCODING=utf-8 python -I` still prints mojibake. Use `python -X utf8 -I` (a command-line option, not ignored), or write the output to a file.
- Write results with `io.open(path, 'w', encoding='utf-8', newline='\n')`, then read the file back with the Read tool. The file is the reliable check.
- Read source files with `encoding='utf-8'` as well. The default on Windows is the ANSI code page, and it silently corrupts Cyrillic.
- Mojibake on screen does not mean the file is damaged. Check the bytes first (`open(p,'rb').read()[:40]`) before editing.
- After switching to `-X utf8`, confirm once with a one-line print of a Cyrillic string.
