#!/usr/bin/env python3
"""Fish Audio text-to-speech. Stdlib only.

  export FISH_API_KEY=...            # fish.audio -> Developer -> API Keys
  python3 fish_tts.py "Hello world" out.mp3
  python3 fish_tts.py --text-file script.txt out.mp3 --voice <model_id> --model <model>

FISH_VOICE / --voice : a voice model id from the Voice Library (page URL) or your own voices.
FISH_MODEL / --model : model header; check https://docs.fish.audio for current names (free tiers exist).
"""
import argparse, json, os, sys, urllib.error, urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("text", nargs="?")
ap.add_argument("out")
ap.add_argument("--text-file")
ap.add_argument("--voice", default=os.environ.get("FISH_VOICE"))
ap.add_argument("--model", default=os.environ.get("FISH_MODEL"))
ap.add_argument("--format", default="mp3", choices=["mp3", "wav", "opus"])
a = ap.parse_args()

key = os.environ.get("FISH_API_KEY") or sys.exit("Set FISH_API_KEY")
text = open(a.text_file, encoding="utf-8").read().strip() if a.text_file else (a.text or "")
if not text:
    sys.exit("No text given")
if not a.model:
    sys.exit("Pass --model or set FISH_MODEL (see https://docs.fish.audio for current model names)")

body = {"text": text, "format": a.format}
if a.voice:
    body["reference_id"] = a.voice
req = urllib.request.Request(
    "https://api.fish.audio/v1/tts",
    data=json.dumps(body).encode(),
    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "model": a.model},
)
try:
    with urllib.request.urlopen(req, timeout=180) as r:
        open(a.out, "wb").write(r.read())
except urllib.error.HTTPError as e:
    sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")
print(a.out)
