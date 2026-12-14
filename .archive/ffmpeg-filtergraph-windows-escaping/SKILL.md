---
name: ffmpeg-filtergraph-windows-escaping
description: Use when ffmpeg drawtext fails on Windows C: font paths.
category: video-editing
---

# ffmpeg filtergraph escaping on Windows

Never put a Windows drive path (`C:/...`) inside a filtergraph option value. The colon ends the option, and ffmpeg reports a parse error at a path that looks correct to you.

Do this instead:

1. Copy every font file the filter needs into the working directory (for example `segoeuib.ttf`), and write any drawtext text into a file there (`textfile=note.txt`).
2. Pass bare file names inside the filtergraph, and set `cwd` to that working directory when you launch ffmpeg, so the output path is relative too.
3. Run with `-v error`, check the return code, then confirm the result with ffprobe (duration, stream count).

Failure signature: `No option name near '/Windows/Fonts/...:textfile=C:/...'` followed by `Error opening output file`. The option parser split on the drive colon. Fix the path, not the escaping.
