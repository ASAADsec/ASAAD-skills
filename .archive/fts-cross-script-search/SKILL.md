---
name: fts-cross-script-search
description: Use when keyword search misses Cyrillic/Latin matches.
category: search-indexing
---

# Make keyword search match across scripts

A query in Latin misses a document stored in Cyrillic, and the reverse. Fix it in the index, not in the query text alone.

- At index time, add a transliteration column to each chunk that contains Cyrillic, and leave it empty otherwise. The character map must cover multi-letter outputs (ch, sh, ts, yo, yu, ya, o', g') and the language's own letters.
- At query time, search the query and its transliteration together, so both scripts are tried.
- Give the new column its own rank weight, lower than the main body, so a direct match still outranks a transliterated one.
- Test both directions: a Cyrillic doc found by a Latin query and the reverse, plus a Latin-only doc whose ranking must not change.
- Rebuild the index after each deploy so the new column exists, then check three real queries live on the server.
