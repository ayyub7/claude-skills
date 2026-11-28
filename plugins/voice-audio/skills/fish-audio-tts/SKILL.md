---
name: fish-audio-tts
description: "Use Fish Audio (fish.audio) for text-to-speech as a free or backup voice engine, or when the user wants a voice from the Fish Audio library. Includes a stdlib-only CLI."
---

# Fish Audio text-to-speech

A good backup engine when the main one (ElevenLabs, VoiceLab) errors or runs out of credits. It has a free tier and a large community voice library.

## Setup
- `export FISH_API_KEY=...` (fish.audio → Developer → API Keys). Never print the key or commit it.
- Docs: https://docs.fish.audio — read the TTS page before first use; model names and the free model change over time.
- Pick the model with `--model` or `FISH_MODEL`. Prefer the free model unless the user asks for a paid one. Check the docs for retirement dates and never use a retired model.

## Generate
```bash
python3 scripts/fish_tts.py "Your text here" out.mp3 --model <model>
python3 scripts/fish_tts.py --text-file script.txt out.mp3 --model <model> --voice <voice_model_id>
```
- Without `--voice` the default voice is used.
- A library voice id is in its Voice Library page URL. Your own voices: `GET https://api.fish.audio/model?self=true`.
- Works from any machine with Python 3; no extra packages.

## Language notes
- Uzbek: Latin script with the proper ʻ (U+02BB) in oʻ and gʻ.
- Russian: Cyrillic; check gender agreement in generated scripts.

## Rules
- When you switch engines, say so in one line: "used Fish Audio (main engine failed: <reason>)".
- Check every file: duration, clipping, and transcribe it back to confirm the words.
- Only use voices you have the right to use; never clone a real person without consent.
