---
name: meta-ads-publish-checklist
description: Use when publishing, pausing or editing Meta ads in Ads Manager: Instagram-only vs Advantage+ placements, AI creative enhancements, ad-account debt or card-payment blocks, ad set end dates, daily budget changes and lead forms.
category: meta-ads
---

# Meta Ads publish checklist

Do not treat "campaign published" as "ads running". Check each item before the owner's yes, then again after publish.

- Check Ads Manager billing before reporting anything as live. A failed payment ("Ads Manager payment failed: ads are not serving until the outstanding balance is paid") keeps every ad set from serving even when it shows published. Tell the owner the balance must be paid by them. If a card-payment window opens inside Ads Manager (card declined, a debt shown), do not pay or confirm it; close it, report the amount and the card, and leave the ad as a draft.
- Duplicating an ad set creates a Draft copy. Its end date and budget must be set again on the copy, and it stays unpublished until the owner's yes.

- Turn off Advantage+ creative enhancements (video and text improvements, generated variants) on every new ad. Meta leaves them on by default.
- Check status at the ad level, not only campaign or ad set. An ad can stay in Черновик (draft) while the groups show published.
- Before publishing, open the draft review ("Проверить черновые объекты") and read each unpublished draft. Meta can leave a draft with changes nobody asked for (an unrelated ad's draft got a random edit). Cancel any draft that is not in the approved plan; publish only the approved ones.
- Geo: add each named city (e.g. Tashkent, Samarkand, Bukhara) and remove any country-wide default before saving.
- One offer per ad set. Putting an unrelated audience (e.g. cafe owners) with another offer in one ad set lets Meta send most of the budget to one creative.
- Budget and end date must match the approved plan exactly. An end date already in the past keeps the ad set from running; set the approved future date before publish.
- Publishing, budget changes and toggles need the owner's explicit yes in this session. An earlier budget yes covers that budget only.
- Choosing a copy variant is not a publish yes. After the edit, stop and ask for the publish approval before clicking Publish. If the auto-mode classifier blocks a publish click, treat it as a missing yes: ask the owner with the ad name and the exact text, and click only after their reply.
- Leads from an in-ad form skip the chat bot. Judge them by the phone reply, not by chat activity.
- Lead forms must make the phone number a required field. Remove email and website fields. Leads with no phone number cannot be called back, and the owner reported unanswered leads.
- Each in-ad form's questions must fit that ad's audience. A sales-team form (e.g. "How many salespeople or operators do you have?") attached to a cafe ad does not fit cafe owners. Build or pick the form per offer.
- Ads Manager rejects video uploads over 10 MB. Export a smaller copy before upload; Meta re-compresses on its side anyway.
- After publishing, check every ad's status in the ad list. Campaign and ad set can show published while the ad is still Черновик, or Обработка while Meta reviews it.
- When Meta suggests a higher daily budget, decline it and keep the approved amount. Read the saved daily budget back after publish.
- Lead-form question order: qualifying question first (e.g. deliveries per day), the aggregator question second, name and phone last. Turn off "flexible display" (гибкий показ) so Meta does not reorder the questions.
- For a vertical (9:16) creative, also remove the Instagram feed placement: the feed takes 4:5 to 1.91:1, so a 9:16 video does not fit there. Keep Reels and Stories. Read the placement checkboxes back after each change (dump the checkbox states with JS); a click on a column header can miss the toggle when the layout shifts.
- For a vertical or 1:1 creative, uncheck In-Stream. The warning can stay after unchecking; report it to the owner rather than assume it cleared.
- If Ads Manager shows an advertiser verification notice ("Скоро может потребоваться подтверждение"), tell the owner it must be completed by them.
- Advantage+ placements are on by default, so ads also deliver on Facebook. Account-level exclusion (Настройки ограничений в аккаунте, Места размещения) can remove only Facebook Marketplace, the Facebook right column and two Audience Network placements. Facebook News Feed, Reels and Stories cannot be excluded at account level. Removing them per ad sends each ad back to review and restarts learning. Ask the owner which route to take before changing placements, and tell them account-level changes can take up to 48 hours to reach running campaigns.
- A published ad set keeps its platform list locked: Facebook cannot be unticked in place. To make an ad set Instagram-only, duplicate it, untick Facebook, Audience Network and WhatsApp plus "limited spend on excluded placements", publish after the owner's yes, then turn the old ad set off. The copy restarts learning; tell the owner.
- An ad with per-placement media customization locks the ad set's placements. To change placements, discard the unpublished ad draft, change placements, then re-attach each video to its placement.
- Lead forms are separate objects from the ad. A rebuilt form gets its own ID, and its leads reach amoCRM only if that new form is connected in the CRM's Facebook lead-form settings; the old form's connection does not carry over. The form picker lists old and new forms together, so confirm which one is selected on the ad before publishing. For cafe or restaurant offers, make the business-name question required, like the phone number.
