---
name: amocrm-operations
description: Use when editing amoCRM owners, triggers or widget publish.
category: crm-operations
---

# amoCRM operations: measure first, ask before any change, never submit to moderation without a named yes

Measure the current amoCRM state before proposing anything. Add no automatic distribution, trigger, task, or moderation submission without an explicit owner answer that names the change or the version.

## Account operations (lead owners, triggers, tags, tasks)
- Count leads per responsible user in each pipeline before proposing anything. Ask how new leads are split: manual, round-robin trigger, or by channel.
- Triggers only add. A tag trigger never removes an older result tag. amoCRM has no "on field change" trigger, so use a call-result tag as the signal.
- Create no trigger-driven tasks unless the owner asked. Re-check every trigger after a pipeline edit and report it as unverified until a real event fires it.
- The "required for pipelines and stages" flag is enforced only in the UI. Put a reminder on the lead instead.
- Message templates and system won/lost stage names are UI-only: list them as manual steps for the owner.

## Marketplace widget: moderation and publish
- Confirm which archive went to moderation from HISTORY.md and the archive's manifest.json. If the versions differ, stop and ask.
- Upload, withdraw and "test it" requests do not authorize «Отправить на проверку». Stop there and ask for a yes that names the version, from the current conversation.
- Test a new archive on the tex private integration first, then ask. Check the card, «Что нового» and the moderator text against the archive and the code before the yes.
- Details: references/marketplace-publish-verify.md

## Private test integration and install
- Creating it is a test step: name the account in the report and keep it marked as a test. Tick only the scopes the widget calls.
- Install codes are single-use and go in a POST body, never a URL query. Verify through the server log and the page's widget registry, not the left-menu item.
- Details: references/private-integration-install.md

## MS IIKO order widget
- Weight items take decimal quantities. The widget only adds to an order and cannot lower an amount, so never build a decrease button.
- Key DEMO routes to the internal demo iiko: use it for moderator checks and local runs only.
- Details: references/iiko-widget-rules.md
