---
name: amocrm-lead-ownership
description: Use when reassigning amoCRM operators or lead owners.
category: crm-operations
---

# amoCRM lead ownership: check the data, then ask how to split

Before changing who owns leads, measure the current split and ask the owner how new leads should be divided. Do not pick a rule yourself.

- Count leads per responsible user in each pipeline (GET /api/v4/leads with a pipeline filter, grouped by responsible_user_id). Report both numbers before proposing anything.
- A newly added user has no role or group set. Read the user list with role and group, confirm the new user's rights match the existing operator's, and say so.
- Ask how new leads are split: manual, a round-robin trigger, or by channel. Do not add an automatic distribution without that answer. On the Usmonov project the owner chose manual, and old leads stayed with the first operator.
- Contacts created by sync belong to the lead's responsible user, so a wrong owner also moves the tasks.
- After adding an operator, update the operator guide and name the three things the owner must still do: rename the account to a real name, agree the first-taker rule, and confirm the guide scope.
