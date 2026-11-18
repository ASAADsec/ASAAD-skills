---
name: npm-native-binary-install-recovery
description: Use when npm skipped an Electron or native binary install.
category: dev-setup
---

# Recover native binaries that npm install skipped

Directive: when a package's binary is missing after install, repair the install hook and then check the file itself. Exit code 0 proves nothing.

1. npm 12 blocks install scripts by default. Look for `npm warn install-scripts`, then run `npm install-scripts ls`, run `npm install-scripts approve <pkg>` for each listed package, and run `npm rebuild <pkg>`.
2. Electron's installer exits early when `dist/version` and `path.txt` match and `dist/electron.exe` exists. A partial `dist/` holding only the license file makes it exit 0 with nothing installed. Delete `node_modules/electron/dist`, then rerun `node node_modules/electron/install.js`.
3. A corrupt cached zip is reused with "Cache hit" and produces no binary. Setting the no-cache flag did not fix it. Instead download `electron-v<ver>-win32-x64.zip` from the GitHub release for the exact version, compare its sha256 with `node_modules/electron/checksums.json`, unzip into `dist/`, write `electron.exe` to `path.txt`, and check `dist/version`.
4. Verify by running the binary: `electron.exe --version` must print the version.
