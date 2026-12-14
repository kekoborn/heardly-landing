#!/usr/bin/env python3
"""Раздел «Сравнения»: vs/index.html + vs/macwhisper.html, superwhisper.html, wispr-flow.html.

Страницы двуязычные (`lang="ru"` / `lang="en"` рядом), как весь сайт; scripts/build_site.py делает из них RU и EN.
Факты о конкурентах взяты с их официальных страниц и сверены 11.12.2026 (список источников — в конце каждой страницы).
Чего нет на их сайтах, сюда не пишем. Факты о Heardly: PRODUCT.md и docs/*.html.

Пересборка из корня репозитория: python3 vs/_src/gen.py
"""
import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
import seo_ld  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://heardly.pro"
DL = "https://github.com/kekoborn/heardly-releases/releases/latest/download/Heardly.dmg"
CHECKED_RU, CHECKED_EN = "11 декабря 2026", "11 December 2026"


def bi(ru, en):
    return f'<span lang="ru">{ru}</span><span lang="en">{en}</span>'


def esc(s):
    return html.escape(s, quote=True)


# ── Heardly: одни и те же ячейки на всех страницах ──────────────────────────────
H = {
    "platforms": bi("Только Mac: macOS 14+, Apple Silicon (M1 и новее). Intel и Windows не поддерживаются.",
                    "Mac only: macOS 14+, Apple Silicon (M1 or later). Intel and Windows are not supported."),
    "processing": bi("Распознавание целиком на вашем Mac. Звук и текст на сервер не уходят; в сеть идут загрузка модели, проверка подписки, обновления и отчёты о сбоях (<a href=\"../docs/privacy.html\">подробно</a>).",
                     "Recognition runs entirely on your Mac. Audio and text are not sent to a server; only the model download, subscription check, updates and crash reports go online (<a href=\"../docs/privacy.html\">details</a>)."),
    "russian": bi("Русский и ещё 24 европейских языка, язык определяется сам.", "Russian plus 24 other European languages, detected automatically."),
    "dictation": bi("Да, в любое приложение по горячей клавише. В бесплатной версии без лимита.", "Yes, into any app with a hotkey. Unlimited in the free version."),
    "calls": bi("Да: микрофон и звук приложений, бот в звонок не заходит, текст идёт в окне по ходу разговора. Free: 40 мин в месяц, Pro: без лимита.",
                "Yes: microphone and app audio, no bot joins the call, text appears in a window as people talk. Free: 40 min a month, Pro: unlimited."),
    "files": bi("Да: MP3, M4A, WAV, AIFF, MP4, MOV, текст с таймкодами. Free: 40 мин в месяц, Pro: без лимита.",
                "Yes: MP3, M4A, WAV, AIFF, MP4, MOV, text with timestamps. Free: 40 min a month, Pro: unlimited."),
    "speakers": bi("Для файлов — в Pro, командой <code>heardly -s</code> в терминале. В окне приложения и в живом звонке реплики подписаны «Я» (микрофон) и «Компьютер» (звук приложения).", "For files: Pro, with the <code>heardly -s</code> terminal command. In the app window and in a live call lines are labelled “Me” (microphone) and “Computer” (app audio)."),
    "export": bi("TXT и SRT бесплатно; DOCX, PDF, CSV, VTT, Markdown, HTML — в Pro.", "TXT and SRT are free; DOCX, PDF, CSV, VTT, Markdown, HTML are Pro."),
    "cli": bi("Команда <code>heardly</code> для терминала (только платный Pro) и подключение живого звонка к ChatGPT и Claude по MCP (включается вручную).",
              "A <code>heardly</code> terminal command (paid Pro only) and a live-call connection to ChatGPT and Claude over MCP (opt-in)."),
    "price": bi("Бесплатная версия навсегда; 14 дней все функции Pro без карты. Pro: 499 ₽ в месяц или 3 990 ₽ в год в России, $9.99 или $79.99 в остальных странах. Оплата разовая, без автопродления.",
                "Free version forever; all Pro features for the first 14 days, no card. Pro: 499 ₽ a month or 3,990 ₽ a year in Russia, $9.99 or $79.99 elsewhere. A one-time payment, no auto-renewal."),
    "pay": bi("Оплата идёт в рублях: для карт вне СНГ сумма показывается в долларах, а списывается рублёвый эквивалент.",
              "Payment is taken in roubles: for cards outside the CIS the amount is shown in dollars and the rouble equivalent is charged."),
    "refund": bi("Да: напишите на support@kekoborn.ru, ответ в течение 10 дней, возврат всей суммы.", "Yes: write to support@kekoborn.ru, reply within 10 days, full refund."),
}
NOT_STATED = bi("На официальных страницах не указано.", "Not stated on the official pages.")

ROWS = [
    ("platforms", ("Платформы", "Platforms")),
    ("processing", ("Где обрабатывается звук", "Where audio is processed")),
    ("russian", ("Русский язык", "Russian")),
    ("dictation", ("Диктовка в любое приложение", "Dictation into any app")),
    ("calls", ("Звонки без бота (Mac)", "Calls without a bot (Mac)")),
    ("files", ("Расшифровка файлов", "File transcription")),
    ("speakers", ("Разделение по спикерам", "Speaker separation")),
    ("export", ("Экспорт", "Export")),
    ("cli", ("Терминал и MCP", "Terminal and MCP")),
    ("price", ("Цена и бесплатный тариф", "Price and free tier")),
    ("pay", ("Оплата из России", "Paying from Russia")),
    ("refund", ("Возврат", "Refunds")),
]

