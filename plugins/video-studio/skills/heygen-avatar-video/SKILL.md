---
name: heygen-avatar-video
description: "Use for AI avatar or presenter videos, talking-head promos or video dubbing with HeyGen. Uses your own voiceover file and protects free credits."
---

# HeyGen avatar and presenter videos

## Setup
- `export HEYGEN_API_KEY=...` (app.heygen.com → Developers → API). Header: `X-Api-Key`. Base: `https://api.heygen.com`.
- Docs: https://docs.heygen.com — read the endpoint page before calling; API versions (v1/v2/v3) differ per endpoint.
- If HyperFrames by HeyGen connector tools are available, use them for HyperFrames compositions and renders.
- Never print the key or commit it.

## Credits: check first, never spend money
- Before every action that uses credits:
  ```bash
  curl -s https://api.heygen.com/v2/user/remaining_quota -H "X-Api-Key: $HEYGEN_API_KEY"
  ```
  Tell the user in one line what the action will use. If free credits don't cover it, stop and say so.
- Never top up a balance, enable auto-reload or buy a plan for the user.

## Flow: avatar promo
1. **Script** from the user or the `promo-script-writer` skill.
2. **Voice**: generate it with your best engine (`elevenlabs-audio`, `voicelab-tts` for Uzbek/Russian), then upload it as the avatar's audio source, so the avatar speaks that voice. Use HeyGen stock voices only if the user asks.
3. **Avatar**: `GET /v2/avatars` to list. Create: `POST /v2/video/generate` with the avatar + audio. For Reels/TikTok use 9:16 (e.g. 720×1280).
4. **Poll** `GET /v1/video_status.get?video_id=...` until completed (don't re-submit — that spends credits again). Download `video_url` (signed; no key needed).
5. **Verify**: pull 4–5 frames with ffmpeg and look at them (lip sync start/end, cropping, artefacts) before delivering.

## Rules
- Only the user's own likeness (with their photos) or HeyGen stock avatars. Never make an avatar of another real person.
- Never invent prices, phone numbers, certificates, warranties or delivery times in promo scripts; no official brand logos unless the user supplies them.
