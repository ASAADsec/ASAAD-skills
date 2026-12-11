---
name: testimonial-reel-montage
description: Use when a client's testimonial says the presenter's name.
category: video-montage
---

# Testimonial reel: presenter cut-ins

Rule: every time the client's speech names the presenter, cut to the presenter's own stage clip for 2–2.5 s on that word, then return to the client. The client's voice keeps running over the stage shot.

## Find the name hits

- Speech-to-text misspells the name. In the client take it came out as `lazibik`, `akhazi`, `Hazeru`, `hazarikunda`, not as "Лазизбек". Search fragments (`az`, `lazib`, `hazi`, `hazer`) and judge by context.
- Read word starts and ends from the word-timing json (keys `s`, `e`, `w`) and list the matches with their times.
- Confirm each hit on the contact sheet or by listening before cutting.

## Build

- Get the stage clip. If its CDN host fails (network or DNS), fetch the same file from the alternate CDN host the source page lists (`ftas2-1` worked in this job).
- Place cut-ins in the reel spec (`reel.json` shots, per CLAUDE.md) at the word times found above.
- Check the whole result with one contact sheet, not separate screenshots.
