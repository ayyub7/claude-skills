---
name: product-trend-research
description: "Use to find winning dropshipping products: trend research across TikTok, Amazon, Etsy and dropship tools, each pick verified on AliExpress. Runs as a subagent."
---

# Product trend research

This research is token-heavy, so **always run it as a subagent** and treat its final report as the deliverable. Never research inline in the main session.

## Brief the subagent with all of this

**Store context:** niche, brand voice, target country and currency, whether shipping is free, the working retail price band, the implied supplier-cost band, and the full list of products the store already sells (so it doesn't propose duplicates).

**Season:** name the month and the demand that is live right now (holiday gifting, New Year organizing, back to school, summer outdoor…).

**Disqualifiers (hard rules):** branded or character merchandise; wall-plug electronics without the target country's plug; loose batteries, liquids, aerosols, food, supplements, cosmetics, anything with a medical or health claim; fragile items; anything over ~2 kg; fitted clothing and shoes (sizing returns); near-duplicates of existing products.

**Sources to sweep:** TikTok Shop bestseller roundups, Amazon Movers & Shakers in the category, Etsy and Pinterest trend reports, public posts from dropship research tools. Prefer the last 3 months.

**Verification bar:** every candidate maps to a real AliExpress listing with the numeric product id from the URL, approximate cost, order volume and rating. Prefer 1,000+ orders and a 4.5+ rating.

## The accuracy rule that matters most
Tell the subagent explicitly: **never invent a product id, URL, order count or rating.** Unverified cells must say "unverified". 60 verified products plus a clearly separate list of unverified candidates beats 100 rows where some are made up. Require it to state the split in its summary.

Also require: prices labelled approximate with the date checked, and promo floor prices (a suspiciously low round minimum like $1.09) flagged as not the real landed cost.

## Required output
One ranked markdown table: #, product, category, AliExpress id, URL, cost, suggested retail, orders & rating, warehouse country, why it sells. Then three sections:
1. Top 15 to import first.
2. Rejected products with the disqualifying reason.
3. Sourcing notes: shipping times, warehouses, import duties.

Tell the subagent its final message **is** the deliverable, nothing else reaches the main session, and it must not write files.

## After the report comes back
Save the table to the project (a doc or `product-shortlist.md`) so later sessions and the `aliexpress-shopify-import` skill can use it. Treat the figures as a starting point to confirm at import time, not settled fact.

## Honest framing
A bigger catalog does not create sales by itself. If the store has no traffic yet, say so plainly.
