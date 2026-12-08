---
name: ssh-key-access-setup
description: Use when adding SSH keys to servers that refuse passwords.
category: ssh
---

# SSH key access when password login is off

When a host refuses passwords, `ssh-copy-id` will fail. Do not retry it. Append the new public key through a session that already has key access, then verify key-only login.

1. Create the key on the connecting machine: `ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519` with an empty passphrase. From PowerShell, `-N ""` can be mangled into a literal quote string, so run ssh-keygen through `cmd /c`, or confirm the key loads without a passphrase.
2. Append the public key using a working key. Add it to `authorized_keys` only if the line is not already present (`grep -qxF`).
3. Verify from the connecting machine with `ssh -o BatchMode=yes <host> 'echo ok'`. BatchMode fails instead of prompting, so a pass proves key auth works.
4. Add a `Host` alias in `~/.ssh/config` for repeat use.
5. Tell the user which account received the key. A root key gives full host access to anyone who can use that machine.
