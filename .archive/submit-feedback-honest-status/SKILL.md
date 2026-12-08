---
name: submit-feedback-honest-status
description: Use when a form or submit button must show sent or failed.
category: frontend
---

# Submit feedback must report the server's real outcome

A success screen is a claim. Show "sent" only when the server's response says so, and give each rejection its own message.

- Treat a response as accepted only when the body or status confirms it (for example `data.ok === true` on a 2xx). A resolved `fetch` is not success: a 429 or 500 with a JSON body still resolves.
- Map rate limits (429, or an error code such as `too_many`) to a distinct result, not to `null`. A caller that treats `null` as "accepted" will show the success screen for every failure.
- Return a shape the caller can branch on (`{limited: true}`, `{error: ...}`, or the success payload). Grep every `.then` consumer of the function before changing its return, and update each one.
- Write the user-facing rejection text in every locale the page serves, and include a human fallback (a phone number or a contact route) when the request cannot be retried.
- Log the detail on the client or server (status, error code, stage). Keep the visible message generic.

Verify in a live browser, not only by reading the code:
1. Override `window.fetch` for the endpoint to return the rejection status and body, click the control, and screenshot the result. The rejection message must show, and the success text must not.
2. Restore `fetch` and repeat on the success path, so the success text still appears.
3. Check each locale of the page.
