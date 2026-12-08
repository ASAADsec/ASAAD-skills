---
name: narration-pronunciation-fixes
description: Use when TTS narration says a brand or Uzbek word wrong.
category: voiceover
---

Fix pronunciation in the spoken text only, and keep the on-screen subtitle correct. Then verify and ask the owner to listen, because the agent cannot hear the audio.

## Steps
1. Respell a brand word the way it should be said, letter by letter where needed (for example "amoCRM" spoken as "amo Si-Ar-Em"). Check it on the next render, since a respelling can work on one voice and fail on another.
2. Write Uzbek Latin with the proper apostrophes (o‘, g‘): "ko‘pchilik", not "kopchilik". The apostrophe-less form was read wrong.
3. Keep the subtitle or caption text in its correct spelling. Only the TTS input changes.
4. Transcribe the generated audio to check the words. A transcript in another script (Persian letters for an Uzbek phrase) shows what was heard, not whether it is right.
5. Measure key word timings from the transcript, not from character share, before cutting an effect to a word.
6. Send the owner the audio clip and ask them to confirm the name and phrase by ear before the video ships.
