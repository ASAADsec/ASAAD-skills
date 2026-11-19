---
name: mql5-metaeditor-cli-compile
description: Use when compiling MQL5 EAs with metaeditor64 on Windows.
category: windows-build
---

# Compile MQL5 with metaeditor64 on Windows

Compile through the MetaEditor CLI and judge the outcome from its log, not from the exit code. The Trade include path fails when MetaTrader 5 lives under a path with spaces, such as Program Files.

- Pass `/inc` a DOS 8.3 short path. A space in the include directory cuts `#include <Trade\Trade.mqh>` off at the space and fails with `file '...\Tr...' not found`. Get the short path with `(New-Object -ComObject Scripting.FileSystemObject).GetFolder("<MT5 install>\MQL5").ShortPath`.
- Run `& "<MT5 install>\metaeditor64.exe" "/compile:<src.mq5>" "/inc:<short MQL5>" "/log:<log>"`, then wait about 3 seconds before reading the log. MetaEditor can return exit code 1 even when it compiled with 0 errors.
- Read the log with `Get-Content <log> -Encoding Unicode`; it is UTF-16. Trust the `Result: N errors, M warnings` line, then confirm the `.ex5` exists and its timestamp changed.
- Locate the MQL5 folder with `Test-Path`. A portable install (it has a `portable.txt` file in its folder) keeps MQL5 under the program directory; otherwise use the terminal data folder under `%APPDATA%\MetaQuotes\Terminal\<hash>`.
- Copy the `.ex5` into `MQL5\Experts` of the terminal the user runs. The terminal lists it after a Navigator refresh. Copying is not enough for a running EA: re-attach it on its chart, as described in `mql5-ea-bridge-protocol`.
- Write the `/log` file next to the source file, not in `%TEMP%`, and keep the short-path `/inc`. The attempt that logged to `%TEMP%` left no log file, so `Get-Content` failed. The rerun that logged beside the source compiled with `0 errors, 0 warnings`.
- Compile before every deploy, and rerun the project's tests after any change to the protocol the EA parses.
