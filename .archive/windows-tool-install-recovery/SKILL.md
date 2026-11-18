---
name: windows-tool-install-recovery
description: Use when a Windows tool install hangs or fails.
category: setup
---

# Windows tool install recovery

When an install step hangs or fails on Windows, find the one blocker, apply the narrowest fix, then verify the tool works. Do not retry the same command or kill processes by a broad name pattern.

- A Playwright browser install can stall after chromium reaches 100% while the headless shell never starts. Download the build with curl, place it where Playwright expects it, then launch the browser to verify. Kill only installer processes you started, identified by PID or exact command line.
- Git Bash rewrites arguments that look like paths. For sparse-checkout paths and similar arguments, prefix the command with `MSYS_NO_PATHCONV=1`.
- A repo can contain a filename Windows cannot check out, such as a `:` in the name. Extract that folder with `git archive HEAD:<path>` instead of a checkout.
- A native build (for example a Go or C++ compiled CLI) may need Visual Studio Build Tools with the C++ workload. Install it, then rerun the setup step. Check free disk space first, since the installer needs several GB.
- If PowerShell blocks a npm shim with "running scripts is disabled", set the policy with `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` only after the user agrees, because it changes their account.
- Verify with the tool's version command and one minimal real action, not the installer's exit code alone.
- Run long installs in the background and read the output file once per turn.
- If a background install is the last step, keep polling in the same turn until it exits, then report the result. The user had to ask "qani natijasi?" after the turn ended on "will check when it finishes".
- npm may block a package's install scripts for security (for example ruflo's CLI). Confirm the tool still runs before calling it installed, and say which script was skipped.
- When `winget` is missing, install GitHub CLI from its official release zip: take the `gh_<version>_windows_amd64.zip` asset from `api.github.com/repos/cli/cli/releases/latest`, download it with curl, unzip into `~/bin`, then verify with `gh --version`.
- `gh auth login --web` run in the background writes a one-time code and the `github.com/login/device` URL to its output file. Read the file, give the user the code and URL, and stop. Do not enter the code yourself.
- On Windows, `git add` can fail with "Filename too long". Run `git config core.longpaths true` in that repo, then add again. CRLF "will be replaced" warnings are harmless.
