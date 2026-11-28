<div align="center">

# Claude Skills for Creators

**18 practical skills for Claude: voice, video, e-commerce and workflow.**
Built from real daily use by a one-person studio making promos, stores and bots.

**English** · [Русский](README.ru.md) · [Oʻzbekcha](README.uz.md)

[![validate](https://github.com/ayyub7/claude-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/ayyub7/claude-skills/actions/workflows/validate.yml)
![skills](https://img.shields.io/badge/skills-18-ff5a1f)
![license](https://img.shields.io/badge/license-MIT-blue)

<img src="docs/prompt-motion-demo.gif" width="220" alt="Demo: a 9:16 promo rendered from code by the prompt-motion skill">

<sub>A 9:16 promo made from code with <code>prompt-motion</code> — one HTML file, rendered frame-exact to MP4.</sub>

</div>

---

## Why these skills

- **Cost-aware.** Free or local options are listed next to paid ones, generated files are reused, and the cost is stated before any batch. Nothing is bought without your yes.
- **Proof, not promises.** Skills end with a check: frames from the video, a transcript of the voice, a query on the store. No "done" without evidence.
- **No invented facts.** Prices, phone numbers, certificates and statistics are never made up.
- **Multilingual.** Tested with English, Russian and Uzbek (correct ʻ in oʻ/gʻ), useful for any language.
- **Lessons included.** Each skill carries the mistakes we already paid for (e.g. why cloud-fetching AliExpress product pages wastes hundreds of thousands of tokens).

## Catalog

### 🎙️ `voice-audio`
| Skill | What it does |
|---|---|
| [elevenlabs-audio](plugins/voice-audio/skills/elevenlabs-audio/SKILL.md) | Voiceover, sound effects, music, voice design and transcription with ElevenLabs; quality checks and credit-saving reuse |
| [voicelab-tts](plugins/voice-audio/skills/voicelab-tts/SKILL.md) | Natural **Uzbek** and Russian TTS via VoiceLab, with a stdlib CLI and tested voice IDs |
| [fish-audio-tts](plugins/voice-audio/skills/fish-audio-tts/SKILL.md) | Free/backup TTS with Fish Audio and its voice library |
| [pixabay-media](plugins/voice-audio/skills/pixabay-media/SKILL.md) | Free stock photos, b-roll, music and SFX: search, contact sheet, download, credits file |

### 🎬 `video-studio`
| Skill | What it does |
|---|---|
| [prompt-motion](plugins/video-studio/skills/prompt-motion/SKILL.md) | Motion graphics from code: one seek(t) HTML page → frame-exact MP4 with motion blur (Playwright + ffmpeg) |
| [heygen-avatar-video](plugins/video-studio/skills/heygen-avatar-video/SKILL.md) | AI presenter videos that speak *your* voiceover; guards free credits |
| [google-flow](plugins/video-studio/skills/google-flow/SKILL.md) | AI clips and images in Google Flow (no API) via your signed-in browser |
| [comfyui-local](plugins/video-studio/skills/comfyui-local/SKILL.md) | Free local image/video generation on your own GPU (12 GB tested) |
| [after-effects-scripting](plugins/video-studio/skills/after-effects-scripting/SKILL.md) | Drive After Effects with ExtendScript instead of clicking |

### 🛒 `ecommerce-scraping`
| Skill | What it does |
|---|---|
| [product-trend-research](plugins/ecommerce-scraping/skills/product-trend-research/SKILL.md) | Find winning dropshipping products, every pick verified on AliExpress |
| [aliexpress-shopify-import](plugins/ecommerce-scraping/skills/aliexpress-shopify-import/SKILL.md) | Bulk import to Shopify the way that works: scrape on your PC, create via API; fixes "Sold out" |
| [zenrows-scraper](plugins/ecommerce-scraping/skills/zenrows-scraper/SKILL.md) | Scrape sites that block you, escalating from the cheapest request type |
| [telegram-bot-builder](plugins/ecommerce-scraping/skills/telegram-bot-builder/SKILL.md) | Telegram bots and Mini Apps a non-developer can run (Windows-friendly) |

### 🧭 `creator-workflow`
| Skill | What it does |
|---|---|
| [promo-script-writer](plugins/creator-workflow/skills/promo-script-writer/SKILL.md) | Research trends and write 15–20 s promo scripts, captions and hashtags in several languages |
| [promo-video-maker](plugins/creator-workflow/skills/promo-video-maker/SKILL.md) | Script → voice → music → motion graphics → verified 9:16 video |
| [social-autoposter](plugins/creator-workflow/skills/social-autoposter/SKILL.md) | Schedule videos to Instagram, TikTok and YouTube through Buffer, after your OK |
| [creator-toolbox](plugins/creator-workflow/skills/creator-toolbox/SKILL.md) | A router: which tool for which job, cheapest first — edit it to your own stack |
| [go-continue](plugins/creator-workflow/skills/go-continue/SKILL.md) | Type just "go" and Claude continues your most recent project |

## Install

### Claude Code (recommended)
```text
/plugin marketplace add ayyub7/claude-skills
/plugin install voice-audio@ayyub-skills
/plugin install video-studio@ayyub-skills
/plugin install ecommerce-scraping@ayyub-skills
/plugin install creator-workflow@ayyub-skills
```
Install only the packs you need. Each idle skill adds roughly 50 tokens per session (estimate from `claude plugin details`).

### Claude app (claude.ai / desktop)
1. Download the skill's `.zip` from [Releases](https://github.com/ayyub7/claude-skills/releases) (or run `python3 scripts/package_skills.py` → `dist/`).
2. Make sure code execution / file creation is on in **Settings → Capabilities**.
3. Go to **Customize → Skills → + → Create skill → Upload a skill** and choose the zip.

### Manual (any agent that reads SKILL.md)
Copy a skill folder, e.g. `plugins/video-studio/skills/prompt-motion`, into `~/.claude/skills/` (or your agent's skills folder).

## API keys
Skills read keys **only from environment variables**. Nothing is stored in this repo.

| Variable | Used by | Where to get it |
|---|---|---|
| `ELEVENLABS_API_KEY` | elevenlabs-audio | elevenlabs.io → Developers |
| `VOICELAB_API_KEY` | voicelab-tts | voicelab.uz → Developer |
| `FISH_API_KEY` | fish-audio-tts | fish.audio → Developer |
| `PIXABAY_KEY` | pixabay-media | pixabay.com/api/docs (free) |
| `HEYGEN_API_KEY` | heygen-avatar-video | app.heygen.com → Developers |
| `ZENROWS_API_KEY` | zenrows-scraper | zenrows.com dashboard |

Free tiers exist for most of them. Skills check credits before batches and never buy anything without your explicit yes.

## Repository layout
```text
.claude-plugin/marketplace.json     # the marketplace (4 packs)
plugins/<pack>/.claude-plugin/plugin.json
plugins/<pack>/skills/<skill>/SKILL.md (+ scripts/, assets/)
scripts/validate_skills.py          # CI: frontmatter, names, 200-char descriptions, secret scan
scripts/package_skills.py           # builds dist/<skill>.zip for the Claude app
```

## Contributing
Issues and PRs are welcome — new skills, fixes, translations. See [CONTRIBUTING.md](CONTRIBUTING.md). Run `python3 scripts/validate_skills.py` before opening a PR.

## Credits
- `prompt-motion` was inspired by the public prompt library at [prompt-motion.com](https://prompt-motion.com); credit to the authors of any prompt you reuse.
- Third-party services (ElevenLabs, VoiceLab, Fish Audio, Pixabay, HeyGen, Google Flow, ZenRows, Buffer, Shopify) are the property of their owners; follow their terms.

## License
[MIT](LICENSE) © ayyub7
