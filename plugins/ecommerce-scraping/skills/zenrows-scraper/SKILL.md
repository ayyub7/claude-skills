---
name: zenrows-scraper
description: "Use when a site blocks normal requests or web fetch (Amazon, marketplaces, JS-heavy shops): scrape it via the ZenRows API, escalating from the cheapest request type."
---

# ZenRows: scraping sites that block you

Try plain requests or a web-fetch tool first for easy sites. Use ZenRows when you get blocked (403, captcha, Cloudflare, an empty JavaScript page).

## Setup
- `export ZENROWS_API_KEY=...` (zenrows.com dashboard). Read it from the environment in code; never print it or commit it.
- Docs: https://docs.zenrows.com — check a parameter there before relying on it. A CLI and MCP server also exist if a project wants them.

## Credits (cheapest first)
Rough relative costs (check the current pricing page): basic request ≈ 1, `js_render` ≈ 5, `premium_proxy` ≈ 10, both ≈ 25.
- **Escalate only when blocked:** basic → `js_render` → `premium_proxy` → both.
- Before a batch, estimate pages × cost and say it in one line; ask first for big batches. Never upgrade the plan for the user.
- Each response carries an `X-Request-Cost` header — report credits used.

## Call
```bash
curl -sS -G 'https://api.zenrows.com/v1/' \
  --data-urlencode "apikey=$ZENROWS_API_KEY" \
  --data-urlencode 'url=https://example.com/page' \
  --data-urlencode 'js_render=true'
```
```python
import os, requests
r = requests.get("https://api.zenrows.com/v1/", params={
    "apikey": os.environ["ZENROWS_API_KEY"], "url": url, "js_render": "true"}, timeout=120)
r.raise_for_status()
html = r.text
print("cost:", r.headers.get("X-Request-Cost"))
```

Useful parameters:
- `premium_proxy=true` + `proxy_country=kr|us|…` — geo-specific pages (e.g. `us` for amazon.com, `de` for German shops).
- `wait_for=<css selector>` or `wait=3000` (with `js_render`).
- `css_extractor={"title":"h2","price":".a-price .a-offscreen"}` — returns JSON instead of HTML.
- `response_type=markdown` — cleaner text for an LLM.
- `autoparse=true` — structured output for supported sites.

## Rules
- Low concurrency (≤ 5 parallel), retries with backoff, timeouts.
- Respect the site: no scraping behind logins, no personal data, no posting or buying through scrapes. Check the site's terms.
