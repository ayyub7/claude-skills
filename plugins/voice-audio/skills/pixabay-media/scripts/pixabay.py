#!/usr/bin/env python3
"""Pixabay search + download helper. Key: env PIXABAY_KEY."""
import argparse, json, os, pathlib, sys, urllib.parse, urllib.request

def key():
    k = os.environ.get('PIXABAY_KEY', '').strip()
    if not k:
        sys.exit('Set PIXABAY_KEY (free key: https://pixabay.com/api/docs/)')
    return k

UA = {'User-Agent': 'Mozilla/5.0 (pixabay-media skill)'}
def fetch(url, dest=None):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    if dest: pathlib.Path(dest).write_bytes(data)
    return data

def api(path, **params):
    params = {k: v for k, v in params.items() if v not in (None, '', False)}
    params['key'] = key(); params.setdefault('safesearch', 'true')
    return json.loads(fetch(f'https://pixabay.com/api/{path}?' + urllib.parse.urlencode(params)))

def sheet(thumbs, out, cell=(360, 240)):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print('(pip install pillow for the contact sheet)'); return
    import io
    ims = []
    for u in thumbs:
        try: ims.append(Image.open(io.BytesIO(fetch(u))).convert('RGB'))
        except Exception: ims.append(Image.new('RGB', cell, (40, 40, 40)))
    if not ims: return
    cols = min(4, len(ims)); rows = -(-len(ims) // cols)
    S = Image.new('RGB', (cols * (cell[0] + 4), rows * (cell[1] + 4)), (0, 0, 0)); d = ImageDraw.Draw(S)
    for i, im in enumerate(ims):
        im.thumbnail(cell); x = (i % cols) * (cell[0] + 4); y = (i // cols) * (cell[1] + 4)
        S.paste(Image.new('RGB', cell, (17, 17, 17)), (x, y))
        S.paste(im, (x + (cell[0] - im.width) // 2, y + (cell[1] - im.height) // 2))
        d.rectangle([x, y, x + 34, y + 26], fill=(0, 0, 0)); d.text((x + 8, y + 6), str(i), fill=(255, 255, 255))
    S.save(out, quality=85); print('sheet ->', out)

ap = argparse.ArgumentParser()
ap.add_argument('cmd', choices=['img', 'vid', 'get'])
ap.add_argument('args', nargs='+')
ap.add_argument('--type'); ap.add_argument('--orient'); ap.add_argument('--n', type=int, default=12)
ap.add_argument('--color'); ap.add_argument('--ec', action='store_true')
ap.add_argument('--category'); ap.add_argument('--min-w', type=int); ap.add_argument('--order', default='popular')
ap.add_argument('--size', default='large'); ap.add_argument('--out', default='pixabay_out'); ap.add_argument('--lang', default='en')
a = ap.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

if a.cmd in ('img', 'vid'):
    q = ' '.join(a.args)
    if a.cmd == 'img':
        d = api('', q=q, image_type=a.type, orientation=a.orient, colors=a.color, editors_choice='true' if a.ec else None,
                category=a.category, min_width=a.min_w, order=a.order, per_page=max(3, a.n), lang=a.lang)
        hits = [dict(i=i, id=h['id'], tags=h['tags'], w=h['imageWidth'], h=h['imageHeight'], user=h['user'], page=h['pageURL'],
                     thumb=h['webformatURL'], large=h['largeImageURL']) for i, h in enumerate(d['hits'][:a.n])]
    else:
        d = api('videos/', q=q, video_type=a.type, category=a.category, min_width=a.min_w, editors_choice='true' if a.ec else None,
                order=a.order, per_page=60 if a.orient else max(3, a.n), lang=a.lang)
        hits = []
        for h in d['hits']:
            v = h['videos']; big = v['large'] if v['large']['url'] else v['medium']
            if a.orient == 'vertical' and big['height'] <= big['width']: continue
            if a.orient == 'horizontal' and big['height'] > big['width']: continue
            hits.append(dict(i=len(hits), id=h['id'], tags=h['tags'], dur=h['duration'], w=big['width'], h=big['height'], user=h['user'],
                             page=h['pageURL'], thumb=v['tiny']['thumbnail'], urls={k: v[k]['url'] for k in v if v[k]['url']}))
            if len(hits) >= a.n: break
    (out / 'results.json').write_text(json.dumps(hits, indent=1, ensure_ascii=False))
    print(f"{d['totalHits']} hits for '{q}'. Showing {len(hits)}:")
    for h in hits: print(f" [{h['i']}] id={h['id']} {h['w']}x{h['h']}{' '+str(h['dur'])+'s' if 'dur' in h else ''} by {h['user']} · {h['tags']}")
    sheet([h['thumb'] for h in hits], out / 'sheet.jpg')

elif a.cmd == 'get':
    kind, ids = a.args[0], a.args[1:]
    credits = []
    for i in ids:
        if kind == 'img':
            h = api('', id=i)['hits'][0]; url = h['largeImageURL']; ext = '.jpg'
        else:
            h = api('videos/', id=i)['hits'][0]; v = h['videos']
            url = (v.get(a.size) or {}).get('url') or v['medium']['url']; ext = '.mp4'
        f = out / f"pixabay_{kind}_{i}{ext}"; fetch(url, f)
        credits.append(dict(file=f.name, id=i, author=h['user'], page=h['pageURL'], licence='Pixabay Content License'))
        print('saved', f)
    cf = out / 'credits.json'; old = json.loads(cf.read_text()) if cf.exists() else []
    cf.write_text(json.dumps(old + credits, indent=1, ensure_ascii=False))

