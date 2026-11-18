---
name: act-on-confirmed-next-step
description: Use when the user replies 'qil', 'do it', or '1 qil 2 xop'.
category: workflow
---

When a turn ends with a concrete offer and the user replies with a short go-ahead, carry out the whole offered step in that turn, including the final merge, push or sync, then report the result. Do not repeat the offer or ask for a second confirmation.

The user often types these replies on a Russian keyboard layout, so the letters come out as nonsense (for example "вфмщь уе" for "davom et", the Uzbek for "continue"). Treat a short reply that is gibberish in the current layout but matches a go-ahead when read as the other layout as a go-ahead, and proceed on it. Do not ask the user to retype.

For a numbered reply to a list of offers, do each numbered item in that turn. "N qil" or "N xop" approves item N. "N tekshir" means check it and report what you found. Items that are gated (server deploy, credentials, decisions the user has not made) stay gated: report them as waiting on the owner's yes.

Stop and ask only when the step goes beyond what was offered, needs a credential or a decision the user has not made, or cannot be checked afterward.
