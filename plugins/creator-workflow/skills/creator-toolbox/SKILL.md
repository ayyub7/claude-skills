---
name: creator-toolbox
description: "Read first in creator tasks that need a tool or API: picks the cheapest tool that does the job well, with fallbacks, plus rules: ask up front, prove before done, no silent spending."
---

# Creator toolbox: the router

A template for a one-person content and e-commerce studio. Copy it, then edit the tool list to match what you actually have.

## Working rules for every task
1. **Ask once.** In the first message of a task, ask all questions and approvals together (folders, apps, deletions, sending). Then do the whole job without stopping.
2. **Do, don't instruct.** If the agent can run setup, install and run steps itself, it does. When it can't, end with one numbered list of only-the-user steps.
3. **Money, deletion, publishing = ask first.** Everything else: just do it and report.
4. **Proof before "done":** a log line, a file path, a post id, a screenshot. A scheduled run that finished in under 30 seconds probably did nothing — check its output. For important work, have a separate subagent verify.
5. **Never invent** prices, laws, numbers, contacts or certificates. Cite the pages actually opened.
6. **If something can't be done**, say why in one line and offer the closest working alternative.
7. **Honest about risk:** say unwelcome things plainly — above all about risk to the user's accounts, channels, money or legal status.

## Tools by job, cheapest good option first
| Job | Order |
|---|---|
| Voice / TTS | `elevenlabs-audio` → `voicelab-tts` (Uzbek/Russian) → `fish-audio-tts` → edge-tts |
| Music & sound effects | `pixabay-media` (free) → ElevenLabs → Web Audio synth |
| Stock photos & b-roll | `pixabay-media` |
| Motion graphics & promos | `prompt-motion` (code → MP4) → Remotion → `after-effects-scripting` |
| AI images / clips | `comfyui-local` (free, own GPU) → `google-flow` (plan credits) |
| Avatar / presenter video | `heygen-avatar-video` (free credits only unless the user approves spend) |
| Research & trends | web search → `promo-script-writer` research step; blocked sites → `zenrows-scraper` |
| Product research | `product-trend-research` (as a subagent) |
| Store import | `aliexpress-shopify-import` |
| Scheduling posts | `social-autoposter` |
| Bots & Mini Apps | `telegram-bot-builder` |
| "go" with no task | `go-continue` |

## Token and money discipline
- Prefer one script that runs locally and returns one file over many tool calls that each return a page.
- Prefer APIs over browser clicking; browser over computer use.
- Reuse generated audio and images; regenerate only what changed.
- Check remaining credits before any batch; estimate the cost in one line.
- Run one heavy GPU job at a time.

## Keep it true
When the user changes a rule, update every copy of it (memory, skills, scheduled-task prompts) in the same turn. Newest rule wins.
