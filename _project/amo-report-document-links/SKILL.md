---
name: amo-report-document-links
description: Use when a generated document link expires or breaks.
category: amocrm-automation
---

# Generated document links rebuild from a snapshot; they never expire

A link to a generated file must keep working after its cached file is deleted. Save the inputs next to the output, treat the rendered file as a cache, and rebuild from the snapshot on a miss.

- Snapshot per document: template id, filled values, name, language, time. The rendered .docx is a cache with its own limits (days and file count), oldest deleted first.
- Rebuild from the snapshot, not from the current lead, so an already-sent contract does not change.
- Past the link's lifetime, or when the template was deleted, return an HTML 410 page in the user's language with "create the document again in the lead card". Never return raw JSON to a browser.
- Format field values by the `field_type` amoCRM already sends: dates as dd.mm.yyyy, money with spaces, checkbox as the language's yes/no, select as the option labels. This needs no extra API call.
- Dates such as {{date}} and {{lead.created}} use an explicit zone (Asia/Tashkent via ZoneInfo) with a fixed UTC+5 fallback. Server localtime gives the wrong day for early-morning local times.
- Trigger-made documents: skip a second one for the same template and lead within 24 hours. The manual button always creates one.
- Old files without a snapshot stay until their lifetime ends. Do not invent a snapshot for them.
- Tokens are random 128-bit values looked up by file name. Put no secrets in URLs.