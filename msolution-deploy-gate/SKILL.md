---
name: msolution-deploy-gate
description: Use when msolution master pushes need live-deploy checks.
category: deployment
---

# msolution deploy gate

A push to `master` is not a deploy. The live site updates only when the GitHub Actions deploy job runs, and that job waits for CI (secrets-guard, lint, smoke) to be green. Report what the deploy job actually did. Do not SSH to the VPS, run ms-deploy, or reset the server to get around a blocked or failing deploy unless the user explicitly asks for a manual deploy after seeing the blocker.

Exception: when the owner has granted a standing deploy command for a specific repo and that repo's own rules record it, that grant counts as the explicit ask for that repo only. After the push, run the recorded command, then verify on the server: the service reports active, the journal shows no new error or traceback lines since the restart, and the live endpoint returns the new version. Report each check separately.

When the owner says "serverga tegma" (do not touch the server), commit and push to GitHub are still fine, but nothing touches the server: no deploy, no SSH, no file copy. Say so in the final report and list the deploy as pending until the owner gives an explicit go ("serverga chiqar"). Before asking for that go, say what the deploy changes for live clients (which modules switch on, which prices change, which users see it) and ask in those words. A "chiqar" given without that statement is not an informed go; state the effect first, then wait for the answer. Only the owner's explicit answer to that question counts ("chiqar", "ha", "yubor"). "davom et" or "davom" means keep working and is not a go, even right after a question asking for one; if the answer is unclear, ask again in one line before touching the server.

Test gates before any commit or push: `cmd | tail -1 && next` reports tail's exit status, so a failing suite still lets the build and the commit run. Save the exit code (`pytest ...; rc=$?`) or set `set -o pipefail`, and stop the chain on a non-zero code. A run that printed `1 failed, 2151 passed` was followed by the widget build in the same chain. A flaky failure counts the same: rerun once to name it, but the commit waits for a passing exit code. In the 2.4.1 release a run printed a failure, the `&&` chain still committed and pushed, and the later rerun passed.

Steps:
0. Before pushing, grep the changed tracked files for conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`). A concurrent session in the same worktree can commit its own hunks and leave markers in shared files such as HISTORY.md. Resolve them before the push. Check the commit message too: no `Co-Authored-By` trailer that names the model vendor (owner rule).
1. After pushing, find the run with `gh run list --limit 2` and wait with `gh run watch <id> --exit-status`. Do this before any server command, including writing the ci-green marker or running ms-deploy from a standing deploy command. A one-line push-and-deploy chain skips the CI gate. The ci-green marker is a list of SHAs that CI verified: append a SHA only after its run shows success. Never append the new commit because the previous entry was green, and never append it before the run finishes.
2. If the job says "recent account payments have failed or your spending limit needs to be increased", the cause is GitHub billing on the account, not the code. Tell the user to fix Billing & plans, then re-run the job. Do not write the CI green marker or run ms-deploy by hand to get past a blocked CI, even when local tests passed; local tests do not replace a green CI run. Offer the owner the two choices: fix billing and re-run, or an explicit go for a CI-free deploy. Act only on the owner's answer.
3. Check the live file separately (for example `curl -o /dev/null -w "%{http_code}" https://msolution.uz/js/meta-pixel.js`). A 404 means the change is not live yet. Admin-only assets (for example boss-panel files under `?f=`) return no match to curl, so check those on the server with `grep -c` on the deployed file and report it as a server check, not a live check.
4. In the final report, separate "committed and pushed" from "live on the site".
   If the owner gave a go for a CI-free deploy, the marker write and ms-deploy are allowed only because of that go. List the local checks that passed, say that the CI check was skipped by the owner's go, and name the marker SHA you wrote, why, and the ms-deploy output line. A report that leaves the marker out is incomplete. The go covers only the commit named in the ask; a later commit needs its own go.

5. Content on a multi-locale site: after the deploy, fetch the live page for each locale you edited (uz and ru, plus any subpages). Grep each for the new anchor or string, and grep for the old string that must be gone. Report both counts, not only that the page returns 200.

6. CI concurrency on master: the `ci-${{ github.ref }}` group with `cancel-in-progress: true` cancels a running master deploy when the next push lands. A cancelled `git reset` on the VPS left `index.lock` behind. Keep `cancel-in-progress` on for pull_request only (`${{ github.event_name == 'pull_request' }}`). If the deploy log shows `VPS_KNOWN_HOSTS not set`, the host key is unverified (TOFU); tell the owner to add the known_hosts secret.

Deploy steps and the rollback path are in DEPLOY_VPS.md §6.