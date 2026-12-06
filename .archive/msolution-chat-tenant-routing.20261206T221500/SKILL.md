---
name: msolution-chat-tenant-routing
description: Use when bot chat routing fails for platform-linked chats.
category: bot-integration
---

# Chat-to-tenant routing in the msolution bot

Resolve a chat to its tenant through a cached reverse index (chat id to account id), built once at startup and refreshed on a miss with a throttle. Never scan the whole store on every message: `store.all()` reads from disk.

- Give platform accounts a synthetic org with an empty roles map, so the role default (`DEFAULT_ROLE`, boss) grants every read command. Check the default before you rely on it.
- Keep admin-only, organization-changing commands (such as `/newclient`) gated to admins even when a platform chat resolves. Re-check this list whenever a command is added.
- Test both paths: a bound platform chat and an unbound chat. Local tests prove routing only; state that the live bot was not checked unless you checked it.
