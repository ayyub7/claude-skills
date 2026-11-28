<div align="center">

# Kreatorlar uchun Claude Skills

**Claude uchun 18 ta amaliy koʻnikma (skill): ovoz, video, onlayn savdo va ish jarayoni.**
Bir kishilik studiyaning har kungi real ishidan yigʻilgan: promo videolar, doʻkonlar, botlar.

[English](README.md) · [Русский](README.ru.md) · **Oʻzbekcha**

<img src="docs/prompt-motion-demo.gif" width="220" alt="Demo: prompt-motion skill bilan koddan yasalgan 9:16 promo">

</div>

---

## Nega aynan shu skilllar

- **Tejamkor.** Pullik variantlar yonida doim bepul yoki lokal variant koʻrsatiladi, tayyor fayllar qayta ishlatiladi, katta ishdan oldin narxi aytiladi. Sizning «ha» javobingizsiz hech narsa sotib olinmaydi.
- **Vaʼda emas, isbot.** Oxirida tekshiruv bor: videodan kadrlar, ovozning matnga aylantirilgani, doʻkondagi soʻrov natijasi. Isbotsiz «tayyor» deyilmaydi.
- **Toʻqib chiqarilgan faktlar yoʻq.** Narx, telefon raqami, sertifikat va raqamlar hech qachon oʻylab topilmaydi.
- **Koʻp tilli.** Ingliz, rus va oʻzbek tillarida sinalgan (oʻ va gʻ dagi ʻ belgisi toʻgʻri).
- **Tajriba ichida.** Biz allaqachon pul toʻlab oʻrgangan xatolar skilllarga yozilgan.

## Katalog

**🎙️ `voice-audio`** — `elevenlabs-audio` (ovoz, effektlar, musiqa), `voicelab-tts` (tabiiy **oʻzbekcha** va ruscha ovoz), `fish-audio-tts` (bepul/zaxira ovoz), `pixabay-media` (bepul rasm, video, musiqa va tovush effektlari).

**🎬 `video-studio`** — `prompt-motion` (koddan motion grafika → MP4), `heygen-avatar-video` (AI boshlovchi sizning ovozingiz bilan gapiradi), `google-flow` (brauzer orqali AI kliplar va rasmlar), `comfyui-local` (oʻz videokartangizda bepul generatsiya), `after-effects-scripting` (After Effects skriptlar orqali).

**🛒 `ecommerce-scraping`** — `product-trend-research` (AliExpressda tekshirilgan trend mahsulotlar), `aliexpress-shopify-import` (Shopifyga ommaviy import — haqiqatan ishlaydigan usul), `zenrows-scraper` (bloklaydigan saytlardan maʼlumot olish), `telegram-bot-builder` (yangi boshlovchilar uchun Telegram botlar va Mini Applar, Windowsga qulay).

**🧭 `creator-workflow`** — `promo-script-writer` (trendlar + bir necha tilda 15–20 soniyalik ssenariylar), `promo-video-maker` (ssenariy → ovoz → musiqa → 9:16 video), `social-autoposter` (Buffer orqali Instagram, TikTok, YouTubega joylash), `creator-toolbox` (qaysi ishga qaysi vosita, arzoni birinchi), `go-continue` («davom et» deb yozasiz — Claude oxirgi loyihani davom ettiradi).

Toʻliq jadvallar — [inglizcha README](README.md#catalog)da.

## Oʻrnatish

### Claude Code (tavsiya etiladi)
```text
/plugin marketplace add ayyub7/claude-skills
/plugin install voice-audio@ayyub-skills
/plugin install video-studio@ayyub-skills
/plugin install ecommerce-scraping@ayyub-skills
/plugin install creator-workflow@ayyub-skills
```
Faqat kerakli paketlarni oʻrnating. Ishlatilmayotgan skill har sessiyada taxminan 50 token oladi.

### Claude ilovasi (claude.ai / desktop)
1. Kerakli skillning `.zip` faylini [Releases](https://github.com/ayyub7/claude-skills/releases) boʻlimidan yuklab oling (yoki `python3 scripts/package_skills.py` → `dist/`).
2. **Settings → Capabilities**da kod bajarish / fayl yaratishni yoqing.
3. **Customize → Skills → + → Create skill → Upload a skill** — zip faylni tanlang.

### Qoʻlda
Skill papkasini (masalan `plugins/video-studio/skills/prompt-motion`) `~/.claude/skills/` ichiga nusxalang.

## API kalitlar
Skilllar kalitlarni **faqat muhit oʻzgaruvchilaridan** oʻqiydi: `ELEVENLABS_API_KEY`, `VOICELAB_API_KEY`, `FISH_API_KEY`, `PIXABAY_KEY`, `HEYGEN_API_KEY`, `ZENROWS_API_KEY`. Repozitoriyda hech qanday kalit yoʻq. Deyarli barcha xizmatlarning bepul tarifi bor; skilllar kreditni tekshiradi va sizning aniq «ha» javobingizsiz hech narsa sotib olmaydi.

## Hissa qoʻshish
Issue va pull requestlar mamnuniyat bilan qabul qilinadi: yangi skilllar, tuzatishlar, tarjimalar. [CONTRIBUTING.md](CONTRIBUTING.md)ga qarang.

## Litsenziya
[MIT](LICENSE) © ayyub7
