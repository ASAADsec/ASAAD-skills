---
name: api-fixture-matches-live-payload
description: Use when a fixture mocks an API payload or event feed.
category: testing
---

# Match fixtures and filters to the live payload

Before a filter or test relies on a field of a third-party payload, read one real response from the live API and copy its shape and sentinel values into the fixture. Do not infer fields from memory or from a neighbouring endpoint.

- A field the filter reads (for example `created_by`) must be present in the fixture with the live value, including the sentinel the API uses for automated actors (such as `0` for a robot), not an absent key.
- A fixture that omits the field passes a filter that breaks in production, so the test proves nothing about the live path.
- Put the sample's source (endpoint and date) in a comment beside the fixture.
- After shipping, run the same filter on one live record and report the count, not only green tests.
