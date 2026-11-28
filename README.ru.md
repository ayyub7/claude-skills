<div align="center">

# Claude Skills для креаторов

**18 практичных навыков (skills) для Claude: голос, видео, e-commerce и рабочие процессы.**
Собраны из реальной ежедневной работы студии одного человека: промо-ролики, магазины, боты.

[English](README.md) · **Русский** · [Oʻzbekcha](README.uz.md)

<img src="docs/prompt-motion-demo.gif" width="220" alt="Демо: промо 9:16, сделанное кодом навыком prompt-motion">

</div>

---

## Почему эти навыки

- **Экономно.** Рядом с платными вариантами всегда указаны бесплатные или локальные, готовые файлы используются повторно, а стоимость называется до пакетной генерации. Без вашего «да» ничего не покупается.
- **Доказательства, а не обещания.** В конце — проверка: кадры из видео, расшифровка озвучки, запрос к магазину. Никакого «готово» без доказательств.
- **Без выдуманных фактов.** Цены, телефоны, сертификаты и цифры никогда не придумываются.
- **Многоязычность.** Проверено на английском, русском и узбекском (правильный знак ʻ в oʻ/gʻ).
- **Уроки внутри.** В навыках записаны ошибки, за которые мы уже заплатили (например, почему загрузка страниц товаров AliExpress из облака сжигает сотни тысяч токенов).

## Каталог

**🎙️ `voice-audio`** — `elevenlabs-audio` (озвучка, звуки, музыка), `voicelab-tts` (естественный **узбекский** и русский голос), `fish-audio-tts` (бесплатный/резервный TTS), `pixabay-media` (бесплатные фото, видео, музыка и звуки).

**🎬 `video-studio`** — `prompt-motion` (моушн-графика кодом → MP4), `heygen-avatar-video` (AI-ведущий говорит вашей озвучкой), `google-flow` (AI-клипы и картинки через браузер), `comfyui-local` (бесплатная генерация на своей видеокарте), `after-effects-scripting` (After Effects через скрипты).

**🛒 `ecommerce-scraping`** — `product-trend-research` (поиск трендовых товаров с проверкой на AliExpress), `aliexpress-shopify-import` (массовый импорт в Shopify, который реально работает), `zenrows-scraper` (парсинг сайтов, которые блокируют запросы), `telegram-bot-builder` (Telegram-боты и Mini Apps для новичков, удобно на Windows).

**🧭 `creator-workflow`** — `promo-script-writer` (тренды + сценарии на 15–20 с на нескольких языках), `promo-video-maker` (сценарий → голос → музыка → видео 9:16), `social-autoposter` (публикация в Instagram, TikTok, YouTube через Buffer), `creator-toolbox` (какой инструмент для какой задачи, дешёвые — первыми), `go-continue` (пишете «давай» — Claude продолжает последний проект).

Полные таблицы — в [README на английском](README.md#catalog).

## Установка

### Claude Code (рекомендуется)
```text
/plugin marketplace add ayyub7/claude-skills
/plugin install voice-audio@ayyub-skills
/plugin install video-studio@ayyub-skills
/plugin install ecommerce-scraping@ayyub-skills
/plugin install creator-workflow@ayyub-skills
```
Ставьте только нужные пакеты. Неактивный навык стоит около 50 токенов за сессию.

### Приложение Claude (claude.ai / десктоп)
1. Скачайте `.zip` навыка из раздела [Releases](https://github.com/ayyub7/claude-skills/releases) (или `python3 scripts/package_skills.py` → `dist/`).
2. Включите выполнение кода / создание файлов в **Settings → Capabilities**.
3. **Customize → Skills → + → Create skill → Upload a skill** — выберите zip.

### Вручную
Скопируйте папку навыка (например `plugins/video-studio/skills/prompt-motion`) в `~/.claude/skills/`.

## API-ключи
Навыки берут ключи **только из переменных окружения**: `ELEVENLABS_API_KEY`, `VOICELAB_API_KEY`, `FISH_API_KEY`, `PIXABAY_KEY`, `HEYGEN_API_KEY`, `ZENROWS_API_KEY`. В репозитории ключей нет. Почти у всех сервисов есть бесплатный тариф; навыки проверяют кредиты и ничего не покупают без вашего явного «да».

## Участие
Issues и pull requests приветствуются: новые навыки, исправления, переводы. См. [CONTRIBUTING.md](CONTRIBUTING.md).

## Лицензия
[MIT](LICENSE) © ayyub7
