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
7. No export file yet (the chat is open only in the Telegram Desktop app): ask the owner before driving the app. With permission, open the chat, choose Export chat history, pick JSON, exclude photos and media, and set the date range, to keep the file small. Read the result as in step 1. Never click delete on selected messages; clear the selection instead.
8. If the embed request returns a login wall or only a like count, the caption is unavailable. Take the text from the chat export and mark the link "caption not public" in the digest. Do not report it as harvested.