# ── Конкуренты ──────────────────────────────────────────────────────────────
COMP = {
    "macwhisper": dict(
        name="MacWhisper", slug="macwhisper", url="https://www.macwhisper.com/",
        title_ru="Heardly и MacWhisper: сравнение для Mac", title_en="Heardly vs MacWhisper: a comparison for Mac",
        desc_ru="Чем отличаются Heardly и MacWhisper: платформы, где обрабатывается звук, русский язык, диктовка, звонки без бота, файлы, цены. По официальным сайтам, сверено 11.12.2026.",
        desc_en="How Heardly and MacWhisper differ: platforms, where audio is processed, Russian, dictation, calls without a bot, files, prices. From the official sites, checked 11 December 2026.",
        lede_ru="MacWhisper — давно известное приложение для расшифровки на Mac, с выбором моделей и разовой оплатой. Heardly — приложение с диктовкой, живым звонком и файлами в одном окне, с русским языком и рублёвой оплатой. Ниже таблица, а после неё: кому что подходит.",
        lede_en="MacWhisper is a long-standing Mac transcription app with a choice of models and a one-time price. Heardly puts dictation, live calls and files in one app, with Russian and rouble billing. A table first, then who each one suits.",
        cells={
            "platforms": bi("Mac (macOS 14+). Apple Silicon рекомендован, Intel работает; часть моделей и локальное разделение по спикерам — только на Apple Silicon. Для iPhone и iPad есть отдельное приложение Whisper Transcription.",
                            "Mac (macOS 14+). Apple Silicon is recommended and Intel works; some models and local speaker separation need Apple Silicon. A separate app, Whisper Transcription, covers iPhone and iPad."),
            "processing": bi("По умолчанию локально. В сеть звук уходит, только если вы сами включили облачные сервисы (Groq, ElevenLabs, Deepgram); текст — при DeepL и ИИ-промптах. Локальные Ollama и LM Studio работают без сети.",
                             "Local by default. Audio goes online only if you turn on cloud services (Groq, ElevenLabs, Deepgram); text goes out with DeepL and AI prompts. Local Ollama and LM Studio work offline."),
            "russian": bi("Да: Whisper (около 100 языков), Parakeet v3 (25 языков), Qwen3-ASR (30 языков). Точность на русском они не публикуют.",
                          "Yes: Whisper (about 100 languages), Parakeet v3 (25), Qwen3-ASR (30). They do not publish accuracy for Russian."),
            "dictation": bi("Да, но только в версии с сайта, не из App Store. ИИ-обработка диктовки требует Pro и ваш API-ключ.",
                            "Yes, but only in the website version, not the App Store one. AI processing of dictation needs Pro and your own API key."),
            "calls": bi("Запись встреч без бота (Zoom, Teams, Webex, Discord и др.). Живая расшифровка встреч указана в Pro для моделей WhisperKit и Parakeet; в документации по встречам описана запись с расшифровкой после.",
                        "Meeting recording without a bot (Zoom, Teams, Webex, Discord and others). Live meeting transcription is listed for Pro with WhisperKit and Parakeet models; the meetings guide describes recording and transcribing afterwards."),
            "files": bi("Да: перетаскивание, пакетная расшифровка, YouTube и ссылки, отслеживаемые папки. В бесплатной версии — файлы (mp3, wav, m4a, mp4 и др.).",
                        "Yes: drag and drop, batch transcription, YouTube and links, watched folders. The free version handles files (mp3, wav, m4a, mp4 and more)."),
            "speakers": bi("Да, в Pro: локально на Apple Silicon (Nemotron 3 Diarization) или через облачные сервисы; имена спикеров запоминаются между файлами.",
                           "Yes, in Pro: locally on Apple Silicon (Nemotron 3 Diarization) or through cloud services; speaker names are remembered between files."),
            "export": bi("TXT, SRT, VTT, CSV, Markdown, PDF, HTML, DOCX; JSON и Avid через командную строку. Есть интеграции: Notion, Obsidian, Zapier, n8n, Make, вебхук.",
                         "TXT, SRT, VTT, CSV, Markdown, PDF, HTML, DOCX; JSON and Avid via the command line. Integrations: Notion, Obsidian, Zapier, n8n, Make, webhook."),
            "cli": bi("Есть командная строка <code>mw</code>. Официального MCP-сервера в их документации не нашли.",
                      "A <code>mw</code> command-line tool exists. We did not find an official MCP server in their documentation."),
            "price": bi("Pro — €64 один раз, без подписки (на Gumroad указано €69; цена могла меняться из-за акций). Бесплатная версия остаётся навсегда.",
                        "Pro is €64 once, no subscription (Gumroad shows €69; prices may move with promotions). A free version stays available."),
            "pay": NOT_STATED,
            "refund": bi("7 дней после покупки Pro.", "7 days after buying Pro."),
        },
        better_ru=["Вы чаще работаете с файлами: подкасты, интервью, субтитры, пакеты записей, YouTube.",
                   "Нужны разные форматы экспорта, интеграции (Notion, Obsidian, n8n) и выбор между моделями распознавания.",
                   "Хотите заплатить один раз, а не по подписке, и пользоваться версией для iPhone.",
                   "Работаете на Intel Mac."],
        better_en=["You mostly work with files: podcasts, interviews, subtitles, batches of recordings, YouTube.",
                   "You need many export formats, integrations (Notion, Obsidian, n8n) and a choice of recognition models.",
                   "You want to pay once rather than subscribe, and you use the iPhone version.",
                   "You are on an Intel Mac."],
        heardly_ru=["Вам нужны русский язык, рублёвая оплата и поддержка на русском.",
                    "Диктовка, живой звонок и файлы нужны в одном приложении, и всё должно работать в бесплатной версии без ключей и настроек моделей.",
                    "Хотите, чтобы звук не уходил в сеть без вашего участия и без настроек: у Heardly нет облачных режимов распознавания.",
                    "Нужна команда <code>heardly</code> и подключение живого звонка к ChatGPT или Claude по MCP."],
        heardly_en=["You need Russian, rouble billing and support in Russian.",
                    "You want dictation, live calls and files in one app, working in the free version with no keys or model setup.",
                    "You want audio to stay off the network without configuring anything: Heardly has no cloud recognition modes.",
                    "You want the <code>heardly</code> command and a live-call connection to ChatGPT or Claude over MCP."],
        sources=[("https://www.macwhisper.com/", "macwhisper.com"), ("https://goodsnooze.gumroad.com/l/macwhisper", "Gumroad"),
                 ("https://docs.macwhisper.com/article/52-keeping-transcriptions-private", "Keeping Transcriptions Private"),
                 ("https://docs.macwhisper.com/article/30-record-meetings", "Record meetings"),
                 ("https://docs.macwhisper.com/article/14-how-to-use-the-dictation-feature", "Dictation"),
                 ("https://docs.macwhisper.com/article/57-macwhisper-command-line-tool", "Command line tool"),
                 ("https://docs.macwhisper.com/article/33-macwhisper-for-ios", "iOS")],
    ),
    "superwhisper": dict(
        name="Superwhisper", slug="superwhisper", url="https://superwhisper.com/",
        title_ru="Heardly и Superwhisper: сравнение для Mac", title_en="Heardly vs Superwhisper: a comparison for Mac",
        desc_ru="Чем отличаются Heardly и Superwhisper: платформы, локальные и облачные модели, русский язык, диктовка, встречи без бота, файлы, цены. По официальным сайтам, сверено 11.12.2026.",
        desc_en="How Heardly and Superwhisper differ: platforms, local and cloud models, Russian, dictation, meetings without a bot, files, prices. From the official sites, checked 11 December 2026.",
        lede_ru="Superwhisper — диктовка для Mac, Windows и мобильных устройств с локальными и облачными моделями и режимами ИИ. Heardly работает только на Mac и только локально, зато с русским языком и рублёвой оплатой. Ниже таблица и честный разбор, кому что подходит.",
        lede_en="Superwhisper is dictation for Mac, Windows and mobile with local and cloud models and AI modes. Heardly is Mac only and local only, but with Russian and rouble billing. A table below and an honest take on who each one suits.",
        cells={
            "platforms": bi("macOS 14+ (Apple Silicon и Intel), Windows 10/11, iOS, Android, Linux. На Intel Mac они советуют облачные модели: Parakeet и Cohere Transcribe там недоступны.",
                            "macOS 14+ (Apple Silicon and Intel), Windows 10/11, iOS, Android, Linux. On an Intel Mac they recommend cloud models: Parakeet and Cohere Transcribe are unavailable there."),
            "processing": bi("Зависит от выбранной модели. Локальные модели держат звук на устройстве; облачные (S1-Voice, Deepgram, ElevenLabs и др.) отправляют звук на сервер. Заявляют, что данные не хранятся и не идут на обучение.",
                             "Depends on the model you pick. Local models keep audio on the device; cloud models (S1-Voice, Deepgram, ElevenLabs and others) send audio to a server. They state that data is not stored or used for training."),
            "russian": bi("Среди «100+ языков» у S1-Voice и многоязычного Whisper русский явно не назван; в списке Cohere Transcribe русского нет. Проверьте в приложении на пробных 3000 словах.",
                          "Russian is not named explicitly among the “100+ languages” of S1-Voice and multilingual Whisper, and it is not in Cohere Transcribe’s list. Check it in the app with the 3,000-word trial."),
            "dictation": bi("Да, на Mac и Windows. Бесплатно: безлимитная диктовка локальными моделями Whisper.", "Yes, on Mac and Windows. Free: unlimited dictation with local Whisper models."),
            "calls": bi("Только macOS, Pro: Zoom, Meet, Teams, FaceTime, Slack без бота, живая расшифровка с метками спикеров и саммари. Режим Offline оставляет всё на Mac.",
                        "macOS only, Pro: Zoom, Meet, Teams, FaceTime, Slack without a bot, live transcript with speaker labels and a summary. The Offline mode keeps everything on the Mac."),
            "files": bi("Да, аудио и видео, в Pro.", "Yes, audio and video, in Pro."),
            "speakers": bi("Да, в Pro: в встречах локально, в режимах — Identify Speakers.", "Yes, in Pro: locally in meetings, via Identify Speakers in modes."),
            "export": bi("Экспорт есть (через команду <code>superwhisper</code>); конкретный список форматов в документации не раскрыт.",
                         "Export exists (through the <code>superwhisper</code> command); the documentation does not list formats."),
            "cli": bi("Да, на macOS: команда <code>superwhisper</code> и MCP-сервер; интеграции с Claude Code, Codex, Cursor.",
                      "Yes, on macOS: a <code>superwhisper</code> command and an MCP server; integrations with Claude Code, Codex, Cursor."),
            "price": bi("Free — $0 (безлимитная локальная диктовка, до 2 режимов без ИИ; на старте 3000 слов с Pro-функциями). Pro — $8.49 в месяц, $84.99 в год или $249.99 один раз; одна лицензия на все устройства.",
                        "Free is $0 (unlimited local dictation, up to 2 modes without AI; 3,000 words of Pro features at the start). Pro is $8.49 a month, $84.99 a year or $249.99 once; one licence for all devices."),
            "pay": NOT_STATED,
            "refund": bi("14 дней с последней покупки.", "14 days from the latest purchase."),
        },
        better_ru=["Нужна диктовка на Windows, iPhone, Android или Linux, а не только на Mac.",
                   "Хотите режимы ИИ: свои инструкции, встроенные облачные модели (Claude, GPT, Gemini) и свои ключи.",
                   "Предпочитаете один платёж за вечную лицензию на все устройства.",
                   "Работаете на Intel Mac (с облачными моделями) или хотите выбирать между несколькими моделями распознавания."],
        better_en=["You need dictation on Windows, iPhone, Android or Linux, not only on Mac.",
                   "You want AI modes: your own instructions, built-in cloud models (Claude, GPT, Gemini) and your own keys.",
                   "You prefer a single payment for a lifetime licence across all devices.",
                   "You are on an Intel Mac (with cloud models) or want to choose between several recognition models."],
        heardly_ru=["Вам нужны русский язык, рублёвая оплата и поддержка на русском.",
                    "Хотите, чтобы звук гарантированно не покидал компьютер: у Heardly нет облачных режимов распознавания, их не нужно отключать.",
                    "Нужны живой звонок и расшифровка файлов в бесплатной версии в пределах 40 минут в месяц на каждое, а не только Pro.",
                    "Достаточно простого окна без настройки режимов и моделей."],
        heardly_en=["You need Russian, rouble billing and support in Russian.",
                    "You want audio guaranteed to stay on the computer: Heardly has no cloud recognition modes to switch off.",
                    "You want live calls and file transcription in the free version, up to 40 minutes a month each, not Pro only.",
                    "A simple window is enough, with no modes or models to configure."],
        sources=[("https://superwhisper.com/docs/get-started/introduction", "Introduction"), ("https://superwhisper.com/docs/billing/plans", "Plans"),
                 ("https://superwhisper.com/docs/models/voice", "Voice models"), ("https://superwhisper.com/docs/meetings/overview", "Meetings"),
                 ("https://superwhisper.com/docs/get-started/cli", "CLI and MCP"), ("https://superwhisper.com/privacy", "Privacy"),
                 ("https://superwhisper.com/refund", "Refund")],
    ),
    "wispr-flow": dict(
        name="Wispr Flow", slug="wispr-flow", url="https://wisprflow.ai/",
        title_ru="Heardly и Wispr Flow: сравнение", title_en="Heardly vs Wispr Flow: a comparison",
        desc_ru="Чем отличаются Heardly и Wispr Flow: платформы, облачное и локальное распознавание, русский язык, диктовка, записи встреч, файлы, цены. По официальным сайтам, сверено 11.12.2026.",
        desc_en="How Heardly and Wispr Flow differ: platforms, cloud vs local recognition, Russian, dictation, meeting notes, files, prices. From the official sites, checked 11 December 2026.",
        lede_ru="Wispr Flow — облачная диктовка с автоправкой текста для Mac, Windows и телефонов, плюс записи встреч. Heardly распознаёт речь на самом Mac и работает без интернета, но только на Mac. Таблица и разбор ниже.",
        lede_en="Wispr Flow is cloud dictation with automatic text clean-up for Mac, Windows and phones, plus meeting notes. Heardly recognises speech on the Mac itself and works offline, but only on Mac. A table and a take below.",
        cells={
            "platforms": bi("Диктовка: Mac (macOS 12+), Windows 10/11 x64, iPhone и iPad, Android. Записи встреч (Notetaker): Mac, Windows, iPhone.",
                            "Dictation: Mac (macOS 12+), Windows 10/11 x64, iPhone and iPad, Android. Meeting notes (Notetaker): Mac, Windows, iPhone."),
            "processing": bi("Распознавание всегда в облаке; аудио уходит на сервер и после расшифровки удаляется, если не включено облачное хранение. Диктовка без интернета не работает.",
                             "Recognition always runs in the cloud; audio is sent to a server and deleted after transcription unless cloud storage is on. Dictation does not work offline."),
            "russian": bi("Да, в списке языков, во втором уровне качества («accurate dictation»); у Notetaker — среди 21 языка.",
                          "Yes, listed in the second quality tier (“accurate dictation”); in Notetaker it is among 21 languages."),
            "dictation": bi("Да, в любое поле ввода, плюс автоправка: убирает слова-паразиты, расставляет пунктуацию, голосовое редактирование выделенного текста (Command Mode, платно).",
                            "Yes, into any text field, plus automatic clean-up: removes filler words, adds punctuation, voice editing of selected text (Command Mode, paid)."),
            "calls": bi("Notetaker пишет микрофон и системный звук без бота, с живой расшифровкой, саммари и следующими шагами; в бесплатной версии — с недельным лимитом встреч.",
                        "Notetaker records microphone and system audio without a bot, with a live transcript, summary and next steps; the free plan has a weekly meeting limit."),
            "files": bi("Нет: загрузить аудио- или видеофайл для расшифровки нельзя ни на одной платформе. Можно импортировать готовые текстовые транскрипты из Otter, Granola, Zoom.",
                        "No: audio or video files cannot be uploaded for transcription on any platform. You can import ready text transcripts from Otter, Granola, Zoom."),
            "speakers": bi("В Notetaker: транскрипт с разделением по спикерам.", "In Notetaker: a transcript with speaker separation."),
            "export": bi("Из Notetaker: копирование встречи в Markdown, копирование саммари или транскрипта, ссылка на заметку. Подключение к Claude и ChatGPT по MCP.",
                         "From Notetaker: copy the meeting as Markdown, copy the summary or transcript, share a link. Connects to Claude and ChatGPT over MCP."),
            "cli": bi("Командной строки в документации не нашли; MCP-коннекторы для Claude и ChatGPT есть.", "No command line tool found in the documentation; MCP connectors for Claude and ChatGPT exist."),
            "price": bi("Free — 2 000 слов в неделю на Mac и Windows (меньше на телефонах). Pro — $15 в месяц или $12 в месяц при оплате за год; на странице цен они показаны в валюте региона.",
                        "Free is 2,000 words a week on Mac and Windows (less on phones). Pro is $15 a month, or $12 a month billed yearly; the pricing page shows your regional currency."),
            "pay": NOT_STATED,
            "refund": NOT_STATED,
        },
        better_ru=["Вам нужна диктовка на Windows, iPhone и Android, а не только на Mac.",
                   "Важна автоправка текста: чистка слов-паразитов, пунктуация, голосовое редактирование.",
                   "Нужны записи встреч с саммари и синхронизацией между устройствами, а облачная обработка вас устраивает.",
                   "Нужны сертификаты безопасности для компании (у них заявлены SOC 2 Type II и ISO 27001)."],
        better_en=["You need dictation on Windows, iPhone and Android, not only Mac.",
                   "Automatic text clean-up matters: filler removal, punctuation, voice editing.",
                   "You want meeting notes with summaries and cross-device sync, and cloud processing is fine with you.",
                   "Your company needs security certifications (they list SOC 2 Type II and ISO 27001)."],
        heardly_ru=["Нужна расшифровка аудио- и видеофайлов: у Wispr Flow её нет.",
                    "Диктовка и расшифровка должны работать без интернета, а звук — оставаться на вашем Mac.",
                    "Нужны русский язык, рублёвая оплата и поддержка на русском.",
                    "Нужна разовая оплата без автопродления."],
        heardly_en=["You need transcription of audio and video files: Wispr Flow has none.",
                    "Dictation and transcription must work offline and audio must stay on your Mac.",
                    "You need Russian, rouble billing and support in Russian.",
                    "You want a one-time payment with no auto-renewal."],
        sources=[("https://wisprflow.ai/pricing", "Pricing"), ("https://wisprflow.ai/data-controls", "Data controls"),
                 ("https://wisprflow.ai/privacy", "Privacy"), ("https://docs.wisprflow.ai/articles/1036674442-supported-devices-and-system-requirements", "Supported devices"),
                 ("https://docs.wisprflow.ai/articles/7689167034-can-i-upload-audio-files-to-wispr-flow-for-transcription", "Audio file upload"),
                 ("https://wisprflow.ai/research/supporting-languages", "Supported languages"),
                 ("https://docs.wisprflow.ai/articles/9559327591-flow-plans-and-what-s-included", "Plans")],
    ),
}

