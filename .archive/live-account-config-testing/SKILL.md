---
name: live-account-config-testing
description: Use when testing a rule on a live account or record.
category: safe-live-testing
---

# Live account config testing

Do not change a live account's settings to test a rule. Test with a dedicated test user, a test record, or a sandbox account. If none exists, ask the owner before any change.

If a change cannot be avoided:

1. Read and record the exact current value first.
2. Make the single change needed for the check.
3. Run the check and capture the result.
4. Restore the original value and re-read it to confirm the restore.
5. Report the change and the restore in the final reply.

Admin accounts can bypass deny rules. A rule test run as an admin can pass for the wrong reason, or show no restriction at all. Test as a non-admin user, or switch the admin exemption off for the test and restore it afterwards (read it, change it, test, restore, re-read). Do not disable or delete another widget or rule on a live account until its rules have been read and copied into your own module. If they cannot be read, leave it on and report that.

Server-side rules can act after a short delay. A test record moved against a rule may snap back about a minute later. Re-read the record before concluding that the rule is missing or that the move worked.
