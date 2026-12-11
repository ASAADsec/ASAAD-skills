---
name: msolution-site-release
description: Use when deploying msolution site: ms-deploy, bump-version.
category: deployment
---

# msolution website: push, then the owner runs the server deploy

- The server deploys only commits that GitHub CI has verified. CI is blocked by billing, so `ms-deploy site` refuses new commits. Push to origin master, then report the commit hash and the local e2e verdict.
- Never write a CI-verified marker on the server to force `ms-deploy site` through, even when e2e passes locally. The permission layer blocks it, and it skips the gate. Give the owner the commit hash and the exact command instead. The marker write is still a marker write when it sits inside an `ssh` line that runs `git rev-parse origin/master >> …/ci-green/…` before `ms-deploy site`, as on 2026-11-16 (deploy of 87249a20). Keep it out of the deploy command entirely; a yes to the release does not cover it.
- Run `ms-deploy site` only after the owner replies yes.
- A prompt written for another session (a handoff, a second-account run) must keep this gate. Its deploy step reads "after the owner replies yes for commit <hash>", then the exact command. Never write a bare chain of marker write plus `ms-deploy site`, and never drop the yes gate because the source runbook shows the chain without it.
- If the permission layer blocks the deploy command, stop there. Do not retry it through another wrapper (a marker write, a chained ssh line, a changed command string). Report the block and the exact command for the owner to run.
- Before committing changed css or js, run `bash bump-version.sh`. It rewrites the `?v=` stamps and prints the files to upload; a new image must go to the same path on the server.
- Each release commit also carries a dated entry at the top of `HISTORY.md` (newest first, placed after the front-matter `---`) describing the change and what was left out on purpose. Put the `bump-version.sh` rewrites (`?v=` stamps in the html files) in the same commit, then fetch, rebase on origin/master, and push.
- Run the release chain strictly in order, as one sequential Bash command: `cd` into the msolution_website repo, `bash bump-version.sh`, commit by path (never `.claude-flow/`), fetch, rebase, push, then deploy. Never split these steps across parallel tool calls. In one episode, `bump-version.sh` ran in parallel with a commit, the shell's working directory had moved to amo_report, the script failed with "No such file", and the release was left half-done and had to be redone in sequence.
- After the deploy, check the live page in the browser. Local files and new images on msolution.uz do not show until the deploy lands.
- `ms-deploy site` ships whatever is at origin/master HEAD, so an unrelated commit already pushed (for example another project's hub commit) goes live with the release. Run `git log origin/master -3` before asking for the owner's yes, and name every extra commit in the request.
- When KB pages or `kb_shots.json` change, regenerate with `python amo_report/docs/kb_site.py msolution_website` before `bash bump-version.sh`. The regeneration plus bump touches about 80 html files for `?v=` churn; that is expected. Commit the changed image files with the pages, by path.
