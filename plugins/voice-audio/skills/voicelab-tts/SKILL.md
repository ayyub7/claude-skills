---
name: voicelab-tts
description: "Natural Uzbek and Russian (plus other Central Asian languages) text-to-speech with VoiceLab (voicelab.uz). Stdlib CLI and tested voice IDs; also a backup voice engine."
---

# VoiceLab text-to-speech (Uzbek, Russian and more)

VoiceLab (voicelab.uz) is one of the best engines for Uzbek voices, and it also covers Russian and other regional languages. Docs: https://docs.voicelab.uz (index: https://docs.voicelab.uz/llms.txt).

## Setup
1. Get a key at voicelab.uz → Developer. Keys start with `vlk_`.
2. `export VOICELAB_API_KEY=vlk_...` (or pass `--key-file` pointing to a file that contains the key). Never print it or commit it.
3. Use only `https://api.voicelab.uz`. The old Aisha API host does not accept `vlk_` keys.
4. ffmpeg is needed only for MP3 output.

## Cost
1 character = 1 credit, charged on success only. Say the character count before long batches (over ~3000 characters).
**Never re-submit a request to "retry"** — poll the job instead. Re-submitting charges again. The script below polls for you.

## Generate
```bash
python3 scripts/voicelab.py voices --lang uz          # list voices
python3 scripts/voicelab.py languages                 # language codes
python3 scripts/voicelab.py tts --lang uz --voice <voice_id> --text "Salom! Bugun..." -o voice_uz.mp3 --speed 1.05
python3 scripts/voicelab.py tts --lang ru --voice <voice_id> --text-file script_ru.txt -o voice_ru.mp3
```
- Max 5000 characters per call; split longer scripts by paragraph.
- Output is 24 kHz mono WAV (+ MP3 when asked). The script prints the file, characters used and duration.

## Voices that sound good (run `voices --lang <code>` for the full, current list)
Uzbek:
- Malika (clear female, good default): `voice_83a39d68-22bc-4062-b86e-0a9dd998ba7a`
- Javohir (bright presenter): `voice_fa56cecf-9b0b-45ba-9ec3-494efb5b301f`
- Amir (warm storyteller): `voice_8bae02c6-d078-4757-9d62-0fce6da23cf7`
- Madina (warm female): `voice_4ef06e6b-2229-4023-ad66-c2a7a2b736ff`

Russian:
- Vera (vivid storyteller): `voice_b4fe0bb7-78b9-4a85-8c13-f97c4c112ed9`
- Maksim (male narrator): `voice_e8c31d6c-06c9-40d5-9a9c-5ce6962b2be0`
- Alina (friendly female): `voice_78a0b8e8-e193-42b7-9cf8-c9b96e84501f`

## Other VoiceLab APIs (same Bearer key; read the doc page first)
- Speech to text: `POST /v1/stt`, poll `/v1/stt/transcriptions/{id}`
- Voice isolator (noise removal): `POST /v1/voice-isolations`
- Voice cloning: `POST /v1/voice-enrollments` (only with the speaker's consent)
- Async TTS: `POST /v1/tts/async`, poll `GET /v1/tts/generations/{id}`, download `audio_url` **without** the auth header.

There is also an official MCP server: `https://mcp.voicelab.uz/mcp` (Streamable HTTP, OAuth). If its tools are connected, prefer them.

## Writing for Uzbek voices
- Latin script, with ʻ (U+02BB) in oʻ and gʻ, not an apostrophe or backtick.
- Write numbers as words when the pronunciation matters.
- Short sentences; a 15–20 s promo is about 35–45 words.
