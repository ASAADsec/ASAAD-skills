---
name: windows-startup-apps
category: windows-system
description: Use when disabling or enabling Windows startup apps.
---

# Windows startup apps

Enumerate every startup source before changing anything. Change only the exact entry the user named, and state how to revert it.

- List entries with `Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location`. The same app can appear under several locations (HKU per-user Run keys, HKU\.DEFAULT, Startup folder). Two rows for one app are not duplicates to delete.
- Disable through Task Manager's Startup tab (right-click, Disable). Say it is reversible and that uninstalling is not needed.
- Do not edit the registry or uninstall the app for a startup question.
- If the user reverses ("claude ochilsin"), re-enable only that row. Do not touch other entries.
- Check the result in Task Manager before reporting it done.
- Reply in the user's language, with short numbered steps.
