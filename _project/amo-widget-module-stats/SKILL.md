---
name: amo-widget-module-stats
description: Use when a configured widget module says nothing was done.
category: widget-development
---

# Module status text must cover configured-only modules

`module_stats` in `platform/value.py` builds per-module status only from background counters in `state`. Card-side modules (hide_by_value, hide_by_user, hide_pipelines, field_hints, money_fields, checklists, other_deals, deal_copy, mass_deals, task_guard, uz_ui) never write counters, so they showed "nothing done yet" even when saved.

- Any status line derived from counters must also read the saved settings. Use the `configured(rec, i)` helper: rule count for rule-based modules, a "set up — works in the card" line for flag-based ones.
- Counters win when both exist: merge with `out.setdefault`, so the configured text only fills gaps.
- Side-panel "how it works" steps differ by module kind. Background modules say the result appears within minutes; card-side modules say save, then refresh the amoCRM card. Keep the `sd_s2c`/`sd_s3c` variants for card-side codes.
- Add a test per kind: a record with settings and no `state`, and a record with `leadwatch` counters that must win.
- Keep uz, ru and en strings in step; use the `amo-widget-i18n-keys` skill for the audit.