COMP["otter"] = dict(
    name="Otter.ai", slug="otter", url="https://otter.ai/", checked=("12 декабря 2026", "12 December 2026"),
    title_ru="Heardly и Otter.ai: сравнение для Mac", title_en="Heardly vs Otter.ai: a comparison for Mac",
    desc_ru="Чем отличаются Heardly и Otter.ai: бот или запись без бота, где обрабатывается звук, русский язык, файлы, цены. По официальным сайтам, сверено 12.12.2026.",
    desc_en="How Heardly and Otter.ai differ: bot or no bot, where audio is processed, Russian, files, prices. From the official sites, checked 12 December 2026.",
    lede_ru="Otter.ai — облачный сервис для расшифровки встреч, рассчитанный на команды: бот заходит в звонок по календарю, есть приложения для Mac, Windows и телефонов. Heardly работает иначе: всё на вашем Mac, бота нет. Ниже таблица, а после неё: кому что подходит.",
    lede_en="Otter.ai is a cloud meeting-transcription service built for teams: a bot joins calls from your calendar, and there are apps for Mac, Windows and phones. Heardly works differently: everything stays on your Mac and there is no bot. A table first, then who each one suits.",
    cells={
        "platforms": bi("Mac (macOS 13+), Windows 10+, iOS, Android, веб и расширение для Chrome.",
                        "Mac (macOS 13+), Windows 10+, iOS, Android, web and a Chrome extension."),
        "processing": bi("В облаке: серверы AWS в США, шифрование AES-256. Заявления об обработке на устройстве на проверенных страницах нет. Политика конфиденциальности сообщает, что Otter обучает свой ИИ на деидентифицированных аудио и транскриптах; отдельного отказа для обычных пользователей на этих страницах не нашли.",
                         "In the cloud: AWS servers in the US, AES-256 encryption. The pages we checked make no statement about on-device processing. The privacy policy says Otter trains its AI on de-identified audio and transcripts; we found no separate opt-out for regular users on those pages."),
        "russian": bi("Да: русский входит в 17 языков расшифровки, часть языков может быть в бете.",
                      "Yes: Russian is one of 17 transcription languages, and some languages may be in beta."),
        "dictation": bi("Диктовки в любое приложение среди проверенных страниц не нашли.",
                        "We found no dictation into any app on the pages we checked."),
        "calls": bi("Два способа: бот Otter Notetaker заходит в Zoom, Meet и Teams по ссылке из календаря и виден участникам; либо запись без бота из приложения для Mac и Windows (Zoom, Teams, Meet, Slack huddles). Без бота приложение никого не уведомляет, ответственность на пользователе.",
                    "Two ways: the Otter Notetaker bot joins Zoom, Meet and Teams from your calendar link and is visible to participants; or recording without a bot from the Mac and Windows app (Zoom, Teams, Meet, Slack huddles). Without the bot the app notifies nobody, and that is the user’s responsibility."),
        "files": bi("Да, файл до 5 GB: аудио AAC, MP3, M4A, WAV, WMA, OGG, видео MP4, MOV, MKV и другие. Basic — 3 импорта за всё время, Pro — 10 в месяц, Business — без лимита по числу файлов.",
                    "Yes, a file up to 5 GB: audio AAC, MP3, M4A, WAV, WMA, OGG, video MP4, MOV, MKV and others. Basic allows 3 imports ever, Pro 10 a month, Business no limit on the number of files."),
        "speakers": bi("Да, автоматически; новые голоса получают метки «Speaker 1, 2…».", "Yes, automatic; new voices get labels like “Speaker 1, 2…”."),
        "export": bi("Basic: mp3 и txt. Платные тарифы: mp3, txt, pdf, docx, srt. Массовый экспорт — в Business и Enterprise.",
                     "Basic: mp3 and txt. Paid plans: mp3, txt, pdf, docx, srt. Bulk export is Business and Enterprise."),
        "cli": bi("MCP-сервер (<code>mcp.otter.ai/mcp</code>), Zapier с тарифа Pro. Публичный API — только Enterprise.",
                  "An MCP server (<code>mcp.otter.ai/mcp</code>), Zapier from Pro. The public API is Enterprise only."),
        "price": bi("Basic — бесплатно: 300 минут в месяц, до 30 минут на разговор. Pro — $16.99 в месяц или $8.33 в месяц при оплате за год (1 200 минут). Business — $30 в месяц или $19.99 при оплате за год. Цены за пользователя, в долларах.",
                    "Basic is free: 300 minutes a month, up to 30 minutes per conversation. Pro is $16.99 a month or $8.33 a month billed yearly (1,200 minutes). Business is $30 a month or $19.99 billed yearly. Prices are per user, in US dollars."),
        "pay": bi("Карты на сайте и покупки в App Store и Google Play, PayPal не принимается. Про карты банков России на официальных страницах не указано.",
                  "Cards on the site and purchases in the App Store and Google Play; PayPal is not accepted. Cards from Russian banks are not mentioned on the official pages."),
        "refund": bi("Для подписок, купленных на сайте, возвратов нет; отмена возможна в любой момент, подписка действует до конца оплаченного периода.",
                     "No refunds for subscriptions bought on the website; you can cancel any time and the plan runs to the end of the paid period."),
    },
    better_ru=["Вы работаете в команде: общие записи, Salesforce и HubSpot, Zapier, корпоративные тарифы.",
               "Нужны Windows, iPhone или Android, а не только Mac.",
               "Нужен бот, который заходит во встречу сам по календарю, даже если вы не за компьютером.",
               "Нужны сертификаты безопасности для компании: заявлен SOC 2 Type 2."],
    better_en=["You work in a team: shared recordings, Salesforce and HubSpot, Zapier, business plans.",
               "You need Windows, iPhone or Android, not only Mac.",
               "You want a bot that joins a meeting from your calendar even when you are away from the computer.",
               "Your company needs security certifications: SOC 2 Type 2 is listed."],
    heardly_ru=["Звук не должен уходить на чужие серверы: у Heardly распознавание целиком на вашем Mac, а у Otter — облако.",
                "Нужна диктовка в любое приложение, звонок без бота и файлы в одной программе.",
                "Нужны русский язык, оплата в рублях и поддержка на русском.",
                "Нужна бесплатная версия без потолка в 30 минут на разговор: в Heardly диктовка без лимита, а лимит 40 минут звонков и 40 минут файлов считается в месяц."],
    heardly_en=["Audio must not leave for someone else’s servers: Heardly recognises entirely on your Mac, while Otter is cloud-based.",
                "You want dictation into any app, calls without a bot and files in one program.",
                "You need Russian, rouble billing and support in Russian.",
                "You want a free version without a 30-minute cap per conversation: Heardly dictation is unlimited, and the 40 minutes of calls and 40 minutes of files are counted per month."],
    sources=[("https://otter.ai/pricing", "Pricing"), ("https://otter.ai/privacy-security", "Privacy &amp; security"),
             ("https://otter.ai/privacy-policy", "Privacy policy"),
             ("https://help.otter.ai/hc/en-us/articles/35973988280215-Otter-Desktop-App-Mac-Windows", "Desktop app"),
             ("https://help.otter.ai/hc/en-us/articles/4425393298327-Otter-Notetaker-Overview", "Notetaker"),
             ("https://help.otter.ai/hc/en-us/articles/360047733574-Import-an-audio-or-video-file", "Import files"),
             ("https://help.otter.ai/hc/en-us/articles/26660468516631-Transcribe-conversations-in-different-languages-with-Otter", "Languages"),
             ("https://help.otter.ai/hc/en-us/articles/23346776714903-Cancel-an-Otter-subscription", "Cancel"),
             ("https://help.otter.ai/hc/en-us/articles/35287607569687-Otter-MCP-Server", "MCP")],
)

