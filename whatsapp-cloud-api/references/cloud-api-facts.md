# WhatsApp Cloud API facts (Telegram-Chat)

## Meta error handling (cloud.py)
- 131047: last customer message more than 24 hours ago. Plain text is refused; a template is needed. Operator text shown.
- 131026: not delivered. Customer has no WhatsApp or an old app version.
- 131053: file rejected (format or size). Limits: image 5 MB, video 16 MB, audio 16 MB, sticker 100 KB.
- 190: token expired or revoked. Operator must reconnect the number on the company page.
- TRY_AGAIN = {1, 2, 4, 80007, 130429, 131000, 131016, 131056, 133004}.

## amoCRM chat hooks
- Status field: `status_code` (int). Error fields `error_code` and `error` apply only when status_code = -1.
- The doc does not name the reply/quote context field. Read the local amo_chat-webhooks doc; web search did not return it.
- Quote payload `embedded_message`: `id` (chat API message id) or `msgid` (integration message id).

## Schema (migration 0016)
- whatsapp_accounts: phone_number_id (unique), waba_id, token_encrypted.
- chats: wa_user_id (indexed). messages: wa_message_id (indexed), wa_status.

## Verification seen
- Migration subset: 138 passed.
- Full suite after the WhatsApp change: 2216 passed, ruff clean.
- Live-form and browser checks were not run; tests used faked Meta and amoCRM responses.
