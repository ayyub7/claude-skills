---
name: elevenlabs-audio
description: "Use for voiceover, TTS, sound effects, music, voice design or transcription with ElevenLabs. Current model lookup, credit-saving reuse, quality checks and fallbacks."
---

# ElevenLabs audio workflow

ElevenLabs is a strong first choice for voice, sound effects and music. This skill makes every generation checked, reusable and cheap.

## Setup
- Key: environment variable `ELEVENLABS_API_KEY` (elevenlabs.io → Developers → API keys).
- Send it as the header `xi-api-key`. Never print it, never put it in browser code, URLs, logs or committed files.
- Base URL: `https://api.elevenlabs.io`.
- Model names and limits change often. Before the first call in a session, read `https://elevenlabs.io/docs/llms.txt` and use the current model IDs and endpoints from there. Do not hardcode model IDs from memory.

## What to call
| Job | Endpoint |
|---|---|
| Text to speech | `POST /v1/text-to-speech/{voice_id}` |
| Sound effects | `POST /v1/sound-generation` (text prompt → effect) |
| Music | the music endpoint listed in the docs index |
| New original voice | Voice Design (describe the voice in text) |
| Speech to text | Scribe |
| Clean noisy audio | Voice isolator |
| Also | dubbing, voice changer |

Many languages are supported (English, Russian, Uzbek, Korean and more). Use the most expressive current model for hooks and character lines, a faster one for long narration.

```python
import os, requests
r = requests.post(
    f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
    headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"},
    json={"text": text, "model_id": MODEL_ID_FROM_DOCS},
    timeout=180)
r.raise_for_status()
open("voice.mp3", "wb").write(r.content)
```

## Fallback order
- Voice: ElevenLabs → `voicelab-tts` (best for Uzbek/Russian) → `fish-audio-tts`.
- Music and sound effects: `pixabay-media` (free stock) first when a stock track or effect fits → ElevenLabs for custom ones → synthesize with Web Audio `OfflineAudioContext` → WAV.
- Fall back only on errors (401, 402/quota, 429, 5xx) or when the user asks. Always say which engine was used and why.

## Rules
1. **Quality first.** After every generation check loudness (target about -14 LUFS for social video), clipping and pace, and transcribe it back to confirm the words. Regenerate if wrong. A model cannot hear tone: send the user each new voice sample and one finished test before a voice goes into a repeated pipeline.
2. **Never pay twice.** Save every generated file in the project's audio library with a clear name (`vo_<lang>_<scene>_<voice>.mp3`, `sfx_whoosh_01.mp3`) and reuse it. Generate again only when the text or sound is new.
3. **Check credits before a batch**: `GET /v1/user/subscription`. Never buy credits or upgrade a plan without the user's explicit yes.
4. **Sound effects make videos interesting.** Use them freely on cuts and reveals (whoosh, click, impact, riser, pop), but reuse a good library rather than regenerating the same sound.
5. **Consent.** Never clone a real person's voice without their permission, and never copy a library voice into another tool. Prefer original designed voices.
6. For less common languages, compare the first result with a regional engine (for Uzbek: VoiceLab) and let the user pick per project.
