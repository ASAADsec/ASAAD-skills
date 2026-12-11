---
name: amo-report-bot-deploy
description: Use when deploying the amo_report bot to the VPS.
category: deployment
---

# Deploy the amo_report bot

Mark the commit green on the server, deploy, then verify. Batch fixes into one deploy.

The owner has allowed this permanently: the agent runs the green mark and `ms-deploy amo` itself over ssh, using the exact commands below, without asking for each deploy. Still stop and ask if the commit is not yet pushed to origin or CI is not green.

1. Mark the CI-green commit (the server ships only marked commits): `S=<sha>`, then `git -C /home/amo_report fetch -q origin && git -C /home/amo_report rev-parse $S >> /srv/msolution/data/ci-green/amo_report` over ssh.
2. Deploy: `ms-deploy amo 2>&1 | tail -1` over ssh.
3. Wait about 8 s, then check `systemctl show amo_report2 -p ActiveEnterTimestamp` and `journalctl -u amo_report2 --since '-1min'` for `traceback|error`.
4. `grep -c` exits 1 when the count is 0. That is a clean result, not a failed deploy. Append `|| true` to the verify command.
5. Each restart drops in-progress bot conversations (71 restarts in 3 days). Combine related fixes before deploying.
6. Confirm the live commit with `git -C /home/amo_report merge-base --is-ancestor <sha> HEAD`.
7. When the deploy changes the Telegram command menu, check the startup log line `bot menyusi yangilandi: N/N` in the same journalctl output, then confirm the live list with getMyCommands over ssh. See `amo-report-bot-command-menu`.
8. Before deploying anything that adds in-memory user state, read `amo-report-bot-restart-state`. A restart drops that state.
