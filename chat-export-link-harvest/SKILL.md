---
name: chat-export-link-harvest
description: Use when reading links from an exported Telegram chat.
category: research
---

# Harvest links from a chat export, then read the public pages

Work from the local export, not the chat app. Pull the links out, dedupe them, then fetch public metadata for each.

1. Find the export: `Downloads/Telegram Desktop/ChatExport_<date>/result.json`. Read it as UTF-8 with Python in isolated mode (`python -I`).
2. A message's `text` is a string or a list mixing strings and dicts with a `text` key. Join both before searching.
3. Extract links with a regex and dedupe, keeping first-seen order. Save the list to the scratchpad.
4. Public Instagram post captions need no login. GET `<post url>/embed/captioned/` with a browser User-Agent. `class="UsernameText"` holds the author and `class="Caption"` the caption. Sleep about 1.5 s between requests. Record failures per link instead of stopping.
5. Write a compact digest (one line per link, caption trimmed) and read the digest, not every raw file.
6. Report the counts (links found, captions obtained) and name the links that failed.