COMP["fireflies"] = dict(
    name="Fireflies.ai", slug="fireflies", url="https://fireflies.ai/", checked=("12 декабря 2026", "12 December 2026"),
    title_ru="Heardly и Fireflies.ai: сравнение для Mac", title_en="Heardly vs Fireflies.ai: a comparison for Mac",
    desc_ru="Чем отличаются Heardly и Fireflies.ai: бот или запись без бота, где хранятся данные, русский язык, файлы, цены. По официальным сайтам, сверено 12.12.2026.",
    desc_en="How Heardly and Fireflies.ai differ: bot or no bot, where data is stored, Russian, files, prices. From the official sites, checked 12 December 2026.",
    lede_ru="Fireflies.ai — облачный сервис для записи и разбора встреч: бот Fireflies Notetaker заходит в звонок, а записи, сводки и интеграции лежат в аккаунте. Heardly держит всё на вашем Mac и в звонок не заходит. Ниже таблица, а после неё: кому что подходит.",
    lede_en="Fireflies.ai is a cloud service for recording and reviewing meetings: the Fireflies Notetaker bot joins the call, and recordings, summaries and integrations live in your account. Heardly keeps everything on your Mac and does not join the call. A table first, then who each one suits.",
    cells={
        "platforms": bi("Веб, расширение для Chrome, приложения для Android и iOS, десктоп-приложение для Mac и Windows.",
                        "Web, a Chrome extension, Android and iOS apps, a desktop app for Mac and Windows."),
        "processing": bi("Облако: по умолчанию данные хранятся и обрабатываются в США (AWS и GCP); приватное хранилище на своём S3 — в Enterprise. Заявляют, что на данных клиентов модели не обучаются, а ИИ-поставщикам это запрещено договором.",
                         "Cloud: by default data is stored and processed in the US (AWS and GCP); private storage on your own S3 is Enterprise. They state that models are not trained on customer data and AI vendors are barred from it by contract."),
        "russian": bi("Да: официальный список из 100+ языков включает русский; есть автоопределение языка.",
                      "Yes: the official list of 100+ languages includes Russian, and there is language auto-detection."),
        "dictation": bi("Диктовки в любое приложение среди проверенных страниц не нашли.",
                        "We found no dictation into any app on the pages we checked."),
        "calls": bi("Два способа: бот Fireflies Notetaker заходит в Zoom, Meet и Teams по приглашению или по календарю и виден в списке участников; либо десктоп-приложение для Mac и Windows записывает без бота (кнопка «Take Notes»). Расширение для Chrome без бота работает только в Google Meet и пишет только звук.",
                    "Two ways: the Fireflies Notetaker bot joins Zoom, Meet and Teams by invitation or from your calendar and shows in the participant list; or the Mac and Windows desktop app records without a bot (a “Take Notes” button). The Chrome extension without a bot works only in Google Meet and records audio only."),
        "files": bi("Да: аудио MP3, M4A, WAV, видео MP4, WEBM. По справке видео до 100 MB в Free и до 2 GB в платных, аудио до 500 MB, до 150 минут на файл.",
                    "Yes: audio MP3, M4A, WAV, video MP4, WEBM. Per the help center, video up to 100 MB on Free and 2 GB on paid plans, audio up to 500 MB, up to 150 minutes per file."),
        "speakers": bi("Для загруженных файлов — общие метки «Speaker 1, 2…» с ручным переименованием; имена определяются, когда в звонке бот или расширение.",
                       "For uploaded files, generic “Speaker 1, 2…” labels you can rename by hand; names are detected when a bot or the extension is in the call."),
        "export": bi("Транскрипт: PDF, DOCX, SRT, CSV, JSON, MD; сводки: DOCX, PDF, JSON, MD; аудио MP3, видео MP4. Скачивание — с тарифа Pro. Больше 240 интеграций.",
                     "Transcript: PDF, DOCX, SRT, CSV, JSON, MD; summaries: DOCX, PDF, JSON, MD; audio MP3, video MP4. Downloads start from Pro. More than 240 integrations."),
        "cli": bi("GraphQL API на всех тарифах и официальный MCP-сервер с коннекторами для ChatGPT и Claude.",
                  "A GraphQL API on every plan and an official MCP server with connectors for ChatGPT and Claude."),
        "price": bi("Free — бесплатно (хранилище 400 минут на команду). Pro — $10 за место в месяц при оплате за год, Business — $19, Enterprise — $39 (только годовая оплата). Цены в долларах.",
                    "Free costs nothing (400 minutes of storage per team). Pro is $10 per seat a month billed yearly, Business $19, Enterprise $39 (annual billing only). Prices are in US dollars."),
        "pay": bi("Оплата через Stripe, карты Visa, Mastercard, American Express, Discover. Про доступность и оплату из России на официальных страницах не указано.",
                  "Payment goes through Stripe with Visa, Mastercard, American Express and Discover. Availability and payment from Russia are not mentioned on the official pages."),
        "refund": bi("Месячная подписка: полный возврат в первые 7 дней при не более чем 3 встречах, дальше пропорциональный. Годовая: полный возврат в первые 7 дней при не более чем 20 встречах, пропорционального нет. ИИ-кредиты не возвращаются.",
                     "Monthly plan: a full refund within 7 days with at most 3 meetings, then pro-rated. Annual plan: a full refund within 7 days with at most 20 meetings, no pro-rating. AI credits are not refunded."),
    },
    better_ru=["Вы работаете в команде и хотите сводки, общий архив встреч и больше 240 интеграций.",
               "Нужны Windows, iPhone или Android, а не только Mac.",
               "Нужен бот, который сам заходит во встречу по календарю.",
               "Нужны сертификаты для компании: заявлены SOC 2 Type II и ISO 42001, в Enterprise — HIPAA с BAA."],
    better_en=["You work in a team and want summaries, a shared meeting archive and 240+ integrations.",
               "You need Windows, iPhone or Android, not only Mac.",
               "You want a bot that joins meetings from your calendar by itself.",
               "Your company needs certifications: SOC 2 Type II and ISO 42001 are listed, and Enterprise offers HIPAA with a BAA."],
    heardly_ru=["Звук и текст должны остаться на вашем Mac: у Heardly нет облака, а у Fireflies данные по умолчанию хранятся в США.",
                "Нужны диктовка в любое приложение, звонок без бота и файлы в одной программе.",
                "Хотите разовую оплату без автопродления и рублёвые платежи.",
                "Нужны русский язык и поддержка на русском."],
    heardly_en=["Audio and text must stay on your Mac: Heardly has no cloud, while Fireflies stores data in the US by default.",
                "You want dictation into any app, calls without a bot and files in one program.",
                "You want a one-time payment with no auto-renewal and rouble billing.",
                "You need Russian and support in Russian."],
    sources=[("https://fireflies.ai/pricing", "Pricing"), ("https://fireflies.ai/desktop", "Desktop app"), ("https://fireflies.ai/integrations", "Integrations"),
             ("https://guide.fireflies.ai/articles/9554534786-how-fireflies-joins-and-records-your-meetings-faqs", "How Fireflies joins meetings"),
             ("https://guide.fireflies.ai/articles/6666374717-how-to-record-meetings-without-a-bot-on-the-fireflies-desktop-app", "Recording without a bot"),
             ("https://guide.fireflies.ai/articles/9596505232-learn-about-data-storage-and-transfer", "Data storage"),
             ("https://guide.fireflies.ai/articles/2973706448-learn-about-fireflies-supported-languages", "Languages"),
             ("https://guide.fireflies.ai/articles/3893959957-how-to-upload-and-transcribe-audio-or-video-files-in-fireflies", "Upload files"),
             ("https://guide.fireflies.ai/articles/8731544498-fireflies-refund-policy", "Refund policy"),
             ("https://guide.fireflies.ai/articles/9554534786-how-fireflies-joins-and-records-your-meetings-faqs", "Notification"),
             ("https://trust.fireflies.ai/", "Trust center")],
)

