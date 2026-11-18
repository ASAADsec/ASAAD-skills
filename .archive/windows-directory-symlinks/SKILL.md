---
name: windows-directory-symlinks
description: Use when Windows symlinks fail or get copied in Git Bash.
category: windows-system
---

Create Windows symlinks only after confirming the machine allows them, and make failures visible instead of silent.

- Check Developer Mode first: `reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\AppModelUnlock" //v AllowDevelopmentWithoutDevLicense` should report `0x1`. Without it, symlink creation can fail.
- In Git Bash set `export MSYS=winsymlinks:nativestrict` before `ln -s`. It makes real links, and it turns a failure into an error instead of a silent copy.
- Pass Windows-style paths to the link: `ln -s "$(cygpath -w "$target")" "$link"`.
- Confirm with `ls -la` that the entry shows as a link with the expected target. A plain file or directory where a link should be is a failure, not success.
- Check `cmd //c "mklink /?"` before scripting around mklink; use `cmd /c mklink /J` for junctions in PowerShell.
