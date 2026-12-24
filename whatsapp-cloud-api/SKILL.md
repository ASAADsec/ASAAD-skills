---
name: whatsapp-cloud-api
description: Use when touching WhatsApp Cloud API or Meta webhooks.
category: messaging-integration
---

# WhatsApp Cloud API in Telegram-Chat

Keep Meta-specific handling in app/whatsapp/cloud.py and its routes. The amoCRM relay is shared with the QR (WAHA) path, so changes there must keep both working.

- Verify the signature of every inbound Meta webhook against the app secret before parsing. Never accept an unsigned payload.
- Error 131047 (24-hour window closed) is shown to the operator as text, not retried. Only codes in TRY_AGAIN are retried. Other codes show Meta's own text.
- The amoCRM status field is `status_code` in the chat-hook doc. The code once used `delivery_status`. Check the doc before naming a field.
- A conftest autouse fixture forces CLIENT_REPORT_RETIRED=False. A test about retired behaviour must enable the flag itself.
- Check migrations against a throwaway Postgres (initdb on a non-default port): upgrade head, check, downgrade to the previous revision, upgrade head. Never touch the live database.
- Before committing, pytest and `ruff check .` must both exit 0. CI runs the same gates. A local pass does not replace a green CI run.

Error table, amoCRM fields and test counts: references/cloud-api-facts.md
