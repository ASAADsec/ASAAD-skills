---
name: iiko-order-widget-rules
description: Use when editing MS IIKO widget add-to-order or demo key.
category: amocrm-widget
---

# iiko order widget rules

Weight items (kg, litre) need decimal quantities. The cart must accept 0.5 or 1.5, round to three places, and keep integer steppers for piece items only.

iiko's add-items call only adds. The widget cannot lower an amount or remove a dish from an existing order, so it says so in the UI and points the user to the iiko cashier. Do not build a decrease button against that API.

Hide "add to order" for delivered, closed or cancelled orders. If iiko still refuses an add (for example a printed check), show its message in the widget and write it to the lead note.

Switching a client's API key must clear everything cached for that account: branches, menu and token. Otherwise the previous iiko's branches keep showing. Cover this with a unit test, not a visual check.

Demo: the key `DEMO` routes to the internal demo iiko. Use it for moderator checks and local runs, never against a real client account. Verify that an order keeps its number when a dish is added and the sum rises.
