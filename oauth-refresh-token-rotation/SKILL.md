---
name: oauth-refresh-token-rotation
description: Use when OAuth invalid_grant follows token rotation.
category: auth
---

# OAuth refresh-token rotation across processes

Use when a token refresh fails with invalid_grant, or when two processes (a bot and a scheduled job) refresh tokens kept in the same credentials file.

Many providers rotate refresh tokens: each refresh returns a new refresh token and kills the old one. A process holding a stale pair fails with invalid_grant, and the user sees "connection lost".

Rules:
1. Before calling the token endpoint, re-read the stored pair from disk. If the stored refresh token differs from the one in memory, another process already rotated it: adopt the stored pair and retry instead of refreshing.
2. Serialize refreshes inside a process with a lock, and re-check inside the lock: if the access token changed while waiting, return without refreshing.
3. Write the new pair atomically: write a temp file whose name includes the pid, then rename it over the target, so two writers never share one temp path.
4. Never log token values; log only the outcome.
5. Test with two stores on the same file: rotate the pair through store B, then assert store A sends the new access token and makes no refresh request.
6. A refresh that fails with HTTP 400 and a message saying the grant was revoked or the account was disconnected is not a rotation race. Do not retry it, and do not keep calling downstream APIs that then fail with 401. Keep the stored state, tell the owner to grant access again on the provider's integrations page, and resume only after they reply.
7. Refresh with the client that issued the token. When credentials move between integrations (a private app to a public widget, a new client id or secret), the stored refresh token still belongs to the old client. Refresh with the old client's credentials first; if the provider rejects them, retry once with the new client's credentials. Log which client refreshed the pair, never the secret. A rejected client secret is not a rotation race either, so do not loop on retries. Find when the grant was lost by grepping the account id in the service journal. If the re-grant means deleting and reinstalling the integration, copy its stored settings to a backup file on the server first, then check after reinstall that they came back. In the report, name the window when the integration was down (first failure to re-grant) and which items ran in it, since leads in that window may need manual handling.
22. Keep one token pair per integration, with one refresher. A second store that serves another API client (a report job, a platform backend) gets an in-memory client with no refresh token. It must not copy the stored pair, because whichever store refreshes second then fails with invalid_grant.
