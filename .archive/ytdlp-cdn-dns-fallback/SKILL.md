---
name: ytdlp-cdn-dns-fallback
description: Use when yt-dlp hits DNS errors on a video CDN host.
category: media-download
---

# yt-dlp CDN DNS fallback

A `getaddrinfo failed` (Errno 11002) is a DNS failure on the single CDN host that one format points at, not a network outage. Do not retry the same format; switch to a format whose host resolves.

## Steps

1. Stop retrying the failing `-f` expression after the first DNS error.
2. List formats and their hosts: `yt-dlp -J URL` piped to a parser that prints `urlparse(f['url']).hostname` per format id.
3. Test each host before downloading: PowerShell `[System.Net.Dns]::GetHostAddresses($h)` inside try/catch.
4. Download a progressive format (one id with audio plus video, no merge) whose host resolves, trying ids in order: `for f in 3 2 1; do yt-dlp -q --no-warnings -f $f -o "stage/x_f$f.mp4" URL && break; done`.
5. Verify with ffprobe (`-show_entries format=duration:stream=width,height:stream=codec_type`) before using the file.

## Pitfalls

- On Windows, `yt-dlp -J | python -c "json.load(sys.stdin)"` fails with "Unexpected UTF-8 BOM". Read the JSON with `encoding='utf-8-sig'` or run Python with `-I`.
- Do not open the raw CDN media URL in a browser tab to save it. The tab shows an error page, a page-script download is refused by a security check, and screenshots fail with "Frame ... showing error page". Use the format fallback instead.
- A merged `bv*+ba` download can fail on the merge step even when a single progressive id works.
