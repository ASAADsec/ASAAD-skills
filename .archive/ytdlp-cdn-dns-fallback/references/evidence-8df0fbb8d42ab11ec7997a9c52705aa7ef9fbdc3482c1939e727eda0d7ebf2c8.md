[download] Got error: [Errno 11002] getaddrinfo failed. Retrying (20/20)...
ERROR: 
[download] Got error: [Errno 11002] getaddrinfo failed. Giving up after 20 retries
---
host: instagram.ftas2-2.fna.fbcdn.net
DNS FAIL
    timeout was 2 seconds.
DNS request timed out.
---
raise JSONDecodeError("Unexpected UTF-8 BOM (decode using utf-8-sig)",
---
dash-726223687202473v 640 vp09.00.21.08.00.01.01.01.00 instagram.ftas2-2.fna.fbcdn.net
dash-798028033171626v 960 vp09.00.30.08.00.01.01.01.00 instagram.ftas1-1.fna.fbcdn.net
---
Navigation to https://instagram.ftas2-2.fna.fbcdn.net/... has not finished, and the tab may still show the page it was on.
Security check failed: the page now in this tab is not the one that was checked, so the script did not run on it.
Error capturing screenshot: Frame with ID 0 is showing error page
---
for f in 3 2 1; do yt-dlp -q --no-warnings -f $f -o "stage/stage_f$f.mp4" "https://www.instagram.com/reel/DXv2zLFsLge/" && break; done
stream|codec_type=video|width=720|height=1280
stream|codec_type=audio
format|duration=57.582630