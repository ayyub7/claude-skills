#!/usr/bin/env python3
"""VoiceLab (voicelab.uz) CLI. Stdlib only.
Key: env VOICELAB_API_KEY, or --key-file (a file containing vlk_...).
  voicelab.py voices --lang uz
  voicelab.py languages
  voicelab.py tts --lang uz --voice <id> --text "..." -o out.mp3 [--speed 1.0] [--model lison]
"""
import argparse, json, os, re, subprocess, sys, time, uuid, urllib.request, urllib.error

API = "https://api.voicelab.uz"


def get_key(path=None):
    k = os.environ.get("VOICELAB_API_KEY", "")
    if not k and path and os.path.exists(path):
        m = re.search(r"vlk_[A-Za-z0-9_\-]+", open(path, encoding="utf-8").read())
        k = m.group(0) if m else ""
    if not k:
        sys.exit("No VoiceLab key: set VOICELAB_API_KEY or pass --key-file")
    return k


def req(method, path, key, body=None, headers=None, raw=False, timeout=180):
    h = {"Authorization": f"Bearer {key}"}
    h.update(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    r = urllib.request.Request(API + path if path.startswith("/") else path, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            content = resp.read()
            return resp.status, {k.lower(): v for k, v in resp.headers.items()}, content if raw else json.loads(content or b"{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:800]}")


def download(url, out):
    with urllib.request.urlopen(url, timeout=180) as r, open(out, "wb") as f:
        f.write(r.read())


def tts(a, key):
    text = open(a.text_file, encoding="utf-8").read().strip() if a.text_file else a.text
    if not text:
        sys.exit("empty text")
    body = {"text": text, "language": a.lang, "voice_id": a.voice, "speed": a.speed}
    if a.model:
        body["model_id"] = a.model
    status, hdr, content = req("POST", "/v1/tts", key, body, {"Idempotency-Key": str(uuid.uuid4())}, raw=True)
    wav = a.out if a.out.endswith(".wav") else os.path.splitext(a.out)[0] + ".wav"
    if status == 200:
        open(wav, "wb").write(content)
    else:  # 202: poll; never re-submit (charges again)
        url = json.loads(content)["status_url"]
        for i in range(120):
            time.sleep(min(1 + i * 0.5, 5))
            _, _, j = req("GET", url, key)
            if j.get("status") == "completed":
                download(j["audio_url"], wav)
                break
            if j.get("status") == "failed":
                sys.exit(f"failed: {j.get('error')}")
        else:
            sys.exit(f"timeout; resume polling {url}")
    final = wav
    if a.mp3 or a.out.endswith(".mp3"):
        final = os.path.splitext(a.out)[0] + ".mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "192k", final], check=True)
    print(json.dumps({"file": final, "characters": hdr.get("x-voicelab-characters-used"),
                      "duration_ms": hdr.get("x-voicelab-audio-duration-ms")}))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--key-file")
    s = p.add_subparsers(dest="cmd", required=True)
    v = s.add_parser("voices"); v.add_argument("--lang", default="uz"); v.add_argument("--model")
    s.add_parser("languages")
    t = s.add_parser("tts")
    t.add_argument("--lang", required=True); t.add_argument("--voice", required=True)
    t.add_argument("--text"); t.add_argument("--text-file")
    t.add_argument("--speed", type=float, default=1.0); t.add_argument("--model")
    t.add_argument("-o", "--out", default="voice.wav"); t.add_argument("--mp3", action="store_true")
    a = p.parse_args()
    key = get_key(a.key_file)
    if a.cmd == "voices":
        q = f"/v1/voices?language={a.lang}" + (f"&model_id={a.model}" if a.model else "")
        for x in req("GET", q, key)[2].get("data", []):
            print(f"{x['id']} | {x.get('name')} | {(x.get('description') or '')[:70]}")
    elif a.cmd == "languages":
        print(json.dumps(req("GET", "/v1/tts/languages", key)[2], ensure_ascii=False, indent=1))
    else:
        tts(a, key)


if __name__ == "__main__":
    main()
