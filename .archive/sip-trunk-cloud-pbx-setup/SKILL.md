---
name: sip-trunk-cloud-pbx-setup
description: Use when connecting a carrier SIP line to a hosted PBX.
category: telephony
---

# Connect a carrier SIP line to a hosted PBX

A line is not working until three things are true: the PBX-side line is saved, the carrier allowlists the PBX source IPs, and the routing schemes point at the line. Check all three; a saved form alone proves nothing.

## Rules

- Before adding a line, search the account for the same login or number, including any old account the provider still has. The same login on two accounts makes the carrier register both, so calls ring on either one at random.
- Store the number in the format the PBX expects (for Sipuni: digits, no plus sign, under the name shown to the user). Record the exact field values you entered.
- Set the incoming scheme and the outgoing "external number" choice separately. A default block may still hold a deleted entry; replace it.
- Click the apply-changes button after saving schemes. Saved but not applied is not live.
- Send the PBX's public source IPs to the carrier's manager. The carrier must allowlist them before the line can register. Until then, expect an unknown-state status and failed outgoing calls.
- Never type the SIP password yourself. Name the field and hand it to the user.
- Verify with a read of the line status after the carrier confirms. Do not report the line as working from the form alone.
