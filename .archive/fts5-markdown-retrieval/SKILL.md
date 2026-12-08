---
name: fts5-markdown-retrieval
description: Use when FTS5 doc search ranks wrong chunks or drops tables.
category: retrieval
---

# FTS5 Markdown retrieval: chunk, weight, test

Chunk Markdown so each chunk answers one topic, put heading text in its own weighted column, and test ranking on a corpus large enough for IDF to mean something.

- Chunk on heading boundaries. Pack small sections together up to a size cap. Never cut a table row.
- A section longer than the cap splits on line boundaries. Every continuation repeats the section heading, and a table continuation repeats its header row. Otherwise a value loses its row label or its column meaning.
- Cap the repeated heading length (about 150 characters). Hard-slice any single line longer than the cap, or a huge line can loop the splitter forever.
- Collect every heading inside a chunk, not only the first line, into its own FTS column. Weight it well above the body (about 6 against 1). A question that names a section then ranks that section first.
- Stem suffix-heavy languages the same way at index and query time: strip case and plural endings from both sides with one function, or matching fails silently.
- Fold diacritics (`remove_diacritics 2`), and add a transliterated column when the corpus mixes scripts.
- Raise the result limit above what you show, so a table chunk is not pushed out by narrative chunks.

Testing ranking:
- Two documents make IDF degenerate. Add filler documents that share the query's common words, so the rare term carries the weight.
- Assert on the path or heading of the top hit, never on a substring of the body.
- Check a fixture's chunk count before writing a split test. A short page stays one chunk, and the split never happens.
- After any chunker or weight change, rebuild from the real corpus and check the answers that matter, not only unit tests.