HEAD = """<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<script src="../assets/lang.js"></script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title data-en="{title_en} — Heardly">{title_ru} — Heardly</title>
<meta name="description" content="{desc_ru}" data-en="{desc_en}">
<link rel="canonical" href="{base}/vs/{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Heardly">
<meta property="og:title" content="{title_ru} — Heardly" data-en="{title_en} — Heardly">
<meta property="og:description" content="{desc_ru}" data-en="{desc_en}">
<meta property="og:url" content="{base}/vs/{canon}">
<meta property="og:image" content="{base}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ru_RU">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F6F4EF">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="stylesheet" href="../assets/fonts/fonts.css">
<link rel="stylesheet" href="../docs/docs.css">
{ld}<style>
.vs-main {{ max-width: 980px; margin: 0 auto; }}
.vs-main .ref {{ max-width: 980px; }}
.vs-main .ref td:first-child {{ white-space: normal; width: 17%; }}
.vs-main .ref td:nth-child(2), .vs-main .ref td:nth-child(3) {{ width: 41.5%; }}
.vs-main .ref th:nth-child(2), .vs-main .ref td:nth-child(2) {{ background: rgba(94,106,210,.045); }}
.vs-main .ref td {{ font-size: 14.5px; }}
.vs-cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; margin-top: 28px; max-width: 980px; }}
.vs-card {{ display: block; padding: 22px; border-radius: 16px; background: var(--bg-2); box-shadow: 0 0 0 1px var(--line) inset; text-decoration: none; transition: box-shadow .25s, transform .25s; }}
.vs-card:hover {{ box-shadow: 0 0 0 1px var(--line-2) inset; transform: translateY(-2px); }}
.vs-card b {{ display: block; font-size: 19px; letter-spacing: -.02em; }} .vs-card p {{ margin-top: 8px; font-size: 14.5px; color: var(--t2); }}
.vs-src {{ font-size: 13.5px; color: var(--t3); }} .vs-src a {{ margin-right: 10px; white-space: nowrap; }}
</style>
</head>
<body>

<header class="d-header">
  <div class="d-nav">
    <a class="d-brand" href="../"><img src="../docs/img/logo.png" alt="" width="26" height="26">Heardly<span class="tag"><span lang="ru">Сравнения</span><span lang="en">Compare</span></span></a>
    <div class="d-nav-r">
      <a class="d-navlink" href="../use-cases/"><span lang="ru">Сценарии</span><span lang="en">Use cases</span></a>
      <a class="d-navlink" href="../docs/"><span lang="ru">Документация</span><span lang="en">Docs</span></a>
      <a class="btn btn-w" href="{dl}"><span lang="ru">Скачать</span><span lang="en">Download</span></a>
    </div>
  </div>
</header>
"""

