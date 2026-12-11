---
name: instagram-reel-publish
description: Use when posting a video as an Instagram Reel.
category: social-publishing
---

# Instagram Reel publish via connector

The working route is the connector, not a public file host. Before proposing any other route, search past sessions for the one that worked; the user corrected a made-up hosting suggestion with "аввал конектор оркали жойлар эдинг".

1. Show the user the caption and the account. Publish only after an explicit yes.
2. Upload the MP4: media_upload (filename, content_type video/mp4), then curl PUT to upload_url, then media_confirm (type video, media_id). The returned CloudFront url is the public video_url.
3. execute_action with connector "instagram", action "create_video_post", account = the Instagram account id, params {video_url, cover_url, caption, share_to_feed: true, is_ai_generated}. cover_url is required by the user: never publish a Reel without a cover. Set is_ai_generated true only for AI-generated footage; a real shoot is false.
4. Verify with get_data (fields media_id, media_permalink, media_type, timestamp; filter media_id eq the returned id). There is no get_media action. The data can come from cache, so say so if the row is missing or stale.
0. Before step 1, make a 1080x1920 cover jpg (Remotion Cover composition: client frame + dark bottom gradient + orange pill + big quote; text inside the centre 1080x1440 grid-safe area), upload it the same way (type image) and pass its CloudFront url as cover_url.
5. A cover cannot be changed through the API after publishing; if one was missed, the user sets it in the app (Edit > Edit cover).
