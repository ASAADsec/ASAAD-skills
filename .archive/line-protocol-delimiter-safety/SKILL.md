---
name: line-protocol-delimiter-safety
description: Use when text-protocol fields may contain the separator.
category: api-integration
---

# Keep the field separator out of the data

A field that contains the separator shifts every column after it, and a simple consumer reads wrong values without raising an error.

- Choose a separator that cannot occur in any field, or escape or reject it at write time.
- Test with a real value that contains the separator, such as a job name `XAU/USD|45min`. Assert the exact field count the reader expects; a count that drifts from it is the bug.
- Build the reader's test input in the same layout the live consumer receives. A fake with a different layout proves nothing about the consumer.
