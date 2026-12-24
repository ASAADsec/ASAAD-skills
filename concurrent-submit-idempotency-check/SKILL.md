---
name: concurrent-submit-idempotency-check
description: Use when verifying a submit endpoint has no duplicates.
category: testing
---

# Verify duplicate-submit guards with a live burst

Rule: a dedupe guard is proven only by observed behaviour: concurrent identical requests, a repeat after success, and a different payload, followed by a count of downstream records and a server log check. Reading the code is not proof.

1. Use a test account or demo environment only, never production.
2. Send two identical requests concurrently (Promise.all or parallel curl). Expect one accepted and one "already in progress" rejection.
3. Send the identical payload again after success. Expect a rejection that names the existing record, not a second record.
4. Send a different payload. Expect a new record, which proves the guard is not too broad.
5. Count records in the downstream system (CRM field, POS order list), not only the response bodies.
6. Read server logs for the same window (for example `journalctl --since`). Expect exactly one "created" line per accepted request.
7. Test the legitimate resend path too, such as a resend after an intentional cancel.
8. Report what was not covered, for example a timeout mid-request, which needs an injected failure.
