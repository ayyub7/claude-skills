---
name: google-flow
description: "Use when a project needs AI video clips or images from Google Flow (flow.google.com). No API, so the agent drives the user's signed-in browser and watches credits."
---

# Google Flow: AI video clips and images

Flow has **no API and no connector**. Drive it through a browser extension in the user's real browser where they are already signed in to Google (for example Claude in Chrome). Never type the user's password; if a sign-in wall appears, ask the user to sign in.

## Credits (check before big batches)
- Paid Google plans include a monthly credit allowance; the reset date is in the account menu (avatar, top right).
- Video clips cost credits per output; image generation is often free or very cheap. The settings menu shows the cost of the current settings at the bottom — read it, never guess.
- Say the estimate in one line before a batch. Ask first for anything large (for example over ~300 credits).
- Use x1 output for tests, x2 only for finals.

## Steps
1. Load the browser tools you need in one go (tabs, navigate, screenshot/click, read page, find, file upload).
2. Open `https://flow.google.com/`. Decline optional cookies. Click **New project** (or open an existing project URL).
3. Open settings (the chip left of the send arrow, e.g. "Video · 720p · 8s · x2"):
   - **Image** tab: aspect ratio (16:9, 4:3, 1:1, 3:4, 9:16), model, number of outputs.
   - **Video** tab: mode (start/end **Frames**, or reference **Ingredients**), aspect 16:9 or 9:16, resolution, duration, outputs.
   - For Reels/TikTok/Shorts: 9:16.
   Close the menu with Escape. (The UI follows the account language; match buttons by position and icon if labels are not in English.)
4. Reference images (product photo, a character, a logo the user owns): the **+ / add ingredients** button → upload. Only use images the user provided or owns.
5. Prompt in English for best results: subject, action, camera move, light, style. **No on-screen text** — add text later in the editor. Start generation.
6. Wait (video: about 1–3 minutes). Check with a screenshot every ~20 s. **Do not re-submit** — it spends credits again.
7. Review the results, download the chosen one (hover → download). Files land in the user's Downloads folder.
8. Close the tabs you opened.

## Rules
- A visible watermark may be required in some regions and cannot be removed.
- Never click Upgrade, Manage subscription or anything that buys credits.
- No real people's likeness and no brand logos the user doesn't own. Don't invent product claims.
