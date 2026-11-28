---
name: promo-video-maker
description: "Turns a promo script into finished 9:16 videos per language: voiceover, music, sound effects, motion graphics and subtitles, with a frame check before delivery."
---

# Promo video maker

Input: voiceover text + scenes for each language (from `promo-script-writer`, or ask the user).
Output: one 1080×1920 MP4 per language, plus `.srt` subtitles.

## Step 1 — cost note
Say the voice cost in one line (most TTS engines charge per character; a 40-word promo is ~250–300 characters per language) and continue. Ask first only for big batches.

## Step 2 — voiceover
Pick the engine by language and budget:
- `elevenlabs-audio` — most expressive.
- `voicelab-tts` — best for Uzbek; good Russian.
- `fish-audio-tts` — free backup.
- Free last resort: `edge-tts` (`pip install edge-tts`).
Check each file: duration, clipping, and transcribe it back to confirm the words.

## Step 3 — music and sound effects
`pixabay-media` (free; for YouTube pick music without Content ID) → ElevenLabs music/SFX → Web Audio synth. Whoosh/click/impact on cuts. Music ducked under the voice; final loudness about -14 LUFS.

## Step 4 — render
Use `prompt-motion`: copy `assets/seek_template.html`, put each scene's texts in `CONFIG.texts`, set `duration` to the voice length + ~1 s, and render:
```bash
python3 scripts/render.py promo.html promo_uz.mp4 --lang uz --sub 2 --audio mix_uz.wav
```
Use only product photos the user supplied. Use the official logo only if the user uploaded it.

Subtitles: transcribe the voice (speech-to-text in ElevenLabs or VoiceLab, or Whisper) to `.srt`; burn them in or keep them separate for platforms that support captions.

## Step 5 — verify, then deliver
1. Extract 4–5 frames with ffmpeg into a contact sheet and look at it: text readable, nothing overflowing, safe zones respected (keep text out of the top ~250 px and bottom ~400 px on 9:16), correct special letters (Uzbek ʻ), no invented contacts.
2. Deliver the files with a one-line summary, and offer `social-autoposter`.
