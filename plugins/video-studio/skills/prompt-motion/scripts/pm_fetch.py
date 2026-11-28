#!/usr/bin/env python3
"""Look up real motion prompts from prompt-motion.com (public pages, low volume).
pm_fetch.py <slug>... | --tag charts [--structured] [--limit 5] | --grep "liquid glass" | --refresh"""
import argparse, json, pathlib, re, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT = ROOT / 'references' / 'catalog.json'
UA = {'User-Agent': 'Mozilla/5.0 (prompt-motion skill)'}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode('utf-8', 'replace')
def flight(html):
    t = ''
    for c in re.findall(r'<script>self\.__next_f\.push\((.*?)\)</script>', html, re.S):
        try:
            a = json.loads(c)
            if a[0] == 1: t += a[1]
        except Exception: pass
    return t
def prompt_of(slug):
    t = flight(get('https://prompt-motion.com/' + slug))
    m = re.search(r'"prompt":("(?:[^"\\]|\\.)*")', t)
    p = json.loads(m.group(1)) if m else None
    if p and re.fullmatch(r'\$[0-9a-f]+', p):   # long prompt stored as a text chunk
        mm = re.search(r'(?:^|\n)' + p[1:] + r':T([0-9a-f]+),', t)
        b = t.encode(); s = len(t[:mm.end()].encode()); p = b[s:s + int(mm.group(1), 16)].decode('utf-8', 'replace')
    if not p:
        m = re.search(r'"children":("npx skills add(?:[^"\\]|\\.)*")', t)
        r = re.search(r'href":"(https://github\.com/[^"]+)"', t)
        p = 'SKILL entry: ' + (json.loads(m.group(1)) if m else '') + ' ' + (r.group(1) if r else '')
    return p
def refresh():
    t = flight(get('https://prompt-motion.com/'))
    old = {c['slug']: c for c in json.load(open(CAT))} if CAT.exists() else {}
    new = 0
    for m in re.finditer(r'\{"slug":"[^"]+","title"', t):
        i = m.start(); dep = 0
        for j in range(i, len(t)):
            dep += {'{': 1, '}': -1}.get(t[j], 0)
            if dep == 0: break
        try: o = json.loads(t[i:j + 1])
        except Exception: continue
        if o['slug'] in old: continue
        new += 1
        old[o['slug']] = dict(slug=o['slug'], title=o['title'], handle=o['handle'], date=o['date'],
            type=(o.get('tags') or [''])[0], tags=o.get('contentTags', []), stack=None,
            size=f"{o.get('width')}x{o.get('height')}", words=None, structured=None,
            url='https://prompt-motion.com/' + o['slug'], poster=o.get('poster'), video=o.get('video'))
    CAT.parent.mkdir(parents=True, exist_ok=True)
    json.dump(list(old.values()), open(CAT, 'w'), indent=1, ensure_ascii=False)
    print(f'{new} new entries, {len(old)} total')
ap = argparse.ArgumentParser()
ap.add_argument('slugs', nargs='*'); ap.add_argument('--tag'); ap.add_argument('--grep')
ap.add_argument('--structured', action='store_true'); ap.add_argument('--limit', type=int, default=5)
ap.add_argument('--refresh', action='store_true')
a = ap.parse_args()
if a.refresh: refresh(); sys.exit()
cat = json.load(open(CAT)) if CAT.exists() else []
slugs = list(a.slugs)
if a.structured and not any(c.get('structured') for c in cat):
    print('(catalog has no structured flags; --structured ignored, longest prompts first)')
    a.structured = False
if a.tag or a.structured:
    rows = [c for c in cat if (not a.tag or a.tag in c['tags']) and (not a.structured or c.get('structured'))]
    rows.sort(key=lambda c: -(c.get('words') or 0)); slugs += [c['slug'] for c in rows[:a.limit]]
by = {c['slug']: c for c in cat}
if a.grep:
    g = a.grep.lower(); hits = [c['slug'] for c in cat if g in c['title'].lower()]
    for c in sorted(cat, key=lambda c: -(c.get('words') or 0)):
        if len(hits) >= a.limit: break
        if c['slug'] in hits or (c.get('words') is not None and c['words'] < 40): continue
        if g in prompt_of(c['slug']).lower(): hits.append(c['slug'])
    slugs += hits[:a.limit]
for s in slugs:
    c = by.get(s, {})
    print(f"\n===== {c.get('title', s)} - @{c.get('handle', '?')} - {', '.join(c.get('tags', []))} - {c.get('size', '')}")
    print('page', c.get('url', 'https://prompt-motion.com/' + s))
    print(prompt_of(s))
