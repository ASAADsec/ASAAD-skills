---
name: windows-disk-and-install-recovery
description: Use when C: is full, or npm skipped an Electron install.
category: dev-setup
---

# Windows disk space and failed installs: move, redirect, recover

Fix the cause before the next install: put caches and user folders on another drive, and judge a repaired install by running the binary, never by exit code.

## Move a user folder and leave a junction

1. Stop background services that launch the same program (for example a server that starts `claude` processes). Then run the busy-check. Checking first and stopping second makes the check fail forever.
2. Skip paths that are already reparse points: `(Get-Item $src -Force).Attributes -band [IO.FileAttributes]::ReparsePoint`.
3. Copy with `robocopy $src $dst /E /MOVE /COPY:DAT /XJ /R:2 /W:2`. `/XJ` excludes existing junctions so the copy does not follow links.
4. Recreate the old path as a junction: `New-Item -ItemType Junction -Path $src -Target $dst`.
5. Parse-check the script with `[System.Management.Automation.Language.Parser]::ParseFile`. Compare free space before and after, and start the app to confirm it reads through the junction.

## Point package caches at another drive

1. Set persistent per-user variables that point into a folder on the other drive: `PIP_CACHE_DIR`, `npm_config_cache`, `UV_CACHE_DIR`, `UV_PYTHON_INSTALL_DIR`, `BUN_INSTALL_CACHE_DIR`, `PLAYWRIGHT_BROWSERS_PATH`, using `[Environment]::SetEnvironmentVariable(name, value, 'User')`.
2. Open a new terminal and echo each variable. A shell that was already running does not see new user variables.
3. Inside an MSIX-packaged desktop app, writes under AppData can fail or be virtualized. Test a write from that app's shell with the new variables.
4. Delete the old caches on the system drive only after the new variable works, then recheck free space with `Get-PSDrive C`.

## Recover native binaries that npm install skipped

Exit code 0 proves nothing. Check the binary itself.

1. npm 12 blocks install scripts by default. On `npm warn install-scripts`, run `npm install-scripts ls`, approve each listed package with `npm install-scripts approve PKG`, then `npm rebuild PKG`.
2. Electron's installer exits early when `dist/version` and `path.txt` match and `dist/electron.exe` exists. A partial `dist/` holding only the license file makes it exit 0 with nothing installed. Delete `node_modules/electron/dist` and rerun `node node_modules/electron/install.js`.
3. A corrupt cached zip is reused ("Cache hit") and produces no binary. Download the Electron zip for the exact version from its GitHub release, compare its sha256 with `node_modules/electron/checksums.json`, unzip into `dist/`, write `electron.exe` to `path.txt`, and check `dist/version`.
4. Verify by running it: `electron.exe --version` must print the version.
