---
name: pixabay-media
description: "Use when a project needs free stock photos, vectors, video b-roll, music or sound effects. Search, preview on a contact sheet, download, keep a credits file."
---

# Pixabay: free stock media for any project

Millions of free photos, illustrations, vectors, videos, music tracks and sound effects.

## Licence (Pixabay Content License — re-read it at pixabay.com/service/license-summary/ if in doubt)
- Free, commercial use allowed, no attribution required (keep `credits.json` anyway), may be modified.
- Not allowed: selling or redistributing a file unchanged; using content with visible brands or logos commercially; using it as or inside a logo or trademark; misleading use; showing recognisable people in a bad light.
- **YouTube:** music with `hasYoutubeContentId: true` can trigger a claim. For YouTube pick tracks with Content ID = false, or download the track's licence certificate from its page to clear a claim. Prefer `isAiGenerated: false` for quality.

## Which route
| Need | Route |
|---|---|
| Photos, illustrations, vectors | API: `scripts/pixabay.py img` |
| Video b-roll (4K / 1080p, vertical filter) | API: `scripts/pixabay.py vid` |
| Music, sound effects | Browser: search and listen on pixabay.com, then use the track's own **Download** button (no public API for audio) |
| GIFs, 3D models | Browser pages `/gifs/search/<q>/`, `/3d-models/search/<q>/` |

API rules: free key from https://pixabay.com/api/docs/ → `export PIXABAY_KEY=...`; about 100 requests/minute; cache results for 24 h; no mass downloads; never hotlink — download into the project.

## Steps
1. Search with a precise English query and the right filters: `--orient vertical` for 9:16, `--type vector|illustration|photo`, `--color`, `--ec` (Editor's Choice, best quality), `--min-w 1920`.
   ```bash
   python3 scripts/pixabay.py img "coffee beans close up" --orient vertical --n 12 --ec --out assets
   python3 scripts/pixabay.py vid "city night timelapse" --orient vertical --n 8 --out assets
   ```
2. Open `sheet.jpg` (numbered thumbnails) once and pick by number. Results are one line per hit; don't read `results.json` unless needed. (Pillow makes the sheet: `pip install pillow`.)
3. Download: `python3 scripts/pixabay.py get img|vid <id> [<id>...] --size large|medium|small --out assets`.
4. Music and sound effects (in a browser the agent or the user drives):
   - Open `https://pixabay.com/music/search/<query>/` (genres: `/music/search/genre/<genre>/`) or `https://pixabay.com/sound-effects/search/<query>/`.
   - Shortlist by title, duration, likes and whether the track has YouTube Content ID; the user can play tracks on the page to listen.
   - Download each chosen track with the page's own **Download** button (a free Pixabay account may be needed), save it to `assets/audio/`, and add its page URL and author to `credits.json`.
5. Mix: music under the voice, sound effects on cuts, final loudness around -14 LUFS.

Every API search writes `results.json` + `sheet.jpg`; every API download appends to `credits.json`.

## Good sound-effect searches
whoosh, swoosh, click, typing, impact, riser, pop, notification, cash register, electric spark.
