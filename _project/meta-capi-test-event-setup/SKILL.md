---
name: meta-capi-test-event-setup
description: Use when setting up Meta CAPI test events.
category: integrations
---

# Meta Conversions API test-event setup (amoCRM MS Platform)

The agent never types, pastes or stores a Meta access token. The user creates it in Events Manager, pastes it into the module and clicks Сохранить. The agent handles everything else and verifies it.

## Steps

1. Events Manager: open the dataset, then Тестирование событий. The channel selector defaults to "Офлайн"; switch it to "Сайт" before reading the server-event instructions.
2. Copy `test_event_code` from the server-events block (Убедитесь, что события сервера настроены правильно).
3. In the MS Platform CAPI module the user pastes the token (once) and the test code, then clicks Сохранить. Confirm the "Сохранено" status.
4. The module exposes only a boolean. If the token field reads "saved — leave empty to keep it", a token is stored; an empty field means none is stored.
5. Send one test lead through the stage that maps to an event, then check Events Manager test events for it within a few minutes.
6. Remove the test code after the test. While it is set, real leads go out flagged as test.
7. Send the test lead by moving an amoCRM lead into a stage mapped to an event, after the module is saved. Stage-to-event mapping in this account: Kvalifikatsiya → QualifiedLead, Check-up onlayn uchrashuv → Meeting, Shartnoma va to'lov → Purchase. A lead created before the save sends nothing. Success shows in the module as "Отправлено: 1 · ошибок: 0" with "✅ #<lead id> · QualifiedLead".
8. Events Manager can lag up to 30 minutes in Overview. The Test events view may stay empty after a page reload; check Overview before calling the test failed.
9. Ask the owner whether to delete the test lead and test contact. Do not delete CRM records on your own; deletion cannot be undone.

## Pitfalls

- The access token is shown once in Events Manager. If the copy is lost, regenerate it (Сгенерировать маркер доступа) and have the user paste the new one.
- Navigating or reloading the module page discards unsaved input. See the browser unsaved-edits rule before touching that tab.
- Run only the amoCRM MS Platform CAPI module. Do not also deploy the standalone Node service in Documents\amocrm-meta-capi: both send the same events and Meta counts them twice.
