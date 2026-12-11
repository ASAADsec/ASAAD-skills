---
name: amo-widget-competitor-parity
description: Use when matching a widget to NOVA's form and features.
category: widget-development
---

# Competitor parity for amo_report modules

Bring one module at a time to the competitor's level: read the competitor's module page first, mirror its form, add every function it has that ours lacks, then ship that module as its own version.

- Source the target from the competitor's public module page (WebFetch on its detail URL) and list its settings and "how it works" steps before writing code.
- A competitor's marketing page is often not documentation. If the fetched page is a product listing that omits the mechanics (placeholder/mask syntax, field IDs, trigger delays, phone-field choice), follow its linked setup guide (wiki or docs). If the guide also omits them, record those points as unknown and design our own syntax. Never present an invented syntax as the competitor's.
- Mirror the layout: grouped sections, two-column basics, searchable multi-select, toggles, card-style rule rows with an add button. A plain form is not parity when the competitor uses cards.
- A missing setting is a defect. Cover everything the competitor offers, not just the headline feature.
- Rule lists: show the "no rules yet" empty state only when there are zero rows.
- Add a pytest for each new setting kind, run ruff, then release through `amo-report-widget-release`.
- A new rule that acts on existing records (SLA norms, automations) must not backfill them. Only records that enter the new state after the rule is saved should trigger it. The SLA fix in this episode did this: a new stage norm no longer creates tasks for leads that entered the stage before the norm was set.
- Pool actions (a manager takes a lead from the open queue, "Взять заявку"): exclude the case where the claimer is already the deal's responsible. Otherwise the deal stays in the queue and is redistributed after the timeout. Found in live QA on tex (0.4.74) and fixed before the release; test that the owner's own claim is not redistributed.
- Repeat the same pattern for each remaining module in sequence, and report a module → status table in Uzbek.
