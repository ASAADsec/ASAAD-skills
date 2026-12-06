---
name: amocrm-salesbot-setup
description: Use when fixing amoCRM Salesbot replies or triggers.
category: crm-operations
---

# Salesbot replies: fit the channel limit, re-check the trigger

Build the bot, then prove it with a real inbound chat. A preview run is not an inbound event.

- Instagram refuses messages over 1000 characters. Count the text before saving and trim it; a bilingual price list was cut to about 970 characters to send.
- Bilingual bots send one block per language. Every menu button and reply carries a back button that returns to the menu step.
- The trigger hangs off a pipeline stage. A stage edit can detach it silently, so after every pipeline change open the bot list and confirm the trigger still points at the stage new chats land in.
- If step links will not attach by mouse after several tries, stop and tell the owner, offering the built-in assistant or a manual step, instead of spending many clicks.
- Report a bot as configured and unverified until a real inbound message has fired it.
