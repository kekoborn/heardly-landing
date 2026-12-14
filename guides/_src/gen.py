#!/usr/bin/env python3
"""Раздел «Гайды»: guides/index.html + три гайда (RU+EN в одном файле, как весь сайт).

Факты: страницы Apple, Zoom/Google/Microsoft, нормативные акты (источники — в конце каждого гайда); сверка 12.12.2026.
Факты о Heardly: PRODUCT.md и docs/*.html. Юридический гайд — справочный, не консультация.

Пересборка из корня репозитория: python3 guides/_src/gen.py
"""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
_spec = importlib.util.spec_from_file_location("vsgen", ROOT / "vs/_src/gen.py")
vs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vs)
bi, esc, DL, BASE = vs.bi, vs.esc, vs.DL, vs.BASE
seo_ld = vs.seo_ld
OUT = ROOT / "guides"
CHECKED = ("12 декабря 2026", "12 December 2026")

HEAD = (vs.HEAD.replace("{base}/vs/{canon}", "{base}/guides/{canon}")
        .replace('<span lang="ru">Сравнения</span><span lang="en">Compare</span></span></a>', '<span lang="ru">Гайды</span><span lang="en">Guides</span></span></a>', 1))
FOOT = vs.FOOT.replace('<a href="./"><span lang="ru">Сравнения</span><span lang="en">Compare</span></a>',
                       '<a href="../vs/"><span lang="ru">Сравнения</span><span lang="en">Compare</span></a>')


def p(ru, en):
    return f"<p>{bi(ru, en)}</p>"


def h2(hid, ru, en):
    return f'<h2 id="{hid}">{bi(ru, en)}</h2>'


