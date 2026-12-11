---
name: amo-automation-backfill-guard
description: Use when changing amoCRM timed task or alert automations.
category: amo-widget
---

A timed amoCRM automation must act only on events that happen after the rule's own start time. Items already sitting in the state when the rule is enabled are baseline and are never acted on.

- Store the rule's start (per stage or per rule) in module state when it is first set; skip any item whose entry time is earlier than that start.
- Keep the start stable across runs; do not reset it on each save or tick.
- Test the switch-on case: a lead already in the stage when the norm is set produces no task on the first run; a lead that leaves and re-enters afterwards produces exactly one.
- When old tests assume the old behavior, set the start in their fixtures rather than deleting them.
- Before deploy, count the rows the rule would touch on the live account against the expected new events; a count far above that means the guard is missing.
- A new automation or alert ships default-off for existing client accounts. Enable it per account only after the owner says yes. Self-checks that read amoCRM page selectors (for example a guard button that must exist on the page) stay owner-only until those selectors are verified on the live account; a missing selector alerts the owner, never a client chat. The 0.4.103 no-result backstop defaulted to "note" for every client, wrote notes on deals and sent Telegram alerts for tasks managers had closed in the mobile app; the hotfix changed the server default to off and the widget default must follow in the next release.

Keep the state in the module's own state file so other modules are unaffected.