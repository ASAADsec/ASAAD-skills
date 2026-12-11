---
name: serve-local-preview-over-http
description: Use when a browser tab rejects a local HTML preview file.
category: browser-preview
---

# Serve a local preview over http

Directive: when a browser tab tool will not open a local HTML file, serve its folder on 127.0.0.1 and open the http URL.

## Steps

1. Put the `cd` and the server in one background command. A background shell's `cd` does not carry to later commands: `cd <folder> && python -m http.server <port> --bind 127.0.0.1`, run in background.
2. Navigate the tab to `http://127.0.0.1:<port>/<page>.html`.
3. If you resized the viewport to check a phone width, reset it to the desktop preset when you finish. The tool clears it at turn end, but say so if you leave it set.
4. Stop the background server task when the preview is no longer needed.

Use a port that is not already taken. If the page still does not load, check that the file name in the URL exists in the served folder.