FOOT = """
<footer class="d-foot">
  <div class="in">
    <span>© 2026 Heardly</span>
    <a href="../"><span lang="ru">Про Heardly</span><span lang="en">About Heardly</span></a>
    <a href="./"><span lang="ru">Сравнения</span><span lang="en">Compare</span></a>
    <a href="../guides/"><span lang="ru">Гайды</span><span lang="en">Guides</span></a>
    <a href="../about/"><span lang="ru">О Heardly</span><span lang="en">About</span></a>
    <a href="../docs/"><span lang="ru">Документация</span><span lang="en">Docs</span></a>
    <a href="../legal/"><span lang="ru">Оферта</span><span lang="en">Terms</span></a>
  </div>
</footer>
</body>
</html>
"""


def li(items_ru, items_en):
    return "<ul>" + "".join(f"<li>{bi(r, e)}</li>" for r, e in zip(items_ru, items_en)) + "</ul>"


def page(c):
    rows = "".join(
        f"<tr><td>{bi(*label)}</td><td>{H[k]}</td><td>{c['cells'][k]}</td></tr>" for k, label in ROWS)
    src = " ".join(f'<a href="{u}" rel="noopener" target="_blank">{html.escape(t)}</a>' for u, t in c["sources"])
    head = HEAD.format(title_ru=esc(c["title_ru"]), title_en=esc(c["title_en"]), desc_ru=esc(c["desc_ru"]), desc_en=esc(c["desc_en"]),
                       canon=c["slug"] + ".html", base=BASE, dl=DL,
                       ld=seo_ld.block(seo_ld.breadcrumbs([("Главная", "Home", "/"), ("Сравнения", "Compare", "/vs/"), (c["title_ru"], c["title_en"], "/vs/" + c["slug"] + ".html")]),
                                       seo_ld.article("/vs/" + c["slug"] + ".html", c["title_ru"], c["title_en"], c["desc_ru"], c["desc_en"], kind="Article")))
    n = c["name"]
    main = f"""
<div class="d-shell" style="display:block">
  <main class="d-main vs-main">
    <div class="d-eyebrow">{bi("Сравнения", "Compare")}</div>
    <h1>{bi(esc(c["title_ru"]), esc(c["title_en"]))}</h1>
    <p class="d-lede">{bi(esc(c["lede_ru"]), esc(c["lede_en"]))}</p>
    <p class="d-small">{bi(f"Данные о {n} взяты с его официальных страниц и сверены {c.get('checked', (CHECKED_RU, CHECKED_EN))[0]}. Цены и функции меняются: проверьте на сайте продукта перед покупкой.",
                           f"The facts about {n} come from its official pages and were checked on {c.get('checked', (CHECKED_RU, CHECKED_EN))[1]}. Prices and features change: confirm on the product’s site before buying.")}</p>

    <h2 id="table">{bi("Сравнение по пунктам", "Side by side")}</h2>
    <table class="ref">
      <thead><tr><th></th><th>Heardly</th><th>{n}</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>

    <h2 id="choose-{c['slug']}">{bi(f"Когда лучше {n}", f"When {n} is the better choice")}</h2>
    {li(c["better_ru"], c["better_en"])}

    <h2 id="choose-heardly">{bi("Когда лучше Heardly", "When Heardly is the better choice")}</h2>
    {li(c["heardly_ru"], c["heardly_en"])}

    <div class="note"><b>{bi("Что Heardly не умеет", "What Heardly does not do")}</b>
      <p>{bi("Heardly работает только на Mac с Apple Silicon: нет Windows, iPhone, Android и Mac на Intel. Нет облачных режимов распознавания, выбора среди нескольких моделей, прямых интеграций с Notion и Obsidian (только экспорт в Markdown) и командной работы. Если это нужно, лучше выбрать другой инструмент.",
              "Heardly runs only on Apple Silicon Macs: no Windows, iPhone, Android or Intel Mac. It has no cloud recognition modes, no choice among several models, no direct Notion or Obsidian integrations (Markdown export only) and no team features. If you need those, pick another tool.")}</p></div>

    <h2 id="try">{bi("Попробовать Heardly", "Try Heardly")}</h2>
    <p>{bi("Первые 14 дней открыты все функции Pro, карта не нужна. Дальше остаётся бесплатная версия: диктовка без лимита, 40 минут звонков и 40 минут файлов в месяц.",
           "All Pro features are open for the first 14 days, no card needed. After that the free version stays: unlimited dictation, 40 minutes of calls and 40 minutes of files a month.")}</p>
    <p><a class="btn btn-w" href="{DL}">{bi("Скачать для Mac", "Download for Mac")}</a></p>
    <p class="d-small">{bi('Подробнее: <a href="../docs/pricing.html">цены и тарифы</a>, <a href="../docs/live.html">звонок без бота</a>, <a href="../docs/privacy.html">что уходит в интернет</a>.',
                           'More: <a href="../docs/pricing.html">pricing</a>, <a href="../docs/live.html">calls without a bot</a>, <a href="../docs/privacy.html">what goes online</a>.')}</p>

    <h2 id="sources">{bi(f"Источники по {n}", f"Sources for {n}")}</h2>
    <p class="vs-src">{src}</p>
  </main>
</div>
"""
    (OUT / f"{c['slug']}.html").write_text(head + main + FOOT, encoding="utf-8")
    print("wrote vs/" + c["slug"] + ".html")


