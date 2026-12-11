---
name: powershell-native-command-streams
description: Use when PowerShell pipes binary data or git writes stderr.
category: windows-shell
---

# PowerShell native commands: binary streams and stderr

Windows PowerShell 5.1 corrupts binary data that passes between native commands with `|`. Run such a pipeline inside `cmd /c` so the bytes move without PowerShell touching them.

- Binary transfer: `cmd /c "tar -cf - -C <dir> -T <list> | ssh <host> 'mkdir -p <dst> && tar -xf - -C <dst>'"`. Verify by size and by listing the archive on the far side.
- Stderr from git and similar tools (progress, LF/CRLF warnings) becomes `NativeCommandError` records. Under `$ErrorActionPreference = "Stop"` they abort the script even when the command succeeded. Check `$LASTEXITCODE` instead, and redirect stderr with `2>$null` only where the text is noise.
- Before extracting a downloaded archive, check that its size is greater than zero, and treat a failed transfer as a failed step.
- After every step, read the result back. A native command that printed errors is not proof it did nothing.
