#!/usr/bin/env python3
"""Scrape AliExpress product pages on YOUR OWN computer (real browser, persistent profile).

  pip install playwright && python -m playwright install chromium
  python scrape.py            # reads ids.json, writes scraped.json, resumes where it stopped
  python scrape.py retry      # re-tries only the products that failed

ids.json: [{"n": 1, "id": "1005006...", "name": "...", "cost": 4.2, "retail": 19.99}, ...]

A starting point: AliExpress changes its pages often. If a field comes back empty,
open one product page, inspect it, and adjust extract() below.
The first run opens a visible browser: solve any slider/login yourself if asked.
"""
import json, pathlib, random, re, sys, time
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
IDS, OUT = HERE / "ids.json", HERE / "scraped.json"
PROFILE = HERE / ".browser-profile"

EXTRACT_JS = r"""
() => {
  const meta = n => (document.querySelector(`meta[property="${n}"]`) || {}).content || null;
  const imgs = new Set();
  document.querySelectorAll('img').forEach(i => {
    const s = (i.currentSrc || i.src || '').split('?')[0];
    if (/alicdn\.com\/kf\//.test(s)) imgs.add(s.replace(/_\d+x\d+[^.]*\.(jpg|png|webp)$/i, ''));
  });
  const priceEl = document.querySelector('[class*="price--current"], [class*="product-price-current"], [class*="Price_price"]');
  return {
    title: (document.querySelector('h1') || {}).innerText || meta('og:title'),
    price_text: priceEl ? priceEl.innerText : null,
    og_image: meta('og:image'),
    images: [...imgs].slice(0, 12),
  };
}
"""


def load(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def main():
    items = load(IDS, None) or sys.exit(f"Missing {IDS}")
    done = {r["id"]: r for r in load(OUT, [])}
    retry = len(sys.argv) > 1 and sys.argv[1] == "retry"
    todo = [i for i in items if (i["id"] not in done) or (retry and not done[i["id"]].get("ok"))]
    print(f"{len(todo)} to scrape, {len(done)} already in {OUT.name}")
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(str(PROFILE), headless=False, viewport={"width": 1366, "height": 900})
        page = ctx.new_page()
        for it in todo:
            url = f"https://www.aliexpress.com/item/{it['id']}.html"
            rec = dict(it, url=url, ok=False)
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(3500)
                page.mouse.wheel(0, 1500); page.wait_for_timeout(1200)
                data = page.evaluate(EXTRACT_JS)
                if data.get("og_image") and data["og_image"] not in data["images"]:
                    data["images"].insert(0, data["og_image"])
                m = re.search(r"[\d.,]+", data.get("price_text") or "")
                data["price"] = m.group(0) if m else None
                rec.update(data, ok=bool(data.get("title")) and len(data["images"]) >= 2)
            except Exception as e:
                rec["error"] = str(e)[:200]
            done[it["id"]] = rec
            OUT.write_text(json.dumps(list(done.values()), ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[{it.get('n', '?')}] {'OK ' if rec['ok'] else 'ERR'} {it['id']} {str(rec.get('title') or rec.get('error'))[:60]}")
            time.sleep(random.uniform(2, 5))  # be gentle
        ctx.close()
    bad = [r["id"] for r in done.values() if not r.get("ok")]
    print(f"done. {len(done) - len(bad)} ok, {len(bad)} failed" + (" -> run: python scrape.py retry" if bad else ""))


if __name__ == "__main__":
    main()