def hub():
    t_ru, t_en = "Сравнения Heardly с другими приложениями", "Heardly compared with other apps"
    d_ru = "Heardly в сравнении с MacWhisper, Superwhisper, Wispr Flow, Otter.ai и Fireflies.ai: платформы, где обрабатывается звук, русский язык, цены. Только данные с официальных сайтов."
    d_en = "Heardly compared with MacWhisper, Superwhisper, Wispr Flow, Otter.ai and Fireflies.ai: platforms, where audio is processed, Russian, prices. Official-site data only."
    head = HEAD.format(title_ru=t_ru, title_en=t_en, desc_ru=esc(d_ru), desc_en=esc(d_en), canon="", base=BASE, dl=DL,
                       ld=seo_ld.block(seo_ld.breadcrumbs([("Главная", "Home", "/"), ("Сравнения", "Compare", "/vs/")])))
    cards = ""
    blurbs = {
        "macwhisper": ("Файлы, модели на выбор, разовая оплата.", "Files, a choice of models, a one-time price."),
        "superwhisper": ("Диктовка на всех платформах, режимы ИИ, локально и в облаке.", "Dictation on every platform, AI modes, local and cloud."),
        "otter": ("Облачные встречи с ботом, команды, Windows и телефоны.", "Cloud meetings with a bot, teams, Windows and phones."),
        "fireflies": ("Облачные записи и сводки встреч, 240+ интеграций.", "Cloud meeting recordings and summaries, 240+ integrations."),
        "wispr-flow": ("Облачная диктовка с автоправкой и записи встреч.", "Cloud dictation with auto clean-up and meeting notes."),
    }
    for k, c in COMP.items():
        r, e = blurbs[k]
        cards += f'<a class="vs-card" href="{k}.html"><b>Heardly {bi("и", "vs")} {c["name"]}</b><p>{bi(r, e)}</p></a>'
    main = f"""
<div class="d-shell" style="display:block">
  <main class="d-main vs-main">
    <div class="d-eyebrow">{bi("Сравнения", "Compare")}</div>
    <h1>{bi(t_ru, t_en)}</h1>
    <p class="d-lede">{bi("Выбирать диктовку и расшифровку на Mac непросто: приложения похожи, а различаются местом обработки звука, языками, ценой и платформами. Здесь Heardly сравнивается с пятью известными приложениями, по пунктам и без «победителя».",
                           "Choosing dictation and transcription for Mac is hard: the apps look alike but differ in where audio is processed, languages, price and platforms. Here Heardly is compared with five well-known ones, point by point and without declaring a winner.")}</p>
    <div class="vs-cards">{cards}</div>
    <h2 id="method">{bi("Как мы сравниваем", "How we compare")}</h2>
    <ul>
      <li>{bi("Факты о других приложениях берём только с их официальных сайтов и документации; ссылки на источники лежат на каждой странице.", "Facts about other apps come only from their official sites and documentation; source links are on every page.")}</li>
      <li>{bi("Если что-то на их сайте не указано, так и пишем, и ничего не додумываем.", "If something is not stated on their site we say so and do not guess.")}</li>
      <li>{bi(f"Дата сверки — {CHECKED_RU} (Otter.ai и Fireflies.ai — 12 декабря 2026). Цены и функции меняются, поэтому перед покупкой проверьте их на сайте продукта.", f"Checked on {CHECKED_EN} (Otter.ai and Fireflies.ai — 12 December 2026). Prices and features change, so confirm them on the product’s site before buying.")}</li>
      <li>{bi("Скорость и точность распознавания не сравниваем: общих проверяемых измерений на русском для этих приложений нет.", "We do not compare recognition speed or accuracy: there are no shared, verifiable measurements for Russian across these apps.")}</li>
    </ul>
    <p class="d-small">{bi('Нашли неточность? Напишите на <a href="mailto:support@kekoborn.ru">support@kekoborn.ru</a>, исправим.', 'Found an inaccuracy? Write to <a href="mailto:support@kekoborn.ru">support@kekoborn.ru</a> and we will fix it.')}</p>
  </main>
</div>
"""
    (OUT / "index.html").write_text(head + main + FOOT, encoding="utf-8")
    print("wrote vs/index.html")


if __name__ == "__main__":
    hub()
    for c in COMP.values():
        page(c)
