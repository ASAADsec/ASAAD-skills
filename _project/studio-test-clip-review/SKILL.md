---
name: studio-test-clip-review
description: Use when a phone test clip needs studio setup feedback.
category: video-production
---

# Studio test-clip review

Judge a phone test clip of a home or office video setup by measured frames and levels, not by impression. Reply with a short prioritized fix list, then ask for a new test with the same framing.

## Steps

1. Probe the file:
   `ffprobe -v error -show_entries stream=width,height,r_frame_rate,color_transfer,color_primaries:stream_side_data=rotation -show_entries format_tags=com.apple.quicktime.model -of compact <file>`
   Note rotation (-90 means a portrait phone frame), fps (60 means suggest 30 for Reels), color_transfer (HDR or HLG means suggest HDR off), and the device model.
2. Take 3 to 4 stills at 10, 40, 70 and 95 percent of the duration, scaled to 900 px high, and read them. Only a frame with no handheld drift can judge lighting; say which frames were usable.
3. Measure audio: `ffmpeg -hide_banner -i <file> -map 0:a:0 -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"`. A mean near -30 dB or quieter means a weak built-in mic; near -50 dB or quieter means a nearly silent take. Check that speech is actually present before judging the voice. If there is no speech, say so and judge level only.
4. Check the setup against this list, in order of impact: face light at about 45 degrees with a soft diffuser; backdrop at least 1 m from the light and off the fabric hotspots; a background or hair light behind the subject; camera at eye level, not high; 30 fps; exposure and focus locked (AE/AF lock); an external lav mic for voice.
5. Reply in the user's language: what is good, then at most 4 to 5 fixes, then the retest instruction (tripod, still, 10 to 15 s of speech, send again).
6. State the limits: how many frames were seen, and that audio was judged by level unless it was actually listened to.

Never write "the whole video is fine" from a sample of frames.

Session log of past test clips and fixes: references/studio-test-log.md
