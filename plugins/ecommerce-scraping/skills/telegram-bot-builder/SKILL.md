---
name: telegram-bot-builder
description: "Use when building a Telegram bot or Mini App for a non-developer owner, especially on Windows: ready-to-run single file, owner-approved access, multilingual UI, safe secrets."
---

# Telegram bot + Mini App builder

Conventions for shipping Telegram bots that a non-programmer can run and keep running.

## Environment (Windows)
1. Use the `py` launcher, not `python` (`py -m pip install …`, `py bot.py`).
2. Assume the owner is a terminal beginner: numbered steps, full commands, no hand-editing of code.
3. If the agent can reach the owner's computer, write files there directly instead of asking them to paste.

## Delivery rules
1. Deliver complete, ready-to-run files — never snippets to merge by hand.
2. Prefer **one file** where possible: bot + backend + Mini App HTML served by the same Flask/FastAPI process.
3. Include a one-click launcher (`start_bot.bat`) and, when wanted, autostart (a shortcut in the Windows Startup folder).
4. Before replacing a working file, keep a backup (`bot_backup_YYYYMMDD.py`).
5. Test-run once before saying it works, and show the proof (a log line, a message id).

## Bot design defaults
1. **Access: owner first.** New users need admin approval; notify the admin on every join attempt. Approved users get the same alerts as the admin.
2. **Languages:** a language switch in the menu (for example Uzbek + Russian + English); keep the source data's original language where it matters (e.g. listings scraped from a foreign site).
3. **Mini App style:** dark, bold, big readable numbers, glass-style cards; responsive for phones; use Telegram's theme params.
4. Add useful extras proactively (stats, history, filters, on/off toggles) and list what was added.
5. **Public URL for the Mini App:** a Cloudflare Tunnel or a fixed ngrok domain; update the BotFather menu button URL automatically (`setChatMenuButton`).

## Reliability and safety
1. Wrap scraping and network calls in retries + timeouts; log to a rotating file.
2. **Never hardcode secrets.** Bot token and API keys live in `.env` or `config.json` next to the script, and those files go in `.gitignore`.
3. Validate Mini App `initData` (HMAC with the bot token) on the server before trusting the user id.
4. Respect Telegram rate limits (about 30 messages/second globally, 1/second per chat); queue bulk alerts.
