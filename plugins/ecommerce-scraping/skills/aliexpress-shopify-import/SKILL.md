---
name: aliexpress-shopify-import
description: "Use when adding AliExpress products to Shopify in bulk or fixing bad imports (price, compare-at, Sold out, junk variants). Scrape on the PC, create via the Shopify API."
---

# AliExpress → Shopify import that actually works

## Read this before spending a single token on fetching
**AliExpress blocks cloud-side HTTP clients and web-fetch tools.** Search pages (`/w/wholesale-*.html`) are sometimes readable; **product pages (`/item/<id>.html`) generally are not** from a cloud sandbox. One real attempt burned hundreds of thousands of tokens across several subagents and returned almost no usable product data.

So: **never fan out subagents to fetch AliExpress product pages.** Probe one page yourself first; if it fails, change approach instead of scaling up. There is no public AliExpress or DSers API for this — don't promise one.

## The route that works: scrape on the PC, create through the API
1. **Build `ids.json`** from the researched shortlist (see `product-trend-research`): `[{"n":1,"id":"1005…","name":"…","cost":4.2,"retail":19.99}, …]`.
2. **Run `scripts/scrape.py` on the user's own computer.** It drives a real Chromium with a persistent profile, so AliExpress sees a normal browser. It writes `scraped.json` (title, price, image URLs), saves after every product, resumes after a stop, and `python scrape.py retry` re-runs only the failures. About 10 s per product. Ship a one-click launcher (`.bat` on Windows) if the user is not comfortable with a terminal.
3. **Read back one file** (`scraped.json`) — one compact file instead of 100+ page loads.
4. **Create with the Shopify Admin GraphQL API**: `productCreate` (or `productSet`) + `productCreateMedia`, passing the alicdn image URLs as `originalSource`. Shopify's servers fetch the images, so your sandbox network never has to.

Respect AliExpress's terms of use: scrape only the products you actually plan to sell, slowly (the script waits between pages), and never behind someone else's login.

Token discipline: one script on the user's PC that returns one file beats many tool calls that each return a page. Prefer the Shopify API over browser automation for anything the API can do.

## Per-product rules
1. **`inventoryItem: { tracked: false }` on every variant.** Tracking on causes "Sold out", because the stock lives at the supplier. Verify afterwards and page through all variants.
2. **Retail ≈ 2–2.5× cost**, and never a compare-at price equal to cost (some import apps do exactly that).
3. **Delete junk variants** — colours/sizes the supplier doesn't really stock, often listed at raw cost.
4. **Rewrite title and body.** Raw AliExpress titles are keyword spam. Short retail title, a one-line hook, 5 benefit bullets, a gift line, shipping and returns line.
5. **SEO title and description** with the store name and the real shipping/returns promise.
6. **Tags** for collections, then **publish to every sales channel** the store uses.
7. **Store the AliExpress id** (metafield or body) so the supplier is findable at order time.

## Rejection rules
Branded or character merchandise, wall-plug electronics without the target country's plug, loose batteries, liquids, food, supplements, cosmetics, items over ~2 kg, fragile goods, fitted clothing and shoes. Check the real price for the destination country: search-page figures like `$1.09` are promo floors, not landed cost.

## Order apps (DSers etc.)
Their value is one-click supplier ordering, which needs their own UI. Products go live fine without them; the owner can order on AliExpress by hand using the stored id and map products in the app later, starting with whatever actually sells. Never type the user's passwords.

## Verify before reporting done
```graphql
{ products(first: 50, query: "status:active") { nodes { title status tracksInventory } } }
```
Every row `ACTIVE` with `tracksInventory: false`. Then load a collection page and confirm no "Sold out" badge. Don't claim the import worked without both checks.

## Honest framing
A bigger catalog doesn't create sales. If the store has no traffic, say so while doing the import.
