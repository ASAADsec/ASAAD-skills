---
name: propagate-changed-fact-everywhere
description: Use when a public price or fact changes in many places.
category: change-management
---

# Propagate a changed fact to every copy

Rule: changing a public fact means finding every copy of it, including structured data and third-party listings, updating them in one change, and then checking each live copy.

1. Search the old value across all repos and text, in every format: with and without thousands separators, with currency words, and in each language.
2. Check the surfaces most often missed: app or widget strings, marketplace or store listing text and card descriptions, docs, tests and fixtures, and structured data such as JSON-LD `offers` and meta tags.
3. Update all copies in one change. If a copy sits in a moderated listing, note that a new review may be required.
4. After deploy, fetch each live URL and grep for the new value and the absence of the old one. Check every language version.
5. Report the list of copies changed and the list verified. Name any copy you could not reach.
