# Secret handoff during bot or server setup

- Ask for a credential only where it is needed. Say exactly which value is missing and why, in one line.
- Test a supplied token or key with one live call before writing it to config. Report the result in one line, without echoing the secret.
- While the bot waits on the user (for example a `/start` message to learn the chat id), finish everything else and poll in the background. Report what is pending.
- When the user replies with numbered picks, build all picked items in one pass, then test and deploy once.
- Never store a secret in a source file or a chat log. Put it in an env file with restricted permissions.
- When the user must type a sign-in code or password, name the exact field and where it is, then stop. Do not generate or fill that field yourself unless the user asks for that step. If a secret shows up in a screenshot or the chat, say so once, tell the user to rotate it, and do not repeat it.
- If the secret-request tool fails (for example `thread_credential_required`), do not retry it. Ask the user to paste the value in chat, one line, naming the field.
- For a Telegram bot token, check it with `getMe` before writing it anywhere. To learn the chat id, have the user send `/start` to the bot, then read `getUpdates` and take `message.chat.id`.
- Before any `git add`, add the env file to `.gitignore` and grep the repo for the token's prefix and the full value. Commit only if the grep is empty.
- A secret the agent generates itself (for example a bridge token) is created on the server and never printed. Hand it to the user through an owner-only chat command that replies only to the user's own chat, so the value never enters this chat.
