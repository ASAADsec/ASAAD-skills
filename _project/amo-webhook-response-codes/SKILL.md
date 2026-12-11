---
name: amo-webhook-response-codes
description: Use when changing amoCRM webhook routes or response codes.
category: api-integration
---

Never answer an amoCRM webhook (hook, paylink) with a 4xx for a bad or oversized body: amoCRM switches the webhook off after 4xx and it stays off until someone re-enables it by hand.

- Webhook routes read up to the shared body cap and carry on, even when Content-Length is non-numeric or the body exceeds the cap. Log the anomaly server-side and return a success status so the subscription stays active.
- Non-webhook POST routes (thook, sms_dp, sms_bot, JSON routes) may return 400 JSON on bad headers or oversized bodies, so the caller sees the error.
- Turning a silent cut into a 400 is safe only where the caller surfaces errors; check the caller before changing a route.
- Keep one body-size cap constant shared by all POST routes.

Tests: a bad Content-Length on the hook route still gets a success response and the server answers the next request; a non-webhook route returns 400 JSON with the cap enforced.
