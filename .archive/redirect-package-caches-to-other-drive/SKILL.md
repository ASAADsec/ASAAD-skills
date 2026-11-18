---
name: redirect-package-caches-to-other-drive
description: Use when C: is full and package caches must move drives.
category: dev-setup
---

# Point package caches at another drive

Directive: set cache locations as persistent user variables before the next install, not after the system drive fills.

1. Set per-user variables that point into a folder on the other drive: `PIP_CACHE_DIR`, `npm_config_cache`, `UV_CACHE_DIR`, `UV_PYTHON_INSTALL_DIR`, `BUN_INSTALL_CACHE_DIR`, `PLAYWRIGHT_BROWSERS_PATH`. Use `[Environment]::SetEnvironmentVariable(name, value, 'User')` so they persist.
2. Open a new terminal and echo each variable. A shell that was already running does not see new user variables.
3. Inside an MSIX-packaged desktop app, writes under AppData can fail or be virtualized. Test a write from that app's shell with the new variables instead of assuming they work.
4. Move caches already on the system drive by deleting the old folders only after the new variable works. Recheck free space with `Get-PSDrive C`.
