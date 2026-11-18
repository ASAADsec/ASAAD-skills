---
name: powershell-setup-script-pitfalls
description: Use when writing a PowerShell setup script for Windows.
category: scripting
---

Write Windows setup scripts for Windows PowerShell 5.1 (powershell.exe), and make every step safe to run twice.
- Write shell-profile lines to the profile of the shell the user actually runs. PowerShell 7 (pwsh) and Windows PowerShell 5.1 load different $PROFILE files under Documents, so a line written for one never loads in the other. Check $PSVersionTable.PSVersion or ask which terminal they open, then verify in a new window of that shell.

- Write files as UTF-8 without BOM. Set-Content and Out-File add a BOM in 5.1, so use [IO.File]::WriteAllText(path, text, (New-Object Text.UTF8Encoding $false)).
- Read JSON with Get-Content -Raw -Encoding UTF8 and parse it inside try/catch. On a parse error, print the reason and exit non-zero without writing anything.
- Serialize nested config with ConvertTo-Json -Depth 20 or more; the default depth truncates nested objects.
- Back up a file before changing it. Use a timestamped backup name when the plain name may already exist.
- Create junctions with cmd /c mklink /J. Before creating one, check Get-Item with -Force: if LinkType is Junction and Target already matches, do nothing. Otherwise rename the old item to a unique timestamped name, never a fixed name, because a fixed name fails on the second run.
- Test on a fake profile by overriding the user-profile environment variable inside a child powershell process. Remove links with cmd /c rmdir before deleting the fake tree, so the link targets are never deleted.