def ul(items):
    return "<ul>" + "".join(f"<li>{bi(r, e)}</li>" for r, e in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{bi(r, e)}</li>" for r, e in items) + "</ol>"


def table(head, rows):
    th = "".join(f"<th>{bi(*h)}</th>" if isinstance(h, tuple) else f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{bi(*c)}</td>" if isinstance(c, tuple) else f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="ref"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def src(links):
    return '<p class="vs-src">' + " ".join(f'<a href="{u}" rel="noopener" target="_blank">{t}</a>' for u, t in links) + "</p>"


TRY = (h2("try", "Попробовать Heardly", "Try Heardly")
       + p("Первые 14 дней открыты все функции Pro, карта не нужна. Дальше остаётся бесплатная версия: диктовка без лимита, 40 минут звонков и 40 минут файлов в месяц.",
           "All Pro features are open for the first 14 days, no card needed. After that the free version stays: unlimited dictation, 40 minutes of calls and 40 minutes of files a month.")
       + f'<p><a class="btn btn-w" href="{DL}">{bi("Скачать для Mac", "Download for Mac")}</a></p>')

# ───────────────────────── 1. Диктовка на Mac ─────────────────────────
G1 = dict(
    slug="dictation-on-mac",
    title_ru="Диктовка на Mac: встроенная и приложения", title_en="Dictation on Mac: built-in vs apps",
    desc_ru="Как включить диктовку на Mac, что умеет встроенная, где у неё пределы (русский, пунктуация, офлайн) и когда нужно отдельное приложение. По страницам Apple, сверено 12.12.2026.",
    desc_en="How to turn on dictation on a Mac, what the built-in one does, where it stops (Russian, punctuation, offline) and when a separate app is worth it. From Apple’s pages, checked 12 December 2026.",
    lede_ru="На Mac диктовка есть из коробки. Ниже: как её включить, что она умеет, чего не умеет и в каком случае стоит взять отдельное приложение. Данные о встроенной диктовке — со страниц Apple для macOS 27 и более ранних версий.",
    lede_en="A Mac has dictation out of the box. Below: how to turn it on, what it does, what it does not, and when a separate app is worth it. The facts about built-in dictation come from Apple’s pages for macOS 27 and earlier versions.",
    body=lambda: "".join([
        h2("enable", "Как включить встроенную диктовку", "How to turn on built-in dictation"),
        ol([("Откройте «Системные настройки» → «Клавиатура» → «Диктовка» и включите её (кнопка Enable).",
             "Open System Settings → Keyboard → Dictation and switch it on (the Enable button)."),
            ("Выберите способ запуска: клавиша с микрофоном (есть не на всех Mac), своё сочетание клавиш в меню Shortcut или пункт «Правка» → «Начать диктовку».",
             "Choose how to start it: the Microphone key (not every Mac has one), your own shortcut in the Shortcut menu, or Edit → Start Dictation."),
            ("Поставьте курсор в текстовое поле и говорите. Остановить можно той же клавишей. Если держать клавишу микрофона, вместо диктовки вызывается Siri.",
             "Put the cursor in a text field and speak. The same key stops it. Holding the Microphone key calls Siri instead of dictation.")]),
        p("Сочетание клавиш по умолчанию на проверенных страницах Apple не названо: там описан только выбор в меню Shortcut, в примерах — двойное нажатие Fn и Option-Z.",
          "Apple’s pages we checked do not name a default shortcut: they only describe choosing one in the Shortcut menu, with a double press of Fn and Option-Z as examples."),
        h2("what", "Что умеет встроенная диктовка", "What built-in dictation does"),
        ul([("Лимита по длине нет: Apple пишет, что диктовать можно любое время без тайм-аута. Остановка наступает после 30 секунд без речи.",
             "No length limit: Apple says you can dictate for any length without a timeout. It stops after 30 seconds without speech."),
            ("Знаки препинания и форматирование голосом: «comma», «period», «question mark», «new line», «new paragraph», «caps on», «all caps» и другие. Список команд на странице Apple английский, русских аналогов там нет.",
             "Punctuation and formatting by voice: “comma”, “period”, “question mark”, “new line”, “new paragraph”, “caps on”, “all caps” and more. Apple’s command list is in English, with no Russian equivalents on the page."),
            ("Русский язык есть в списке языков диктовки и в списке языков с обработкой на устройстве. Добавить язык можно в «Клавиатура» → «Диктовка».",
             "Russian is on the dictation language list and on the list of on-device languages. You add a language under Keyboard → Dictation."),
            ("Автоматической пунктуации для русского в списке Apple нет (есть для английского, немецкого, французского, испанского и ряда других).",
             "Automatic punctuation for Russian is not on Apple’s list (it is there for English, German, French, Spanish and several others).")]),
        h2("offline", "Работает ли без интернета и куда уходит звук", "Offline use and where the audio goes"),
        p("В macOS 14 Apple писала прямо: на Mac с чипом Apple запросы диктовки обрабатываются на устройстве для поддерживаемых языков, интернет не нужен; на Mac с Intel или для языка без обработки на устройстве звук отправляется в Apple. В macOS 27 это правило убрано: теперь сказано, что интернет может понадобиться, а способ обработки показан в настройках клавиатуры под пунктом «Диктовка». Для обработки на устройстве нужно скачать речевые модели.",
          "In macOS 14 Apple said it plainly: on a Mac with Apple silicon dictation requests are processed on the device for supported languages and no internet is needed; on an Intel Mac or for a language without on-device processing the audio goes to Apple. macOS 27 drops that rule: it now says you may need an internet connection, and the processing mode is shown in Keyboard settings under Dictation. On-device processing requires downloading speech models."),
        p("Если обработка идёт на серверах, звук, по словам Apple, не хранится, пока вы не включили «Улучшать Siri и диктовку». Если включили, Apple хранит аудио и транскрипты, а образцы просматривают её сотрудники. Отключить сбор можно в «Конфиденциальность и безопасность» → «Аналитика и улучшения».",
          "When processing happens on servers, Apple says the audio is not stored unless you turned on “Improve Siri &amp; Dictation”. If you did, Apple keeps audio and transcripts, and samples are reviewed by Apple employees. You can switch the collection off under Privacy &amp; Security → Analytics &amp; Improvements."),
        h2("ai", "Диктовка с Apple Intelligence", "Dictation with Apple Intelligence"),
        p("В macOS 27 есть улучшенная диктовка: модель на устройстве исправляет орфографию, пунктуацию и регистр. Пока только на английском и только на Mac с чипом M3 или новее и памятью не меньше 12 ГБ.",
          "macOS 27 has an enhanced dictation: an on-device model fixes spelling, punctuation and capitalisation. For now it is English only and only on a Mac with an M3 or later and at least 12 GB of memory."),
        h2("not", "Чего встроенная диктовка не делает", "What built-in dictation does not do"),
        ul([("Не расшифровывает готовые файлы и звонки. Для звука на Mac у Apple есть «Живые субтитры» (Live Captions): они работают на устройстве и могут расшифровывать звук Mac или микрофон, но русского в их списке нет, а о сохранении текста на странице Apple ничего не сказано.",
             "It does not transcribe finished files or calls. For Mac audio Apple has Live Captions: they run on the device and can caption Mac audio or the microphone, but Russian is not on their list and Apple’s page says nothing about saving the text."),
            ("Расшифровка записи в «Заметках» и «Диктофоне» есть, но в списке языков «Заметок» русского нет, а для «Диктофона» список языков на странице не указан.",
             "Notes and Voice Memos can transcribe a recording, but Russian is not on the Notes language list, and the Voice Memos page gives no language list."),
            ("Пока включено «Управление голосом» (Voice Control), обычная диктовка недоступна.",
             "While Voice Control is on, regular dictation is unavailable.")]),
        h2("compare", "Встроенная и Heardly", "Built-in vs Heardly"),
        table([("", ""), ("macOS (встроенная)", "macOS (built-in)"), "Heardly"], [
            [("Русский", "Russian"), ("Есть, без автопунктуации", "Yes, no auto-punctuation"), ("Русский и ещё 24 языка, знаки препинания модель ставит сама", "Russian plus 24 languages, the model adds punctuation itself")],
            [("Без интернета", "Offline"), ("Зависит от версии macOS и языка; в macOS 27 способ обработки смотрите в настройках", "Depends on the macOS version and language; in macOS 27 check the mode in settings"), ("После загрузки модели (~600 МБ) да, распознавание целиком на Mac", "Yes once the model (~600 MB) is downloaded; recognition is entirely on the Mac")],
            [("Лимит диктовки", "Dictation limit"), ("Нет", "None"), ("Нет, в том числе в бесплатной версии", "None, free version included")],
            [("Файлы", "Files"), ("Не подтверждено на страницах Apple", "Not confirmed on Apple’s pages"), ("Да: MP3, M4A, WAV, AIFF, MP4, MOV; 40 минут в месяц бесплатно", "Yes: MP3, M4A, WAV, AIFF, MP4, MOV; 40 minutes a month free")],
            [("Звонки", "Calls"), ("Нет сохранения текста (Live Captions)", "No text saving (Live Captions)"), ("Микрофон и звук приложений, без бота; 40 минут в месяц бесплатно", "Microphone and app audio, no bot; 40 minutes a month free")],
            [("Цена", "Price"), ("Входит в macOS", "Included with macOS"), ("Бесплатная версия; Pro 499 ₽ в месяц или 3 990 ₽ в год в России, $9.99 или $79.99 в других странах", "Free version; Pro 499 ₽ a month or 3,990 ₽ a year in Russia, $9.99 or $79.99 elsewhere")],
        ]),
        h2("choose", "Что выбрать", "Which to choose"),
        p("Встроенной диктовки хватает, если вы пишете понемногу, в основном по-английски, и вас не смущает ручная расстановка знаков препинания. Отдельное приложение нужно, если вы диктуете по-русски и хотите готовый текст с пунктуацией, если нужны файлы и звонки в той же программе или если важно, чтобы звук не уходил в сеть.",
          "Built-in dictation is enough if you write a little, mostly in English, and do not mind placing punctuation yourself. A separate app is worth it if you dictate in Russian and want finished text with punctuation, if you need files and calls in the same program, or if it matters that audio stays off the network."),
        p('Как это устроено в Heardly: <a href="../docs/dictation.html">Диктовка в любое приложение</a>, <a href="../docs/model.html">Модель и языки</a>, <a href="../docs/privacy.html">Что уходит в интернет</a>.',
          'How it works in Heardly: <a href="../docs/dictation.html">Dictation into any app</a>, <a href="../docs/model.html">Model and languages</a>, <a href="../docs/privacy.html">What leaves your Mac</a>.'),
        TRY,
        h2("sources", "Источники", "Sources"),
        src([("https://support.apple.com/en-gb/guide/mac-help/mh40584/27/mac/27", "Dictation (macOS 27)"),
             ("https://support.apple.com/en-bw/guide/mac-help/mchlc480652b/14.0/mac/14.0", "Dictation (macOS 14)"),
             ("https://support.apple.com/en-gb/guide/mac-help/mchlc480652b/27/mac/27", "Dictation commands"),
             ("https://www.apple.com/macos/feature-availability/", "Feature availability"),
             ("https://support.apple.com/en-gb/guide/mac-help/mchldd11f4fd/15.0/mac/15.0", "Live Captions"),
             ("https://support.apple.com/en-gb/guide/notes/apdb5106e334/mac", "Notes"),
             ("https://support.apple.com/en-gb/guide/voice-memos/vm4a03609f0d/mac", "Voice Memos"),
             ("https://apple.com/legal/privacy/data/en/ask-siri-dictation/", "Ask Siri &amp; Dictation privacy")]),
    ]),
)

# ───────────────────────── 2. Запись звонка со звуком собеседника ─────────────────────────
G2 = dict(
    slug="record-call-mac-system-audio",
    title_ru="Как записать звонок на Mac со звуком собеседника", title_en="How to record a call on Mac with the other person’s audio",
    desc_ru="Почему QuickTime пишет только микрофон, какие есть способы записать системный звук на Mac: встроенные средства, BlackHole и Loopback, запись из приложения. По официальным источникам, сверено 12.12.2026.",
    desc_en="Why QuickTime records only the microphone, and the ways to capture system audio on a Mac: built-in tools, BlackHole and Loopback, recording from an app. From official sources, checked 12 December 2026.",
    lede_ru="Вашу сторону разговора записать просто: это микрофон. Сложность в голосе собеседника: он играет из динамиков, и Mac по умолчанию его не отдаёт. Ниже способы, от встроенных до специальных приложений, с оговорками.",
    lede_en="Recording your side of a conversation is easy: it is the microphone. The hard part is the other person’s voice: it plays out of the speakers, and a Mac does not hand it over by default. Below are the options, from built-in to dedicated apps, with caveats.",
    body=lambda: "".join([
        h2("problem", "Почему обычная запись не берёт собеседника", "Why a plain recording misses the other person"),
        p("В QuickTime Player запись экрана пишет только микрофон: Apple предлагает выбрать микрофон «для голоса или другого звука», а опции системного звука там нет. Меню «Скриншот» (Cmd+Shift+5) получило пункт «Включить системный звук» только в macOS 27; в Tahoe 26 и старше остаётся один микрофон. Если вы запишете звонок с микрофона на колонках, собеседник попадёт в запись через воздух, с эхом и шумом.",
          "In QuickTime Player a screen recording captures only the microphone: Apple offers a microphone “to record your voice or other audio”, with no system audio option. The Screenshot menu (Cmd+Shift+5) got an “Include System Audio” item only in macOS 27; on Tahoe 26 and earlier you have the microphone alone. If you record a call from the microphone with speakers on, the other person reaches the recording through the air, with echo and noise."),
        h2("options", "Четыре способа", "Four ways"),
        h2("o1", "1. Встроенная запись в самом звонке", "1. The call’s built-in recording"),
        ul([("Zoom: локальная запись видео и аудио на компьютер, есть на бесплатном и платных тарифах.", "Zoom: local recording of video and audio to the computer, on free and paid plans."),
            ("Google Meet: писать можно с компьютера или Android, нужно разрешение организатора и подходящая редакция Workspace.", "Google Meet: you can record from a computer or Android, with the organiser’s permission and a suitable Workspace edition."),
            ("Teams: при старте записи все участники получают уведомление, в некоторых регионах нужно согласие.", "Teams: everyone gets a notification when recording starts, and in some regions consent is required.")]),
        p("Плюс — запись лежит в сервисе и ничего ставить не нужно. Минус — вы зависите от прав организатора, а участников предупреждают всегда.",
          "The upside is that the recording sits in the service and nothing needs installing. The downside is that you depend on the organiser’s rights, and participants are always told."),
        h2("o2", "2. Скриншот-панель в macOS 27", "2. The Screenshot toolbar in macOS 27"),
        p("Если у вас macOS 27, запись экрана через Cmd+Shift+5 может включать системный звук. Страницы Apple для этой версии на момент проверки так и описаны; на более старых версиях такого пункта нет, поэтому проверьте его у себя.",
          "On macOS 27 a screen recording through Cmd+Shift+5 can include system audio. Apple’s pages for that version describe it so at the time of checking; older versions have no such item, so check it on yours."),
        h2("o3", "3. Виртуальный аудиодрайвер: BlackHole или Loopback", "3. A virtual audio driver: BlackHole or Loopback"),
        p("Драйвер добавляет в систему виртуальное устройство, куда можно «слить» звук. С бесплатным BlackHole схема такая:",
          "A driver adds a virtual device to the system that you can route sound into. With the free BlackHole the scheme is:"),
        ol([("В «Настройке Audio MIDI» нажмите «+» и выберите «Создать устройство с несколькими выходами». Отметьте галочками колонки или наушники и BlackHole, основным устройством сделайте колонки.",
             "In Audio MIDI Setup press “+” and choose Create Multi-Output Device. Tick your speakers or headphones and BlackHole, and make the speakers the primary device."),
            ("Сделайте это устройство системным выводом звука.", "Make that device the system sound output."),
            ("В программе записи выберите BlackHole как источник звука.", "In the recording program choose BlackHole as the input.")]),
        p("BlackHole распространяется с открытым кодом (GPL-3.0), официальные сборки — с правами Existential Audio: сайт предлагает скачать за пожертвование $10, есть кнопка «Не могу пожертвовать», а бесплатно ставится через Homebrew (<code>brew install blackhole-2ch</code>). Платный аналог Rogue Amoeba Loopback стоит $99, есть пробный режим с ограничениями; версия 2.5.1 работает на macOS 14.5–27.",
          "BlackHole’s source is open (GPL-3.0) and the official builds are copyright Existential Audio: the site offers a $10 donation download, has an “I can’t afford to donate” button, and it installs free through Homebrew (<code>brew install blackhole-2ch</code>). The paid alternative, Rogue Amoeba Loopback, costs $99 and has a trial with limits; version 2.5.1 runs on macOS 14.5–27."),
        p("Минус этого способа в том, что вы переключаете вывод звука вручную и сами следите, чтобы он не сбился. Что будет с такой схемой при Bluetooth-наушниках и смене устройства вывода посреди звонка, на официальных страницах не сказано.",
          "The downside of this route is that you switch the output by hand and make sure it does not slip. What happens to such a setup with Bluetooth headphones or a change of output device mid-call is not stated on the official pages."),
        h2("o4", "4. Приложение, которое слушает звук системы", "4. An app that listens to system audio"),
        p("Начиная с macOS 14.2 Apple даёт разработчикам Core Audio taps: захват исходящего звука процесса или группы процессов. При первом запуске система спрашивает разрешение на запись системного звука, а в разделе «Конфиденциальность и безопасность» → «Запись экрана и системного звука» приложению можно разрешить и экран, и звук, или только звук. Так работает Heardly: он берёт микрофон и звук приложений, ничего не нужно переключать и устанавливать, а текст появляется в окне по ходу разговора.",
          "Since macOS 14.2 Apple gives developers Core Audio taps: capturing the outgoing audio of a process or a group of processes. On first launch the system asks for permission to record system audio, and under Privacy &amp; Security → Screen &amp; System Audio Recording you can let an app have the screen and the audio, or the audio only. That is how Heardly works: it takes the microphone and app audio, nothing needs switching or installing, and the text shows up in a window as the conversation goes."),
        p('Heardly не читает изображение экрана; название разрешения — формулировка macOS. Подробнее: <a href="../docs/live.html">Запись звонка без бота</a>, <a href="../docs/permissions.html">Разрешения macOS</a>, <a href="../docs/fix-audio.html">Нет звука приложений</a>.',
          'Heardly does not read the picture of the screen; the permission name is macOS’s own wording. More: <a href="../docs/live.html">Recording a call, no bot</a>, <a href="../docs/permissions.html">macOS permissions</a>, <a href="../docs/fix-audio.html">No app audio</a>.'),
        h2("compare", "Сравнение способов", "The ways compared"),
        table([("Способ", "Way"), ("Что нужно", "What you need"), ("Текст сразу", "Text right away"), ("Участников предупреждают", "Participants are notified")], [
            [("Запись в звонке", "In-call recording"), ("Права организатора", "Organiser’s rights"), ("Нет, запись", "No, a recording"), ("Да, всегда", "Yes, always")],
            [("Cmd+Shift+5, macOS 27", "Cmd+Shift+5, macOS 27"), ("macOS 27 или новее", "macOS 27 or later"), ("Нет, запись", "No, a recording"), ("Нет", "No")],
            [("BlackHole или Loopback", "BlackHole or Loopback"), ("Настройка, устройство вывода вручную", "Setup, output device by hand"), ("Нет, запись", "No, a recording"), ("Нет", "No")],
            [("Heardly", "Heardly"), ("macOS 14+, чип Apple Silicon, разрешение на звук", "macOS 14+, Apple Silicon, the audio permission"), ("Да, в окне по ходу разговора", "Yes, in a window during the call"), ("Нет, предупредите сами", "No, tell them yourself")],
        ]),
        p('Про то, нужно ли предупреждать собеседника, читайте в <a href="can-you-record-a-call.html">справке про запись звонков</a>.',
          'On whether you must tell the other person, see <a href="can-you-record-a-call.html">the call-recording legal overview</a>.'),
        TRY,
        h2("sources", "Источники", "Sources"),
        src([("https://support.apple.com/en-us/102618", "Record the screen (Apple)"),
             ("https://support.apple.com/guide/mac-help/mh26782/mac", "Screenshots and recordings"),
             ("https://developer.apple.com/documentation/CoreAudio/capturing-system-audio-with-core-audio-taps", "Core Audio taps"),
             ("https://developer.apple.com/documentation/bundleresources/information-property-list/nsaudiocaptureusagedescription", "System audio permission"),
             ("https://support.apple.com/guide/audio-midi-setup/play-audio-through-multiple-devices-ams7c093f372/mac", "Multi-Output Device"),
             ("https://existential.audio/blackhole/support/", "BlackHole"),
             ("https://github.com/ExistentialAudio/BlackHole/blob/master/LICENSE", "BlackHole license"),
             ("https://rogueamoeba.com/loopback/", "Loopback"),
             ("https://support.zoom.com/hc/en/article?id=zm_kb&amp;sysparm_article=KB0076922", "Zoom"),
             ("https://support.google.com/meet/answer/9308681?hl=en", "Google Meet"),
             ("https://support.microsoft.com/en-us/office/record-a-meeting-in-microsoft-teams-34dfbe7f-b07d-4a27-b4c6-de62f1348c24", "Teams")]),
    ]),
)

# ───────────────────────── 3. Можно ли записывать звонок ─────────────────────────
G3 = dict(
    slug="can-you-record-a-call",
    title_ru="Можно ли записывать и расшифровывать звонок: справка", title_en="Can you record and transcribe a call: an overview",
    desc_ru="Что говорят нормативные акты России, ЕС и США о записи разговоров и что остаётся неясным. Справочная статья по первоисточникам, не юридическая консультация. Сверено 12.12.2026.",
    desc_en="What the laws of Russia, the EU and the US say about recording conversations, and what stays unclear. A reference article from primary sources, not legal advice. Checked 12 December 2026.",
    lede_ru="Статья справочная: мы собрали, что сказано в текстах законов и судебных актов, и отдельно отметили, что в них прямо не сказано. Это не юридическая консультация. Если от записи зависят деньги, работа или суд, обратитесь к юристу в вашей стране.",
    lede_en="This is a reference article: we collected what the texts of laws and court rulings say, and marked separately what they do not state. It is not legal advice. If money, a job or a court case depends on a recording, ask a lawyer in your country.",
    body=lambda: "".join([
        '<div class="note warn"><b>' + bi("Не юридическая консультация", "Not legal advice") + "</b><p>" + bi(
            "Законы меняются, а их применение зависит от страны, штата и обстоятельств. Heardly не предупреждает участников звонка: он слышит звук так же, как ваши колонки. Ответственность за согласие собеседников лежит на вас.",
            "Laws change, and how they apply depends on the country, the state and the circumstances. Heardly does not notify call participants: it hears the sound the same way your speakers do. Responsibility for the other people’s consent is yours.") + "</p></div>",
        h2("short", "Коротко", "In short"),
        ul([("Единого мирового правила нет. В США на федеральном уровне достаточно согласия одного участника, но в ряде штатов нужно согласие всех. В ЕС вопрос частично решают национальные законы, а персональные данные регулирует GDPR. В России прямой нормы, которая бы разрешала или запрещала запись собственного разговора его участником, в проверенных актах мы не нашли.",
             "There is no single worldwide rule. In the US federal law needs the consent of one party, but several states require everyone’s. In the EU national laws settle part of it and GDPR governs personal data. In Russia we found no direct provision in the checked acts that allows or bans a participant recording their own conversation."),
            ("Самый безопасный способ везде один: предупредить собеседников и получить согласие, лучше голосом в начале разговора.",
             "The safest approach is the same everywhere: tell the other people and get their consent, ideally by voice at the start of the call.")]),
        h2("ru", "Россия", "Russia"),
        ul([("Конституция, ст. 23, ч. 2: каждый имеет право на тайну телефонных переговоров, ограничение допускается только по судебному решению. Ст. 24, ч. 1: сбор, хранение и использование сведений о частной жизни без согласия не допускаются.",
             "Constitution, Art. 23(2): everyone has the right to the privacy of telephone communications, restricted only by a court decision. Art. 24(1): collecting, storing and using information about private life without consent is not allowed."),
            ("УК РФ, ст. 137: наказуемо незаконное собирание или распространение сведений о частной жизни, составляющих личную или семейную тайну, без согласия. Ст. 138 защищает тайну переговоров от нарушения. Пленум Верховного Суда № 46 от 25.12.2018 относит к «собиранию» сведений прослушивание и фиксацию аудио- и видеосредствами.",
             "Criminal Code, Art. 137: unlawful collection or spreading of information about private life that makes up a personal or family secret, without consent, is punishable. Art. 138 protects the privacy of communications. Supreme Court Plenum Resolution No. 46 of 25.12.2018 counts listening and fixing by audio or video means as “collecting” information."),
            ("Постановление Конституционного Суда 2-П/2024 истолковало ч. 1 ст. 137 применительно к приложениям родительского контроля с аудиозаписью. Случай узкий, и распространять его на запись обычных звонков нельзя.",
             "Constitutional Court Ruling 2-P/2024 interpreted Art. 137(1) for parental-control apps with audio recording. It is a narrow case and cannot be extended to recording ordinary calls."),
            ("Аудио- и видеозаписи названы доказательствами в ГПК (ст. 55) и допускаются как «иные документы» в УПК (ст. 84). Но доказательства, полученные с нарушением закона, силы не имеют (ГПК, ст. 55, ч. 2), а кто предъявляет запись, должен указать, когда, кем и в каких условиях она сделана (ГПК, ст. 77). Считается ли запись без уведомления «нарушением закона», в ГПК не определено.",
             "Audio and video recordings are named as evidence in the Civil Procedure Code (Art. 55) and admitted as “other documents” in the Criminal Procedure Code (Art. 84). But evidence obtained in breach of the law has no force (Civil Procedure Code, Art. 55(2)), and whoever presents a recording must state when, by whom and under what conditions it was made (Art. 77). Whether a recording made without notice is a “breach of the law” is not defined in the Code."),
            ("Персональные данные (152-ФЗ): запись с идентифицируемым человеком, по смыслу закона, содержит персональные данные. Закон не применяется к обработке физическим лицом исключительно для личных и семейных нужд (ст. 1, ч. 2), но как это работает для рабочих звонков, из текста не следует. Если звонки записывает организация, ей нужно основание обработки (ст. 6) и информирование людей; требования к согласию в ст. 9 — конкретное, информированное и однозначное.",
             "Personal data (Federal Law 152-FZ): a recording of an identifiable person contains personal data in the sense of the law. The law does not apply to processing by an individual solely for personal and family needs (Art. 1(2)), but how that works for work calls does not follow from the text. If an organisation records calls, it needs a legal basis (Art. 6) and has to inform people; consent under Art. 9 must be specific, informed and unambiguous.")]),
        p("Прямого ответа на вопрос «можно ли участнику записать собственный разговор без предупреждения» в этих текстах нет. Практика по нему есть в подборках судебных решений, но это не нормативные акты, и мы их здесь не пересказываем.",
          "These texts give no direct answer to “may a participant record their own conversation without notice”. Case practice on it exists in collections of court decisions, but those are not statutes and we do not retell them here."),
        h2("eu", "Евросоюз", "European Union"),
        ul([("GDPR: запись голоса и транскрипт, по которым можно определить человека, относятся к персональным данным. Нужно основание, например согласие (ст. 6(1)(a)) или законный интерес (ст. 6(1)(f)), обработка должна быть прозрачной (ст. 5(1)(a)), а человека нужно информировать (ст. 13 и 14). Для чисто личной деятельности GDPR не действует (ст. 2(2)(c)), но для рабочих звонков это исключение неочевидно.",
             "GDPR: a voice recording and a transcript from which a person can be identified are personal data. You need a basis such as consent (Art. 6(1)(a)) or legitimate interest (Art. 6(1)(f)), processing must be transparent (Art. 5(1)(a)) and the person must be informed (Arts. 13 and 14). GDPR does not cover purely personal activity (Art. 2(2)(c)), but that exception is not obvious for work calls."),
            ("Директива ePrivacy 2002/58/EC, ст. 5(1): государства-члены запрещают прослушивание и запись коммуникаций лицами, кроме пользователей, без согласия пользователей. Ст. 5(2) оставляет запись в законной деловой практике как доказательство коммерческой сделки. Прямо ли это относится к собеседнику-участнику, в тексте не сказано.",
             "ePrivacy Directive 2002/58/EC, Art. 5(1): member states prohibit listening to and recording communications by persons other than users without the users’ consent. Art. 5(2) leaves recording in lawful business practice as evidence of a commercial transaction. Whether that reaches a conversation partner who is a participant is not stated in the text."),
            ("Правила односторонней и всесторонней записи задаёт национальное право стран ЕС, мы их не проверяли. Единого правила для всего ЕС мы не нашли.",
             "One-party and all-party recording rules are set by the national laws of EU countries, which we did not check. We found no single rule for the whole EU.")]),
        h2("us", "США", "United States"),
        ul([("Федеральный закон (18 U.S.C. §2511): умышленный перехват проводной, устной или электронной коммуникации запрещён, но допускается, если перехватывающий — участник разговора или один из участников дал согласие, и цель не преступная или не гражданско-правовое правонарушение. Нарушение наказывается штрафом или лишением свободы до 5 лет. Обязанности предупреждать собеседника федеральный закон не устанавливает.",
             "Federal law (18 U.S.C. §2511): intentional interception of a wire, oral or electronic communication is prohibited, but allowed if the person intercepting is a party to the conversation or one party consented, and the purpose is not criminal or tortious. A violation is punishable by a fine or up to 5 years in prison. Federal law sets no duty to tell the other person."),
            ("Законы штатов могут быть строже. По их текстам согласие всех участников требуется в Калифорнии (Penal Code §632), Флориде (§934.03), Иллинойсе (720 ILCS 5/14-2), Вашингтоне (RCW 9.73.030), Мэриленде (Cts. &amp; Jud. Proc. §10-402), Массачусетсе (G.L. c.272 §99) и Монтане (MCA 45-8-213). Это список проверенных штатов, а не полный перечень: единого официального списка мы не нашли, остальные штаты не проверяли.",
             "State laws can be stricter. By their texts all-party consent is required in California (Penal Code §632), Florida (§934.03), Illinois (720 ILCS 5/14-2), Washington (RCW 9.73.030), Maryland (Cts. &amp; Jud. Proc. §10-402), Massachusetts (G.L. c.272 §99) and Montana (MCA 45-8-213). That is the list of states we checked, not a complete one: we found no single official list and did not check the other states.")]),
        h2("practice", "Что делать на практике", "What to do in practice"),
        ol([("Скажите в начале разговора, что вы его записываете или расшифровываете, и дождитесь согласия. Фраза «я веду запись для заметок, вы не против?» подойдёт.",
             "Say at the start that you are recording or transcribing, and wait for consent. “I’m keeping a record for notes, is that okay?” works."),
            ("Если звонок рабочий, договоритесь с компанией: у многих есть правила записи встреч.",
             "If the call is for work, check with your company: many have rules for recording meetings."),
            ("Не записывайте звонок с людьми из других стран, не выяснив, чьё право применимо: разные штаты и страны требуют разного.",
             "Do not record a call with people from other countries without finding out whose law applies: different states and countries require different things."),
            ("Храните записи и тексты ограниченное время и не показывайте посторонним. В Heardly всё лежит на вашем Mac, в папке расшифровок, и удаляется вами.",
             "Keep recordings and texts for a limited time and do not show them to outsiders. In Heardly everything sits on your Mac, in the transcripts folder, and you delete it yourself.")]),
        p('Heardly не заходит в звонок и не виден в списке участников, поэтому сам он никого не уведомляет. Как это устроено: <a href="../docs/live.html">Запись звонка без бота</a>; как записать звонок со звуком собеседника: <a href="record-call-mac-system-audio.html">гайд</a>.',
          'Heardly does not join the call and is not in the participant list, so it notifies nobody by itself. How it works: <a href="../docs/live.html">Recording a call, no bot</a>; how to capture the other person’s audio: <a href="record-call-mac-system-audio.html">the guide</a>.'),
        TRY,
        h2("sources", "Источники", "Sources"),
        src([("https://www.consultant.ru/document/cons_doc_LAW_28399/", "Конституция РФ"),
             ("https://www.consultant.ru/document/cons_doc_LAW_10699/", "УК РФ"),
             ("https://www.consultant.ru/document/cons_doc_LAW_314616/", "Пленум ВС № 46"),
             ("https://www.consultant.ru/document/cons_doc_LAW_467399/", "Постановление КС 2-П/2024"),
             ("https://www.consultant.ru/document/cons_doc_LAW_61801/", "152-ФЗ"),
             ("https://www.consultant.ru/document/cons_doc_LAW_39570/", "ГПК РФ"),
             ("https://www.consultant.ru/document/cons_doc_LAW_34481/", "УПК РФ"),
             ("https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679", "GDPR"),
             ("https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32002L0058", "ePrivacy"),
             ("https://www.law.cornell.edu/uscode/text/18/2511", "18 U.S.C. §2511"),
             ("https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&amp;sectionNum=632", "California §632"),
             ("http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL=0900-0999/0934/Sections/0934.03.html", "Florida §934.03"),
             ("https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=072000050K14-2", "Illinois 14-2"),
             ("https://app.leg.wa.gov/rcw/default.aspx?cite=9.73.030", "Washington RCW 9.73.030"),
             ("https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcj&amp;section=10-402", "Maryland §10-402"),
             ("https://malegislature.gov/Laws/GeneralLaws/PartIV/TitleI/Chapter272/Section99", "Massachusetts c.272 §99"),
             ("https://leg.mt.gov/bills/mca/title_0450/chapter_0080/part_0020/section_0130/0450-0080-0020-0130.html", "Montana 45-8-213")]),
    ]),
)

GUIDES = [G1, G2, G3]


def write(g):
    ld = seo_ld.block(seo_ld.breadcrumbs([("Главная", "Home", "/"), ("Гайды", "Guides", "/guides/"), (g["title_ru"], g["title_en"], f"/guides/{g['slug']}.html")]),
                      seo_ld.article(f"/guides/{g['slug']}.html", g["title_ru"], g["title_en"], g["desc_ru"], g["desc_en"], kind="Article"))
    head = HEAD.format(title_ru=esc(g["title_ru"]), title_en=esc(g["title_en"]), desc_ru=esc(g["desc_ru"]), desc_en=esc(g["desc_en"]),
                       canon=g["slug"] + ".html", base=BASE, dl=DL, ld=ld)
    main = f"""
<div class="d-shell" style="display:block">
  <main class="d-main vs-main">
    <div class="d-eyebrow">{bi("Гайды", "Guides")}</div>
    <h1>{bi(esc(g["title_ru"]), esc(g["title_en"]))}</h1>
    <p class="d-lede">{bi(esc(g["lede_ru"]), esc(g["lede_en"]))}</p>
    <p class="d-small">{bi(f"Сверено {CHECKED[0]}. Версии и правила меняются: проверьте по ссылкам в конце.", f"Checked {CHECKED[1]}. Versions and rules change: confirm via the links at the end.")}</p>
    {g["body"]()}
  </main>
</div>
"""
    (OUT / f"{g['slug']}.html").write_text(head + main + FOOT, encoding="utf-8")
    print("wrote guides/" + g["slug"] + ".html")


def hub():
    t_ru, t_en = "Гайды по диктовке и расшифровке на Mac", "Guides to dictation and transcription on Mac"
    d_ru = "Диктовка на Mac, запись звонка со звуком собеседника, можно ли записывать разговоры: справочные гайды по первоисточникам, без рекламных обещаний."
    d_en = "Dictation on Mac, recording a call with the other person’s audio, whether you may record conversations: reference guides from primary sources, with no marketing promises."
    ld = seo_ld.block(seo_ld.breadcrumbs([("Главная", "Home", "/"), ("Гайды", "Guides", "/guides/")]))
    head = HEAD.format(title_ru=t_ru, title_en=t_en, desc_ru=esc(d_ru), desc_en=esc(d_en), canon="", base=BASE, dl=DL, ld=ld)
    cards = ""
    for g in GUIDES:
        cards += f'<a class="vs-card" href="{g["slug"]}.html"><b>{bi(esc(g["title_ru"]), esc(g["title_en"]))}</b><p>{bi(esc(g["desc_ru"].split(". ")[0] + "."), esc(g["desc_en"].split(". ")[0] + "."))}</p></a>'
    main = f"""
<div class="d-shell" style="display:block">
  <main class="d-main vs-main">
    <div class="d-eyebrow">{bi("Гайды", "Guides")}</div>
    <h1>{bi(t_ru, t_en)}</h1>
    <p class="d-lede">{bi("Короткие справочные статьи о том, как устроены диктовка и расшифровка на Mac: что умеют встроенные средства, как записать звук звонка и что об этом говорит закон. Факты берём из официальных страниц и текстов законов, ссылки — в конце каждой статьи.",
                           "Short reference articles on how dictation and transcription work on a Mac: what the built-in tools do, how to capture call audio and what the law says. Facts come from official pages and the texts of laws, with links at the end of each article.")}</p>
    <div class="vs-cards">{cards}</div>
    <p class="d-small">{bi('Нашли неточность? Напишите на <a href="mailto:support@kekoborn.ru">support@kekoborn.ru</a>, исправим. Сравнения с другими приложениями: <a href="../vs/">Сравнения</a>.',
                           'Found an inaccuracy? Write to <a href="mailto:support@kekoborn.ru">support@kekoborn.ru</a> and we will fix it. Comparisons with other apps: <a href="../vs/">Compare</a>.')}</p>
  </main>
</div>
"""
    (OUT / "index.html").write_text(head + main + FOOT, encoding="utf-8")
    print("wrote guides/index.html")


def about():
    t_ru, t_en = "О Heardly и об операторе сервиса", "About Heardly and who runs it"
    d_ru = "Heardly — приложение для Mac: диктовка, расшифровка звонков без бота и файлов, всё на вашем компьютере. Кто делает приложение, где скачать и как связаться."
    d_en = "Heardly is a Mac app for dictation, call transcription with no bot and file transcription, all on your own computer. Who makes it, where to download it and how to get in touch."
    ld = seo_ld.block(seo_ld.breadcrumbs([("Главная", "Home", "/"), ("О Heardly", "About", "/about/")]))
    head = (HEAD.replace("{base}/guides/{canon}", "{base}/about/{canon}")
            .replace('<span lang="ru">Гайды</span><span lang="en">Guides</span></span></a>', '<span lang="ru">О Heardly</span><span lang="en">About</span></span></a>', 1))
    head = head.format(title_ru=t_ru, title_en=t_en, desc_ru=esc(d_ru), desc_en=esc(d_en), canon="", base=BASE, dl=DL, ld=ld)
    main = f"""
<div class="d-shell" style="display:block">
  <main class="d-main vs-main">
    <div class="d-eyebrow">{bi("О Heardly", "About")}</div>
    <h1>{bi(t_ru, t_en)}</h1>
    <p class="d-lede">{bi("Heardly — приложение для Mac в строке меню. Оно превращает речь в текст на самом компьютере: диктовка в любое приложение, расшифровка звонков без бота и расшифровка аудио- и видеофайлов. Это не heard.ly (книжные саммари) и не heardly.io (поиск клиентов в соцсетях): сайт приложения — heardly.pro.", "Heardly is a Mac menu bar app. It turns speech into text on the computer itself: dictation into any app, call transcription with no bot, and audio and video file transcription. It is not heard.ly (book summaries) or heardly.io (social lead search): the app’s site is heardly.pro.")}</p>
    {h2("what", "Что это за продукт", "What the product is")}
    {ul([("Работает на Mac с чипом Apple Silicon (M1 и новее), macOS 14 или новее.", "Runs on a Mac with Apple silicon (M1 or later), macOS 14 or newer."),
         ("Распознавание идёт на вашем Mac, модель скачивается один раз (около 600 МБ), потом интернет не нужен. Русский и ещё 24 европейских языка.", "Recognition runs on your Mac; the model downloads once (about 600 MB) and then no internet is needed. Russian and 24 other European languages."),
         ("Бесплатная версия остаётся навсегда: диктовка без лимита, 40 минут звонков и 40 минут файлов в месяц. Первые 14 дней открыты все функции Pro.", "The free version stays for good: unlimited dictation, 40 minutes of calls and 40 minutes of files a month. All Pro features are open for the first 14 days.")])}
    {h2("who", "Кто делает Heardly", "Who runs Heardly")}
    {p("Оператор сервиса — самозанятый гражданин РФ Алыев Руслан Мусаевич, ИНН 762706328316. Те же реквизиты указаны в <a href=\"../legal/\">оферте</a> и в <a href=\"../privacy/\">политике обработки персональных данных</a>.", "The service operator is a self-employed individual in Russia, Ruslan Alyev (Alyev Ruslan Musaevich), tax ID (INN) 762706328316. The same details are in the <a href=\"../legal/\">terms</a> and the <a href=\"../privacy/\">privacy policy</a>.")}
    {h2("contact", "Связаться", "Contact")}
    {p("Поддержка, покупка, возврат: <a href=\"mailto:support@kekoborn.ru\">support@kekoborn.ru</a>, ответ в течение 1–2 рабочих дней.", "Support, purchases, refunds: <a href=\"mailto:support@kekoborn.ru\">support@kekoborn.ru</a>, a reply within 1–2 working days.")}
    {h2("links", "Где посмотреть", "Where to look")}
    {ul([('<a href="../docs/">Документация</a>: установка, диктовка, звонки, файлы, цены.', '<a href="../docs/">Documentation</a>: install, dictation, calls, files, pricing.'),
         ('<a href="https://github.com/kekoborn/heardly-releases/releases" rel="noopener">Релизы и история версий</a> на GitHub.', '<a href="https://github.com/kekoborn/heardly-releases/releases" rel="noopener">Releases and version history</a> on GitHub.'),
         ('<a href="../docs/privacy.html">Что уходит в интернет</a>: что приложение отправляет и что нет.', '<a href="../docs/privacy.html">What leaves your Mac</a>: what the app sends and what it does not.'),
         ('<a href="../vs/">Сравнения</a> с другими приложениями и <a href="../guides/">гайды</a>.', '<a href="../vs/">Comparisons</a> with other apps and <a href="../guides/">guides</a>.')])}
    {TRY}
  </main>
</div>
"""
    out = ROOT / "about"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(head + main + FOOT.replace("<a href=\"./\"><span lang=\"ru\">Гайды</span>", "<a href=\"../guides/\"><span lang=\"ru\">Гайды</span>").replace('<a href="../vs/">', '<a href="../vs/">'), encoding="utf-8")
    print("wrote about/index.html")


if __name__ == "__main__":
    hub()
    for g in GUIDES:
        write(g)
    about()
