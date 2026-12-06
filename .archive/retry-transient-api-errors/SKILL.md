---
name: retry-transient-api-errors
description: Use when an API sync hits timeouts or 429/5xx errors.
category: api-integration
---

# Retry transient API failures without creating duplicates

Retry timeouts, connection resets, 429 and 5xx responses with backoff (for example 2, 5, 15 and 45 seconds, then stop and log). Do not retry 4xx validation or auth errors; fix the input or the credential instead.

- A timeout on the first run is not a verdict on the integration. Put the retry loop in the script before its first scheduled run.
- Before a create call that a retry could repeat, look the record up by an external key or by name plus source id, and create only when it is missing. A retry after a timeout otherwise creates the same record twice.
- Log each attempt with the endpoint and status code, never the token. Report the final state from a re-read, not from the last request.
- Test the path with a stub that times out once, and confirm the script recovers without a second record.