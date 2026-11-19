---
name: telegram-bot-owner-lock-and-polling
description: Use when building a Telegram bot's owner lock or poll loop.
category: telegram-bot
---

# Telegram bot: lock the owner, keep the poll loop alive

A single-owner Telegram bot has two failure modes: a stranger gets in, or one exception stops the loop for good.

- Claim the owner only in a private chat (`chat.type == "private"`) and only when `from` is a real user (`isinstance(user, int)`). A channel post has no `from`; without this check the claim code is consumed by `None`.
- Compare the claim code with `hmac.compare_digest`, not `==`, and cap failed attempts.
- Non-owners get no reply. Check owner and private chat before any handler runs.
- Catch `OSError` on the HTTP call, not only `URLError`: `ConnectionResetError` and `RemoteDisconnected` escape a `URLError` catch and crash the process.
- Sleep before retrying on 409 (a second instance or a webhook), 429, 5xx, and any other non-200 response. A loop with no sleep spins hot against the API. Exit on 401, since a bad token never heals.
- Wrap the whole poll iteration, including reindex and state saves, in `try` with a sleep, so one disk or sqlite error does not kill the loop.
- Save `update_id` before handling, then request `offset + 1`. That is at-most-once delivery: a handler crash drops that message rather than replaying it.

- Group chats and topics: a bot that is not an admin of a group does not receive ordinary messages (privacy mode), so it sees only commands or mentions there. Accept group input only for the owner, only in the configured topic (chat id and `message_thread_id` both match), and only when the message mentions the bot or replies to one of its messages.
- Send replies into the same topic by passing `message_thread_id`. A reply without it lands in the General topic.
- Reject any command that carries a secret (an API key or token) outside a private chat: delete that message at once, then reply only in private. Never let a group see the value.
- Send private-only output (reminders, personal notes) to the owner's private chat even when the request came from a group.
- The Bot API cannot read a group's past messages. To load an existing topic's history, export it from the Telegram Desktop client (group menu, export chat history, JSON, files only, mind the 8 MB limit) and rebuild the topic from the reply chain that starts at its topic_created message. Live messages after that need the bot to be an admin, then archive them as they arrive.
- An archive-only topic: store every message (scrubbed of secrets first), and send nothing back in that topic.

Source of these rules: a security review of a single-owner bot, findings MEDIUM 3 and 4 in the trace; a later group-topic rollout that exposed the privacy-mode and thread-id gaps.
