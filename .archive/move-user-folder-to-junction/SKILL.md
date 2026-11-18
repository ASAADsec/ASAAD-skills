---
name: move-user-folder-to-junction
description: Use when moving .claude or .local to another drive.
category: system-maintenance
---

# Move a user folder and leave a junction

Directive: order the steps so the script can pass. Stop any process that respawns the folder's users before the busy-check, not after it.

1. Stop background services that launch the same program, such as a server that starts `claude` processes. Then run the busy-check for the program. Checking first and stopping second makes the check fail forever.
2. Skip paths that are already reparse points: `(Get-Item $src -Force).Attributes -band [IO.FileAttributes]::ReparsePoint`.
3. Copy with `robocopy $src $dst /E /MOVE /COPY:DAT /XJ /R:2 /W:2`. `/XJ` excludes existing junctions so the copy does not follow links.
4. Recreate the old path as a junction: `New-Item -ItemType Junction -Path $src -Target $dst`.
5. Parse-check the script with `[System.Management.Automation.Language.Parser]::ParseFile`. Compare free space before and after, and start the app to confirm it reads through the junction.
