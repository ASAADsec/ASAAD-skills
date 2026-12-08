---
name: huggingface-download-recovery
description: Use when a Hugging Face model download stalls mid-blob.
category: setup
---

# Hugging Face download recovery

When a model download stops growing, do not keep waiting on it. Stop the stale downloader, relaunch it with the Xet transfer disabled, and confirm every file is complete before using the model.

1. Confirm the stall: measure the `.incomplete` blob size, wait 20 seconds, measure again. No growth means stalled.
2. Find duplicates before relaunch: list processes whose command line names the download or model script, and stop only the ones you started, by PID. Parallel downloads race for the same blob.
3. Probe the network with a ranged request to the model file's `resolve` URL. Several MB/s means the client is at fault, not the link.
4. Relaunch in the background with `HF_HUB_DISABLE_XET=1` and `HF_HOME` on a drive with free space, using `snapshot_download(repo_id, max_workers=4)`. Read progress with a notification or a Monitor loop, not a sleep chain.
5. Verify: compare each file on disk with the sizes listed by `https://huggingface.co/api/models/<repo>`, and the total with the reported total. Only then report the model as ready.
