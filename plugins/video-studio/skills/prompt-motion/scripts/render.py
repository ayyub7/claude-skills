#!/usr/bin/env python3
"""Render a seek(t) HTML page to MP4, frame-exact (Playwright + ffmpeg).
usage: render.py page.html out.mp4 [--fps 30] [--duration S] [--sub 1] [--audio a.wav] [--scale 1] [--lang uz]
                 [--stills 0.5,2,4.2 --sheet sheet.jpg]   # contact sheet only, no video
--sub N renders N subframes per frame and blends them (motion blur, ffmpeg tmix).
"""
import argparse, pathlib, subprocess, sys, tempfile, shutil
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--fps', type=float); ap.add_argument('--duration', type=float)
ap.add_argument('--sub', type=int, default=1); ap.add_argument('--audio')
ap.add_argument('--scale', type=float, default=1.0, help='0.5 = quick half-size preview')
ap.add_argument('--stills'); ap.add_argument('--sheet')
ap.add_argument('--crf', default='18')
ap.add_argument('--lang', help='passed to the page as ?lang=')
a = ap.parse_args()

url = pathlib.Path(a.page).resolve().as_uri() + '?render=1' + (f'&lang={a.lang}' if a.lang else '')
ffmpeg = shutil.which('ffmpeg') or sys.exit('ffmpeg not found')

with sync_playwright() as p:
    b = p.chromium.launch(args=['--force-color-profile=srgb'])
    pg = b.new_page(viewport={'width': 4000, 'height': 4000}, device_scale_factor=a.scale)
    pg.goto(url); pg.wait_for_function('typeof window.seek === "function"')
    pg.evaluate('document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,200)))')
    info = pg.evaluate('({d:window.DURATION,f:window.FPS,w:window.WIDTH||document.getElementById("stage").offsetWidth,h:window.HEIGHT||document.getElementById("stage").offsetHeight})')
    fps = a.fps or info['f'] or 30; dur = a.duration or info['d'] or 10
    W, H = info['w'], info['h']
    pg.set_viewport_size({'width': int(W), 'height': int(H)})
    clip = {'x': 0, 'y': 0, 'width': W, 'height': H}

    def shot(t):
        pg.evaluate(f'window.seek({t})')
        return pg.screenshot(type='jpeg', quality=92, clip=clip)

    if a.stills:
        tmp = pathlib.Path(tempfile.mkdtemp())
        ts = [float(x) for x in a.stills.split(',')]
        for i, t in enumerate(ts):
            (tmp / f's{i:03d}.jpg').write_bytes(shot(t))
        cols = min(len(ts), 4); rows = -(-len(ts) // cols)
        w = 480 if W <= H else 640
        subprocess.run([ffmpeg, '-y', '-loglevel', 'error', '-framerate', '1', '-i', str(tmp / 's%03d.jpg'),
            '-vf', f"scale={w}:-2,drawtext=text='%{{n}}':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.5,tile={cols}x{rows}:padding=6:color=black",
            '-frames:v', '1', a.sheet or 'sheet.jpg'], check=True)
        print('sheet ->', a.sheet or 'sheet.jpg', 'times:', ts); b.close(); sys.exit()

    n = int(round(dur * fps)); sub = max(1, a.sub)
    tmp_out = str(pathlib.Path(a.out).with_suffix('.part.mp4'))
    vf = f'tmix=frames={sub}:weights=1,select=not(mod(n\\,{sub})),setpts=N/{fps}/TB' if sub > 1 else 'null'
    cmd = [ffmpeg, '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps * sub), '-i', '-']
    if a.audio: cmd += ['-i', a.audio]
    cmd += ['-vf', vf + f',scale={int(W*a.scale)//2*2}:-2,format=yuv420p', '-r', str(fps),
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', a.crf, '-movflags', '+faststart']
    if a.audio: cmd += ['-c:a', 'aac', '-b:a', '192k', '-shortest']
    cmd += [tmp_out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n * sub):
        ff.stdin.write(shot(i / (fps * sub)))
    ff.stdin.close(); rc = ff.wait(); b.close()
    if rc: sys.exit('ffmpeg failed')
    pathlib.Path(tmp_out).replace(a.out); print('->', a.out)
