---
name: windows-disk-and-install-recovery
description: Use when C: is full, or npm skipped an Electron install.
category: dev-setup
---

# Windows disk space and failed installs: move, redirect, recover

Fix the cause before the next install: put caches and user folders on another drive, and judge a repaired install by running the binary, never by exit code.

## Choose what moves to the other drive first

- Keep on the SSD what a tool reads at every start: the CLI binary, its config, plugin, skill, agent and rule folders. For Claude Code that is `~/.local` and `~/.claude` minus history. A session that ran with its hot folders on the HDD was slow, and moving them back to C: fixed it.
- Move only cold, large data to the big drive: chat or project history, downloads, runtime caches (`.bun`, `.t3`), model files and installers. Link each one back with a junction so programs still find it.
- When the user says "install it on D", install the app there and point its own model folder there too. A silent NSIS installer takes `/S /D=<dir>`; set the app's model-dir variable (for example `VOICEBOX_MODELS_DIR`) so downloads do not default to C:.

## Do not junction an app's install-time data folder

A junction under `%APPDATA%` or `%LOCALAPPDATA%` that points at another drive breaks elevated (RunAs) installers and updaters even when the normal app still runs. Seen with Zona: `Can't create file ... LastErrorCode #183`, then `No acceptable JVMs were found`, and the write test failed with `... mount point which resolves to a volume to which the specified device object is not attached` (Win32 649). Telegram Desktop's junction passed normal use but failed the same write test, so a working app is not proof the link is safe.

- Before moving an app's data folder, check whether its installer or updater writes there. If so, keep that folder on C: and move only cold files the app reads at runtime.
- Test a write through the junction from a normal shell. If an install already failed, remove the junction and move the data back before reinstalling.
- Reinstall with the install directory on the other drive (`/S /D=<dir>`), not the AppData folder.

## Move a user folder and leave a junction

1. Stop background services that launch the same program (for example a server that starts `claude` processes). Then run the busy-check. Checking first and stopping second makes the check fail forever.
2. Skip paths that are already reparse points: `(Get-Item $src -Force).Attributes -band [IO.FileAttributes]::ReparsePoint`.
3. Copy with `robocopy $src $dst /E /MOVE /COPY:DAT /XJ /R:2 /W:2`. `/XJ` excludes existing junctions so the copy does not follow links.
4. Recreate the old path as a junction: `New-Item -ItemType Junction -Path $src -Target $dst`.
5. Parse-check the script with `[System.Management.Automation.Language.Parser]::ParseFile`. Compare free space before and after, and start the app to confirm it reads through the junction.

## After moving a program folder, fix its shortcuts

Moving the program folder (not only its data) to another drive leaves every shortcut pointing at the old C: path: Start menu entries, taskbar pins, the desktop icon, and the uninstall entry. The junction keeps the app launching, so the stale shortcuts look fine until they are used.

- List `.lnk` files under `%APPDATA%\Microsoft\Windows\Start Menu`, `%USERPROFILE%\Desktop`, and `%APPDATA%\Microsoft\Internet Explorer\Quick Launch\User Pinned\TaskBar`, and match them by the old target.
- Rewrite each `TargetPath` (and `WorkingDirectory`) with `WScript.Shell` `CreateShortcut`, then save. Taskbar pins follow the rewritten link.
- Check the uninstall entry's `UninstallString` separately in the registry.

## Move scripts: dry-run before any link is removed

- Never name a variable `$args`; PowerShell reserves it. A call written as `@args` instead of `@rcArgs` ran robocopy with no parameters after the old junctions were already deleted, leaving 6 links broken.
- For each folder, run robocopy in list-only mode (`/L`) against a probe path first. Abort that folder if the exit code is 8 or higher. Robocopy exit 1 means files were copied, not an error.
- Only after the dry run passes, remove the old junction with `cmd /c rmdir` and run the real copy. If a run already removed links, recreate every one from its Target before anything else.
- `$LASTEXITCODE` at the end of a PowerShell script reports the last native command, not the checks before it. Print an explicit yes or no for each check.

## Point package caches at another drive

1. Set persistent per-user variables that point into a folder on the other drive: `PIP_CACHE_DIR`, `npm_config_cache`, `UV_CACHE_DIR`, `UV_PYTHON_INSTALL_DIR`, `BUN_INSTALL_CACHE_DIR`, `PLAYWRIGHT_BROWSERS_PATH`, using `[Environment]::SetEnvironmentVariable(name, value, 'User')`.
2. Open a new terminal and echo each variable. A shell that was already running does not see new user variables. A GUI app that was already open (Claude Desktop, an IDE, a tray-resident tool) keeps its old environment too: quit it fully, including the tray icon, and relaunch before the variable works inside it.
3. Inside an MSIX-packaged desktop app, writes under AppData can fail or be virtualized. Test a write from that app's shell with the new variables.
4. Delete the old caches on the system drive only after the new variable works, then recheck free space with `Get-PSDrive C`.

## Recover native binaries that npm install skipped

Exit code 0 proves nothing. Check the binary itself.

1. npm 12 blocks install scripts by default. On `npm warn install-scripts`, run `npm install-scripts ls`, approve each listed package with `npm install-scripts approve PKG`, then `npm rebuild PKG`.
2. Electron's installer exits early when `dist/version` and `path.txt` match and `dist/electron.exe` exists. A partial `dist/` holding only the license file makes it exit 0 with nothing installed. Delete `node_modules/electron/dist` and rerun `node node_modules/electron/install.js`.
3. A corrupt cached zip is reused ("Cache hit") and produces no binary. Download the Electron zip for the exact version from its GitHub release, compare its sha256 with `node_modules/electron/checksums.json`, unzip into `dist/`, write `electron.exe` to `path.txt`, and check `dist/version`.
4. Verify by running it: `electron.exe --version` must print the version.

## Verify a downloaded installer before running it

- Compare the file's sha256 with the published digest: the GitHub REST `releases/tags/<tag>` response lists `assets[].digest` as `sha256:<hex>`. A match confirms you have the published file.
- `Get-AuthenticodeSignature` returning `NotSigned` alone is not a failure for an open-source tool. Report it and rely on the digest match.
- After a silent install, check the install directory for the `.exe` and the Start Menu shortcut, not only the exit code.
