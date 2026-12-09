---
name: act-on-user-handoffs
description: Use on 'qil'/'do it' replies, manual steps, or bot setup.
category: workflow
---

# Act on the user's go-ahead and hand-offs, then keep working

When the user approves an offered step, or takes a step onto themselves, carry out everything approved that does not depend on their missing input. Do not repeat the offer, and do not stop the whole task.

## Go-ahead replies ("qil", "do it", "1 qil 2 xop")

- A turn that ends with a concrete offer, answered by a short go-ahead: carry out the whole offered step, including the final merge, push or sync, then report the result.
- Users often type these on the wrong keyboard layout: "вфмщь уе" means "davom et". Read a gibberish short reply as a go-ahead when the other layout makes it one. Do not ask them to retype.
- Numbered replies: "N qil" or "N xop" approves item N; "N tekshir" means check item N and report.
- A numbered list of findings (for example an audit) answered with "N tuzat" means fix item N as a defect, and "N qil" means do item N as an approved task. Carry out every numbered item in one pass, then report each with its result. An item marked "qil pm ga yozsin" (or similar) means do the item and draft the message for the named person to send. Do not send it yourself.
- "shu yerda qil" ("do it here") after you proposed a separate session for a stage: do the stage in this session. If opening the session is refused, do not retry it; split the stage across parallel subagents and finish it here.
- Gated items (server deploy, credentials, undecided choices) stay gated: report them as waiting on the owner's yes.
- A go-ahead covers only the step that was offered. Stop and ask when the step goes beyond it or needs a credential or decision the user has not made.

## User hands a step back to you ("o'zing qil", "do it yourself")

- When the user says they did not understand the steps, or that you have computer access and should do it, drive the screen yourself with the available computer-use tools. Do not send a second list of steps.
- Hand back only the step the tools cannot reach (a login, a click the user must authorize, a secret). Say exactly what to do in one line, then wait for "tayyor" or the equivalent.
- Never type a secret into a window. Write it to a file the program reads, and report only that the file exists.

## User takes a manual step

- Continue every item that does not depend on that step.
- For unanswered open questions, take the safest default (one that cannot damage live data or send messages), implement it, and list each choice with its reason so it can be reversed.
- Never invent the result of the pending step. Mark only the dependent items as waiting, and name the exact input needed.
- Give the location in the same message that asks for the step: the exact page or URL, the field or button, and the exact reply to send back. A message that said only "enter the token in the tex settings" got a "where?" reply on 2026-12-08.
- Still stop for money-spending or irreversible actions, live publishing or deploys not explicitly offered, and anything that bypasses a protection gate.
- Report only what was observed: "staged" or "pushed" is not "working". Verify live state before claiming a feature works.

## A permission check blocks an action

- When the auto-mode classifier denies a step (for example adding a Startup shortcut), do not retry it through another tool or route. Give the user the exact manual steps in a few lines, keep the rest of the task going, and say the step is theirs.

## Finish the leftovers, then shut down

- When the owner says to finish the unfinished work and then shut the machine down, finish every in-progress item that can end in this session, and start no new long job.
- If anything is still running, or is waiting on the owner's input, do not schedule the shutdown. Report what is open and ask. Shutting down ends open sessions and background agents.
- A bare "davom et" is not the shutdown order. When you asked "shut the machine down now?" and the reply is "davom et" or any other reply that does not name the shutdown, keep working and ask again. Schedule it only on an explicit yes to that question.
- When nothing is left, schedule the shutdown as ordered and report the final state in one short list.

## Your own waits stay in the turn

- When the result you need is a background job, a log still filling, or a deploy you started, keep polling in the same turn (sleep, read, check) until it finishes or a decision is needed. Do not end with "I'll continue when it lands"; the user then has to write "davom et" to get the work moving.

## Set up a bot or server yourself

Carry the setup through (install, configure, deploy, start, verify). Ask only for the secret, at the point it is needed, and say in one line which value is missing and why.

- Test a supplied token with one live call before writing it anywhere (for a Telegram token, `getMe`). Report the result without echoing the secret.
- To learn a Telegram chat id, have the user send `/start` to the bot, then read `getUpdates` and take `message.chat.id`.
- While the bot waits on the user, finish everything else and poll in the background. For numbered picks, build all of them in one pass, then test and deploy once.
- If the secret-request tool fails (for example `thread_credential_required` outside a T3 thread), do not retry it. Ask the user to paste the value in chat, one line, naming the field.
- When the user must type a sign-in code or password, name the field and stop; do not fill it yourself. If a secret shows up in a screenshot or the chat, say so once and tell the user to rotate it.
- A secret the agent generates is created on the server and handed over through an owner-only chat command that replies only to the owner's own chat. A key the user must give the bot goes through the same command in a private chat; the bot deletes the message and refuses it in a group.
- Never store a secret in a source file or a chat log; use an env file with restricted permissions. Before any `git add`, add that file to `.gitignore`, grep the repo for the token prefix and the full value, and commit only if the grep is empty.
- The full procedure, including Telegram steps and secret-hygiene checks, is in references/secret-handoff-setup.md.
