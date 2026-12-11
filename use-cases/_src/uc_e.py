# -*- coding: utf-8 -*-
"""Use cases, group E — content, education, sensitive. Facts: see SPEC.md (facts sheet)."""
from ucparts import *

PAGES = {}

# ───────────────────────────────────────────── youtube-subtitles-chapters
PAGES["youtube-subtitles-chapters"] = {
    "title_ru": "Субтитры, главы и описание для видео на YouTube",
    "title_en": "Subtitles, chapters and a description for a YouTube video",
    "lede_ru": "Heardly расшифровывает видеофайл на вашем Mac и отдаёт субтитры SRT. Потом чат берёт текст с таймкодами и собирает главы, описание и теги.",
    "lede_en": "Heardly transcribes a video file on your Mac and gives you SRT subtitles. Then a chat takes the timecoded text and builds chapters, a description and tags.",
    "cat": "content", "tools": ["files", "cli"], "minutes": 10, "plan": "mixed",
    "cover": "youtube-subtitles-chapters-cover", "thumb": "youtube-subtitles-chapters-thumb",
    "related": ["podcast-to-posts", "lecture-notes", "research-synthesis"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Готовый видеофайл или звук: mp4, mov, m4a, mp3, wav, aiff и другие аудио- и видеоформаты macOS. Картинка Heardly не нужна: берётся только звуковая дорожка.",
             "A finished video or audio file: mp4, mov, m4a, mp3, wav, aiff and other audio and video formats macOS supports. Heardly ignores the picture and takes only the audio track.", "req"),
            ("Любой ИИ-чат: Claude, ChatGPT или другой. Текст вы вставите сами.",
             "Any AI chat: Claude, ChatGPT or another. You paste the text yourself.", "req"),
            ("Бесплатно: 40 минут файлов в месяц и экспорт в TXT и SRT. Если ролик не влезает в остаток минут, нужен Pro или пробный период.",
             "Free: 40 minutes of files a month and export to TXT and SRT. A video that does not fit the minutes you have left needs Pro or the trial.", "opt"),
            ("Субтитры в формате VTT (для веб-плееров) и команда <code>heardly</code> в терминале.",
             "VTT subtitles (for web players) and the <code>heardly</code> terminal command.", "pro"),
        ])

        + h2("subs", "1. Получите субтитры", "1. Get the subtitles")
        + steps([
            ("Отдайте файл Heardly", "Hand the file to Heardly",
             p("Откройте попап Heardly и бросьте видео в зону внизу или нажмите «или выберите файл». Можно выбрать сразу несколько роликов — они встанут в очередь.",
               "Open the Heardly panel and drop the video into the zone at the bottom, or click “or choose file”. You can pick several videos at once, they queue up.")
             + real("menubar-popup", "Попап Heardly: внизу зона «Перетащите аудио/видео» и ссылка «или выберите файл»",
                    "The Heardly panel: the “Drop audio/video file” zone and the “or choose file” link at the bottom", size="narrow")),
            ("Дождитесь расшифровки", "Wait for the transcript",
             p('Heardly откроет Историю на разделе «Файлы». Каждая реплика там с таймкодом от начала видео. <a href="../docs/files.html">Подробнее о файлах</a>.',
               'Heardly opens History on the “Files” section. Every line has a timecode from the start of the video. <a href="../docs/files.html">More about files</a>.')
             + real("history-files", "История, раздел «Файлы»: готовая расшифровка вебинара с таймкодами",
                    "History, the Files section: a finished webinar transcript with timecodes")),
            ("Выгрузите SRT", "Export SRT",
             p('Нажмите «Экспорт», выберите SRT и «Сохранить как SRT». Этот файл грузится в YouTube Studio как субтитры. VTT — тоже там, но в Pro. <a href="../docs/export.html">Все форматы</a>.',
               'Press Export, choose SRT and “Save as SRT”. You upload this file to YouTube Studio as subtitles. VTT is in the same panel but needs Pro. <a href="../docs/export.html">All formats</a>.')
             + real("export-panel", "Панель экспорта: форматы TXT, SRT, VTT, CSV, MD, HTML, PDF, DOCX и переключатель «С таймкодами»",
                    "The Export panel: TXT, SRT, VTT, CSV, MD, HTML, PDF, DOCX and the “With timecodes” switch")),
        ])
        + h3("subs-cli", "То же из терминала", "The same from the terminal")
        + p('Если роликов много или вы любите терминал, поставьте команду в Настройки → Система → «Команда в терминале» → «Установить». Субтитры: <code>heardly video.mp4 -f srt -o video.srt</code>. Текст с таймкодами для чата: <code>heardly video.mp4 -t</code>. Команде нужен Pro. <a href="../docs/cli.html">Команда heardly</a>.',
            'If you have many videos or like the terminal, install the command in Settings → System → “Terminal command” → Install. Subtitles: <code>heardly video.mp4 -f srt -o video.srt</code>. Timecoded text for a chat: <code>heardly video.mp4 -t</code>. The command needs Pro. <a href="../docs/cli.html">The heardly command</a>.')
        + fig("youtube-subtitles-chapters-cli", "Терминал: heardly выдаёт субтитры SRT и текст с таймкодами для демо-ролика",
              "Terminal: heardly prints SRT subtitles and timecoded text for a demo clip",
              "Настоящий вывод Heardly на коротком демо-ролике.", "Real Heardly output on a short demo clip.")

        + h2("chapters", "2. Попросите главы, описание и теги", "2. Ask for chapters, a description and tags")
        + p("Возьмите текст с таймкодами: кнопка «Копировать» в Истории, «Экспорт» → TXT с включённым «С таймкодами» или вывод <code>-t</code> из терминала. Вставьте его в чат вместе с запросом.",
            "Take the text with timecodes: the Copy button in History, Export → TXT with “With timecodes” on, or the <code>-t</code> output from the terminal. Paste it into the chat together with the prompt.")
        + prompt(
            "Ниже расшифровка моего видео с таймкодами.\n"
            "1. Сделай главы для YouTube: каждая строкой «00:00 Название», название до шести слов. Первая глава строго 00:00.\n"
            "2. Напиши описание на 250–400 знаков: о чём видео и что зритель узнает.\n"
            "3. Предложи 6 тегов.\n"
            "Таймкоды бери только из текста, ничего не придумывай. Названия глав — словами из видео.\n\n"
            "[вставьте расшифровку]",
            "Below is a transcript of my video with timecodes.\n"
            "1. Make YouTube chapters, one per line as “00:00 Title”, titles up to six words. The first chapter must be exactly 00:00.\n"
            "2. Write a description of 250–400 characters: what the video is about and what the viewer learns.\n"
            "3. Suggest 6 tags.\n"
            "Take timecodes only from the text, invent nothing. Use words from the video for chapter titles.\n\n"
            "[paste the transcript]")
        + fig("youtube-subtitles-chapters-paste", "Расшифровка с таймкодами вставлена в чат вместе с запросом на главы",
              "A timecoded transcript pasted into a chat together with the request for chapters")

        + h2("result", "3. Что получится", "3. What you get")
        + p("Пример по двенадцатиминутному ролику о домашней студии:", "An example from a twelve-minute video about a home studio:")
        + result(
            "<h4>Главы</h4><ul><li><span class=\"tc\">00:00</span> Вступление: что будем собирать</li><li><span class=\"tc\">01:12</span> Микрофон: что хватит для голоса</li>"
            "<li><span class=\"tc\">04:05</span> Свет: как поставить лампу</li><li><span class=\"tc\">07:40</span> Монтаж за один вечер</li><li><span class=\"tc\">10:55</span> Итоги и список покупок</li></ul>"
            "<h4>Описание</h4><p>Собираем домашнюю студию для съёмки видео без дорогого оборудования. Разбираем, какой микрофон хватит для голоса, куда поставить лампу, чтобы не было жёстких теней, и как смонтировать ролик за один вечер в бесплатной программе. В конце — короткий список покупок.</p>"
            "<h4>Теги</h4><p>домашняя студия, запись видео, микрофон для видео, свет для съёмки, монтаж для новичков, как снимать видео</p>",
            "<h4>Chapters</h4><ul><li><span class=\"tc\">00:00</span> Intro: what we are building</li><li><span class=\"tc\">01:12</span> Microphone: what is enough for voice</li>"
            "<li><span class=\"tc\">04:05</span> Lighting: where to put the lamp</li><li><span class=\"tc\">07:40</span> Editing in one evening</li><li><span class=\"tc\">10:55</span> Wrap-up and shopping list</li></ul>"
            "<h4>Description</h4><p>We build a home studio for shooting video without expensive gear. We cover which microphone is enough for voice, where to put the lamp to avoid harsh shadows, and how to edit a video in one evening with a free program. A short shopping list at the end.</p>"
            "<h4>Tags</h4><p>home studio, video recording, microphone for video, lighting for filming, editing for beginners, how to shoot video</p>")

        + h2("next", "4. Что спросить дальше", "4. Follow-up prompts")
        + followup("next-titles", "Варианты заголовка", "Title options",
                   "Чат предложит заголовки, а вы выберете тот, что похож на вас.",
                   "The chat suggests titles and you pick the one that sounds like you.",
                   "Предложи 5 вариантов заголовка для видео. Опирайся на то, что я говорю в тексте, без кликбейта и преувеличений.",
                   "Suggest 5 title options for this video. Build on what I actually say in the text, no clickbait and no exaggeration.")
        + followup("next-translate", "Субтитры на другой язык", "Subtitles in another language",
                   "Если у вас есть SRT, вставьте его целиком: чат переведёт реплики и оставит строки с таймкодами как есть.",
                   "If you have the SRT, paste it whole: the chat translates the lines and leaves the timecode lines as they are.",
                   "Переведи этот SRT на английский. Номера и строки с таймкодами не меняй, переводи только текст реплик.\n\n[вставьте SRT]",
                   "Translate this SRT into Spanish. Do not change the numbers or the timecode lines, translate only the text of the lines.\n\n[paste the SRT]")
        + followup("next-short", "Тезисы для коротких роликов", "Points for shorts",
                   "Тот же текст можно разобрать на клипы — подробно в статье про подкасты.",
                   "The same text can be split into clips; the podcast article covers this in detail.",
                   "Найди 3 момента по 30–60 секунд, которые можно вырезать в Shorts. Дай начало, конец и первую фразу.",
                   "Find 3 moments of 30–60 seconds that could be cut into Shorts. Give the start, the end and the first sentence.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-read", "Прочитайте текст перед загрузкой", "Read the text before you upload",
             "Модель локальная и ошибается на именах, названиях программ и жаргоне. Пробегитесь по SRT глазами и поправьте такие места до загрузки в YouTube. Если в ролике русская речь вперемешку с английской, проверьте такие места особенно внимательно.",
             "The model is local and slips on names, product names and jargon. Skim the SRT and fix those spots before you upload. If the video mixes two languages, check those spots extra carefully."),
            ("tip-chapters", "Проверьте главы по видео", "Check chapters against the video",
             "Чат опирается только на текст, видео он не видит. Он может поставить границу главы чуть раньше или позже. Откройте каждый таймкод в плеере. Для глав YouTube нужна первая отметка 00:00 и минимум три главы.",
             "The chat works from text only, it does not see the video. It may put a chapter boundary a little early or late. Open each timecode in the player. YouTube chapters need a first mark at 00:00 and at least three chapters."),
            ("tip-split", "Субтитры бьются по фразам", "Subtitles are split by phrase",
             "SRT из Heardly делится по фразам, а не по длине строки на экране. Для плотной вёрстки субтитров доработайте файл в редакторе субтитров.",
             "Heardly's SRT is split by phrase, not by the length of a line on screen. For tight subtitle layout, polish the file in a subtitle editor."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук и видео остаются на Mac: распознавание локальное. Текст попадает к провайдеру чата, когда вы сами вставляете его туда. Другие соединения Heardly (проверка подписки, обновления) перечислены на странице <a href="../docs/privacy.html">«Приватность»</a>.',
             'Audio and video stay on your Mac: recognition is local. The text reaches a chat\'s provider when you paste it there. Heardly\'s other connections (subscription check, updates) are listed on the <a href="../docs/privacy.html">Privacy</a> page.'),
        ])
    ),
}

# ───────────────────────────────────────────── podcast-to-posts
PAGES["podcast-to-posts"] = {
    "title_ru": "Посты и моменты для клипов из подкаста или эфира",
    "title_en": "Posts and clip moments from a podcast or a stream",
    "lede_ru": "Heardly расшифровывает выпуск с таймкодами, а чат находит пять моментов для клипов: у каждого начало и конец, крючок и черновик поста с дословной цитатой.",
    "lede_en": "Heardly transcribes the episode with timecodes, and a chat finds five clip-worthy moments: each has start and end times, a hook and a draft post with a verbatim quote.",
    "cat": "content", "tools": ["files", "chat"], "minutes": 10, "plan": "mixed",
    "cover": "podcast-to-posts-cover", "thumb": "podcast-to-posts-thumb",
    "related": ["youtube-subtitles-chapters", "research-synthesis", "brain-dump-to-plan"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Запись подкаста, эфира или разговора с экспертом: m4a, mp3, wav, mp4, mov.",
             "A recording of a podcast, a stream or an expert call: m4a, mp3, wav, mp4, mov.", "req"),
            ("Любой ИИ-чат: Claude, ChatGPT или другой. Текст вы вставите сами.",
             "Any AI chat: Claude, ChatGPT or another. You paste the text yourself.", "req"),
            ("Бесплатно: 40 минут файлов в месяц. Часовой выпуск в них не уместится: нужен Pro или пробный период.",
             "Free: 40 minutes of files a month. A one-hour episode does not fit into that: you need Pro or the trial.", "opt"),
            ("Команда <code>heardly</code> в терминале, если выпусков много.",
             "The <code>heardly</code> terminal command if you have many episodes.", "pro"),
        ])

        + h2("transcript", "1. Расшифруйте выпуск", "1. Transcribe the episode")
        + steps([
            ("Бросьте файл в попап", "Drop the file into the panel",
             p("Откройте попап Heardly, перетащите файл в зону внизу или выберите его через «или выберите файл». Звонок или эфир, записанный в Heardly, уже лежит в Истории, этот шаг не нужен.",
               "Open the Heardly panel, drag the file into the zone at the bottom or pick it with “or choose file”. A call or stream you already recorded in Heardly is in History, so you can skip this step.")
             + real("menubar-popup", "Попап Heardly: зона «Перетащите аудио/видео» внизу",
                    "The Heardly panel: the “Drop audio/video file” zone at the bottom", size="narrow")),
            ("Откройте результат в «Файлы»", "Open the result in Files",
             p("Расшифровка появляется в Истории, в разделе «Файлы», с таймкодом у каждой реплики. В файле нет подписей «Я» и «Компьютер»: Heardly не знает, кто из гостей говорит.",
               "The transcript appears in History under “Files”, with a timecode on every line. A file has no “Me” and “Computer” labels: Heardly does not know which guest is talking.")
             + real("history-files", "История, раздел «Файлы»: расшифровка с таймкодами у каждой реплики",
                    "History, the Files section: a transcript with a timecode on every line")),
            ("Скопируйте текст с таймкодами", "Copy the text with timecodes",
             p('Нажмите «Экспорт», включите «С таймкодами», сохраните TXT и откройте его. Или в терминале: <code>heardly episode.mp3 -t -o episode.txt</code> (нужен Pro). <a href="../docs/export.html">Экспорт</a>.',
               'Press Export, switch “With timecodes” on, save the TXT and open it. Or in the terminal: <code>heardly episode.mp3 -t -o episode.txt</code> (needs Pro). <a href="../docs/export.html">Export</a>.')
             + real("export-panel", "Панель экспорта: формат TXT и переключатель «С таймкодами»",
                    "The Export panel: the TXT format and the “With timecodes” switch")),
        ])

        + h2("clips", "2. Найдите моменты для клипов", "2. Find the clip moments")
        + p("Вставьте текст в чат и попросите дословные цитаты из расшифровки: тогда крючок получится из ваших слов.",
            "Paste the text into the chat and ask for verbatim quotes from the transcript, so the hook is built from your own words.")
        + prompt(
            "Ниже расшифровка выпуска подкаста с таймкодами. Найди 5 моментов для коротких клипов по 40–90 секунд.\n"
            "Для каждого: начало и конец (таймкоды из текста), одна фраза-крючок, дословная цитата из расшифровки, почему момент сработает отдельно от выпуска.\n"
            "Цитируй дословно, ничего не переписывай и не додумывай.\n\n"
            "[вставьте расшифровку]",
            "Below is a podcast episode transcript with timecodes. Find 5 moments for short clips of 40–90 seconds.\n"
            "For each: start and end (timecodes from the text), a one-line hook, a verbatim quote from the transcript, and why it works on its own.\n"
            "Quote verbatim, do not rewrite and do not make things up.\n\n"
            "[paste the transcript]")
        + fig("podcast-to-posts-paste", "Расшифровка выпуска с таймкодами вставлена в чат вместе с запросом на пять клипов",
              "An episode transcript with timecodes pasted into a chat together with the request for five clips")

        + h2("posts", "3. Соберите посты", "3. Build the posts")
        + p("Теперь текст для публикации по каждому моменту. Чаты любят перефразировать, поэтому в запросе прямо требуйте кавычки и дословность.",
            "Now a publishable text for each moment. Chats like to paraphrase, so the prompt asks for quotation marks and verbatim wording.")
        + prompt(
            "По клипу 1 напиши: пост для Telegram до 700 знаков и начало треда из 4 постов.\n"
            "Мои слова бери дословно из расшифровки и ставь в кавычки. Не переписывай их своими. В конце — «Слушать с [таймкод]».",
            "For clip 1 write: a Telegram post of up to 700 characters and the start of a 4-post thread.\n"
            "Take my words verbatim from the transcript and put them in quotation marks. Do not replace them with your own. End with “Listen from [timecode]”.")
        + fig("podcast-to-posts-post", "Ответ чата: пост для Telegram и первый пост треда с цитатой из выпуска",
              "The chat's reply: a Telegram post and the first thread post with a quote from the episode")

        + h2("result", "4. Что получится", "4. What you get")
        + p("Пример по часовому выпуску о продажах:", "An example from a one-hour episode about sales:")
        + result(
            "<h4>Момент 1 · <span class=\"tc\">23:40–24:35</span></h4><ul><li><b>Крючок:</b> «Мы три года продавали не тем»</li>"
            "<li><b>Цитата:</b> «…посмотрел, кто остаётся после первого месяца, и это были совсем другие люди»</li><li><b>Почему сработает:</b> короткая история с поворотом, понятна без контекста выпуска</li></ul>"
            "<h4>Момент 2 · <span class=\"tc\">41:05–42:10</span></h4><ul><li><b>Крючок:</b> почему отказались от скидок</li><li><b>Цитата:</b> «Скидка приводила тех, кто уходил через месяц»</li></ul>"
            "<h4>Момент 3 · <span class=\"tc\">52:18–53:20</span></h4><ul><li><b>Крючок:</b> ошибка, которая стоила клиента</li></ul>"
            "<p class=\"muted\">… и ещё два момента с таймкодами</p>",
            "<h4>Moment 1 · <span class=\"tc\">23:40–24:35</span></h4><ul><li><b>Hook:</b> “We sold to the wrong people for three years”</li>"
            "<li><b>Quote:</b> “I looked at who is still around after the first month, and it was a completely different crowd”</li><li><b>Why it works:</b> a short story with a turn, clear without the context of the episode</li></ul>"
            "<h4>Moment 2 · <span class=\"tc\">41:05–42:10</span></h4><ul><li><b>Hook:</b> why we dropped discounts</li><li><b>Quote:</b> “A discount brought in people who left after a month”</li></ul>"
            "<h4>Moment 3 · <span class=\"tc\">52:18–53:20</span></h4><ul><li><b>Hook:</b> the mistake that cost us a client</li></ul>"
            "<p class=\"muted\">… and two more moments with timecodes</p>")

        + h2("next", "5. Что спросить дальше", "5. Follow-up prompts")
        + followup("next-quotes", "Сверка цитат", "Check the quotes",
                   "В посты стоит брать только то, что реально прозвучало. Попросите чат показать, где находится каждая цитата.",
                   "Only publish what was actually said. Ask the chat to show where each quote sits.",
                   "Для каждой цитаты в постах укажи таймкод строки, откуда она взята. Если дословного совпадения нет, так и напиши.",
                   "For every quote in the posts, give the timecode of the line it comes from. If there is no verbatim match, say so.")
        + followup("next-newsletter", "Рассылка по выпуску", "A newsletter for the episode",
                   "Из того же текста получается и письмо подписчикам.",
                   "The same text also gives you a newsletter.",
                   "Напиши письмо подписчикам про выпуск: тема, три главные мысли с моими цитатами, ссылка. Тон — как у меня в расшифровке.",
                   "Write a subscriber newsletter about the episode: subject line, three main ideas with my quotes, a link. Match the tone of my transcript.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-listen", "Послушайте момент перед нарезкой", "Listen to the moment before you cut",
             "Чат видит только текст: тон, паузы и перебивания он не слышит. Прослушайте кусок и добавьте секунду-две по краям: таймкод реплики указывает на её начало.",
             "The chat sees text only: it cannot hear tone, pauses or interruptions. Listen to the piece and add a second or two on each side: a line's timecode points to its start."),
            ("tip-long", "Длинный выпуск — по частям", "Split a long episode",
             "В часовом выпуске тысяча строк и больше. Если чат обрезает ответ или теряется, вставляйте расшифровку по полчаса и просите по 2–3 момента с каждой части.",
             "An hour-long episode runs to a thousand lines or more. If the chat cuts the answer or loses the thread, paste the transcript in half-hour parts and ask for 2–3 moments from each."),
            ("tip-voice", "Гость не подписан", "Guests are not labelled",
             "В файле нет разметки говорящих. Если нужно знать, кто сказал, в терминале есть флаг <code>-s</code>: он разделяет голоса по звучанию и ставит в начале строки «Спикер 1», «Спикер 2» (Pro). Иначе проверяйте автора цитаты по записи.",
             "A file has no speaker labels. If you need to know who said what, the terminal has the <code>-s</code> flag, which separates voices by sound and starts each line with a speaker number (Pro). Otherwise check the author of a quote against the recording."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук остаётся на Mac. Текст выпуска уходит провайдеру чата, в который вы его вставили. Если в записи гость говорил не для публики, спросите его до отправки. <a href="../docs/privacy.html">Приватность</a>.',
             'Audio stays on your Mac. The episode text goes to the provider of the chat you paste it into. If a guest spoke off the record, ask before you send it. <a href="../docs/privacy.html">Privacy</a>.'),
        ])
    ),
}

# ───────────────────────────────────────────── lecture-notes
PAGES["lecture-notes"] = {
    "title_ru": "Конспект, карточки и вопросы для самопроверки по лекции",
    "title_en": "Notes, flashcards and self-test questions from a lecture",
    "lede_ru": "Включите лекцию или вебинар на Mac, Heardly запишет звук приложения без микрофона, а чат превратит расшифровку в конспект, карточки и вопросы.",
    "lede_en": "Play a lecture or a webinar on your Mac, Heardly records the app audio without the microphone, and a chat turns the transcript into notes, flashcards and questions.",
    "cat": "education", "tools": ["live", "offline"], "minutes": 10, "plan": "mixed",
    "cover": "lecture-notes-cover", "thumb": "lecture-notes-thumb",
    "related": ["youtube-subtitles-chapters", "foreign-language-call", "meeting-memory"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Лекция, вебинар или курс, которые играют на этом Mac: браузер, YouTube, Zoom, Telegram, видеоплеер.",
             "A lecture, webinar or course playing on this Mac: a browser, YouTube, Zoom, Telegram, a video player.", "req"),
            ("Любой ИИ-чат: Claude, ChatGPT или другой. Текст вы вставите сами.",
             "Any AI chat: Claude, ChatGPT or another. You paste the text yourself.", "req"),
            ("Бесплатно: 40 минут звонков в месяц. Если у вас есть файл записи, его можно расшифровать отдельно: у файлов свои 40 минут.",
             "Free: 40 minutes of calls a month. If you have a recording file, you can transcribe it separately: files have their own 40 minutes.", "opt"),
            ("Без лимитов: Pro или 14-дневный пробный период.",
             "No limits: Pro or the 14-day trial.", "pro"),
        ])

        + h2("record", "1. Запишите лекцию", "1. Record the lecture")
        + p("Для лекции нужен только звук приложения. Микрофон выключите, чтобы в запись не попали ваши реплики и шум комнаты.",
            "For a lecture you only need the app audio. Turn the microphone off, so your own remarks and the room noise stay out of the recording.")
        + steps([
            ("Выключите микрофон, оставьте «Звук приложений»", "Turn the microphone off, keep “App Audio”",
             p("В попапе Heardly переключатель «Микрофон» выключите, «Звук приложений» оставьте включённым. Затем нажмите «Режим реального времени».",
               "In the Heardly panel turn “Microphone” off and keep “App Audio” on. Then press “Real-time mode”.")
             + fig("lecture-notes-popup", "Попап Heardly: «Микрофон» выключен, «Звук приложений» включён",
                   "The Heardly panel: “Microphone” off, “App Audio” on", size="mid")),
            ("Запустите лекцию", "Start the lecture",
             p('Откройте YouTube, вебинар или плеер и включите звук. В окне живой расшифровки появляются строки с подписью «Компьютер», потому что весь звук идёт от приложения. Строка появляется, когда преподаватель делает паузу. <a href="../docs/live.html">Живая запись</a>.',
               'Open YouTube, the webinar or a player and turn the sound on. Lines labelled “Computer” appear in the live window, since all the sound comes from an app. A line appears when the lecturer pauses. <a href="../docs/live.html">Live recording</a>.')
             + real("live-window", "Окно живой расшифровки: строки с временем и подписью «Компьютер»",
                    "The live window: lines with a time and the Computer label")),
            ("Нажмите «Стоп» и скопируйте текст", "Press Stop and copy the text",
             p("Запись сохранится в Истории, в «Звонках и встречах». Откройте её и нажмите «Копировать».",
               "The recording is saved to History under “Calls and meetings”. Open it and press Copy.")
             + real("history-calls", "История, раздел «Звонки и встречи»: запись и кнопка «Копировать»",
                    "History, Calls and meetings: a recording and the Copy button")),
        ])
        + note("tip", "Если лекция уже записана", "If the lecture is already recorded",
               "Не нужно проигрывать её заново: бросьте файл в попап Heardly, он расшифруется в разделе «Файлы» с таймкодами.",
               "No need to play it again: drop the file into the Heardly panel and it is transcribed under “Files” with timecodes.")
        + note("warn", "Спросите разрешения", "Ask permission",
               "Если вы записываете живое занятие, а не запись, которую вам дали, предупредите преподавателя и спросите, можно ли. Heardly не виден на звонке, о записи никто не узнает, пока вы не скажете.",
               "If you are recording a live class and not a recording you were given, tell the lecturer and ask if it is fine. Heardly is invisible on the call, so nobody knows about the recording unless you say so.")

        + h2("ask", "2. Попросите конспект", "2. Ask for the notes")
        + prompt(
            "Ниже расшифровка лекции. Все строки «Компьютер»: это один преподаватель.\n"
            "Сделай:\n"
            "1. Конспект по темам: заголовок и 3–5 тезисов, рядом таймкод.\n"
            "2. 10 карточек «вопрос — ответ».\n"
            "3. 5 вопросов для самопроверки без ответов (ответы дай отдельным списком в конце).\n"
            "Используй только то, что сказано в тексте. Если термин не объяснён, так и пометь.\n\n"
            "[вставьте расшифровку]",
            "Below is a lecture transcript. Every line says “Computer”: it is one lecturer.\n"
            "Please make:\n"
            "1. Notes by topic: a heading and 3–5 points, with a timecode next to each.\n"
            "2. 10 “question — answer” flashcards.\n"
            "3. 5 self-test questions without answers (put the answers in a separate list at the end).\n"
            "Use only what is said in the text. If a term is not explained, mark it.\n\n"
            "[paste the transcript]")
        + fig("lecture-notes-paste", "Расшифровка лекции вставлена в чат вместе с запросом на конспект, карточки и вопросы",
              "A lecture transcript pasted into a chat together with the request for notes, flashcards and questions")

        + h2("result", "3. Что получится", "3. What you get")
        + p("Пример по лекции о базах данных:", "An example from a lecture on databases:")
        + result(
            "<h4>Конспект: индексы</h4><ul><li>Индекс ускоряет чтение, но замедляет запись: при каждой записи обновляется и он <span class=\"tc\">12:20</span></li>"
            "<li>Составной индекс: порядок колонок важен, работает слева направо <span class=\"tc\">31:05</span></li></ul>"
            "<h4>Карточки</h4><ul><li><b>Почему индекс замедляет запись?</b> — его нужно обновлять при каждой вставке</li>"
            "<li><b>Что такое составной индекс?</b> — индекс по нескольким колонкам сразу</li></ul>"
            "<h4>Самопроверка</h4><ol><li>В каком порядке стоит указать колонки составного индекса?</li><li>Когда лишний индекс вредит?</li></ol>"
            "<p class=\"muted\">… ещё 8 карточек и 3 вопроса</p>",
            "<h4>Notes: indexes</h4><ul><li>An index speeds up reads but slows down writes: it is updated on every write too <span class=\"tc\">12:20</span></li>"
            "<li>Composite index: column order matters, it works left to right <span class=\"tc\">31:05</span></li></ul>"
            "<h4>Flashcards</h4><ul><li><b>Why does an index slow down writes?</b> — it must be updated on every insert</li>"
            "<li><b>What is a composite index?</b> — an index over several columns at once</li></ul>"
            "<h4>Self-test</h4><ol><li>In what order should the columns of a composite index go?</li><li>When does an extra index hurt?</li></ol>"
            "<p class=\"muted\">… 8 more flashcards and 3 questions</p>")

        + h2("next", "4. Что спросить дальше", "4. Follow-up prompts")
        + followup("next-quiz", "Опрос по одному", "Quiz me one at a time",
                   "Чат задаёт вопросы по очереди и проверяет ваши ответы по тексту лекции.",
                   "The chat asks questions one at a time and checks your answers against the lecture text.",
                   "Проведи по лекции опрос: задавай по одному вопросу, жди мой ответ, потом скажи, верно ли, и покажи таймкод, где это объясняли.",
                   "Quiz me on the lecture: ask one question at a time, wait for my answer, then tell me if it is right and show the timecode where it was explained.")
        + followup("next-gaps", "Что осталось неясным", "What is still unclear",
                   "Преподаватель мог перескочить через тему. Попросите чат найти такие места.",
                   "The lecturer may have skipped over a topic. Ask the chat to find those spots.",
                   "Какие термины в лекции упомянуты, но не объяснены? Составь список с таймкодами, чтобы я погуглил.",
                   "Which terms in the lecture are mentioned but not explained? Make a list with timecodes so I can look them up.")
        + followup("next-anki", "Карточки для приложения", "Cards for a flashcard app",
                   "Если вы учите карточки в приложении, попросите готовый формат для импорта.",
                   "If you study with a flashcard app, ask for an import-ready format.",
                   "Выведи карточки в виде таблицы из двух колонок через табуляцию: вопрос и ответ, без нумерации.",
                   "Output the flashcards as a two-column tab-separated table: question and answer, no numbering.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-free", "Сколько хватит бесплатно", "How far the free plan goes",
             "На бесплатном тарифе 40 минут живых звонков в месяц. Это одна короткая лекция. Если у вас есть запись, расшифруйте её как файл: у файлов свой счётчик на 40 минут. Для длинных курсов есть Pro и пробный период.",
             "The free plan gives 40 minutes of live calls a month: one short lecture. If you have the recording, transcribe it as a file: files have their own 40-minute counter. For long courses there is Pro and the trial."),
            ("tip-terms", "Термины и формулы", "Terms and formulas",
             "Локальная модель слышит только речь, слайдов она не видит. Формулы, код и редкие термины она может записать неточно. Сверьте их со слайдами, прежде чем зубрить карточки.",
             "The local model only hears speech and never sees the slides. Formulas, code and rare terms may be written down wrongly. Check them against the slides before you memorise the cards."),
            ("tip-quiet", "Без посторонних звуков", "No stray sounds",
             "«Звук приложений» слышит то, что играет на Mac. Закройте лишние вкладки и приложения со звуком, иначе в расшифровку попадёт чужая речь.",
             "“App Audio” hears what plays on your Mac. Close extra tabs and apps with sound, otherwise someone else's speech ends up in the transcript."),
            ("tip-offline", "Что уходит в интернет", "What goes online",
             'Запись и расшифровка идут локально, без сети, после того как модель скачана. Текст уходит в чат, когда вы сами вставляете его туда. Если вам хватает самой расшифровки, чат не нужен. Другие соединения Heardly (проверка подписки, обновления) перечислены на странице <a href="../docs/privacy.html">«Приватность»</a>.',
             'Recording and transcription run locally, without a network, once the model is downloaded. The text goes to a chat when you paste it there. If the transcript itself is enough for you, you do not need a chat at all. Heardly\'s other connections (subscription check, updates) are listed on the <a href="../docs/privacy.html">Privacy</a> page.'),
        ])
    ),
}

# ───────────────────────────────────────────── private-conversations
PAGES["private-conversations"] = {
    "title_ru": "Записать закрытую консультацию и ничего не выпустить из Mac",
    "title_en": "Record a confidential session and keep it on your Mac",
    "lede_ru": "Для юриста, психолога, врача или проекта под NDA: Звук остаётся на Mac, распознавание идёт на нём, а расшифровки лежат обычными файлами. Когда модель скачана, Heardly работает и без интернета. Текст уходит в чат, только если вы подключили Heardly к чату или сами вставили его туда, и тогда имена и суммы лучше заменить заранее.",
    "lede_en": "For a lawyer, therapist, doctor or an NDA project: Audio stays on your Mac, recognition runs on it, and transcripts are plain files. Once the model is downloaded, Heardly also works without the internet. Text leaves the Mac only if you connected Heardly to a chat or paste it into one yourself, and then it is better to replace names and amounts first.",
    "cat": "sensitive", "tools": ["offline", "live", "files"], "minutes": 15, "plan": "mixed",
    "cover": "private-conversations-cover", "thumb": "private-conversations-thumb",
    "related": ["meeting-memory", "lecture-notes", "voice-messages"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac с уже скачанной моделью распознавания. Модель качается при первом запуске, до этого нужен интернет.",
             "Heardly on your Mac with the recognition model already downloaded. The model downloads on first launch, so you need the internet until then.", "req"),
            ("Согласие человека на запись. Heardly не виден собеседнику, поэтому спросите и услышьте ответ.",
             "The person's consent to the recording. Heardly is invisible to the other side, so ask and get an answer.", "req"),
            ("ИИ-чат — только если решите им пользоваться и сами уберёте из текста имена и суммы.",
             "An AI chat, only if you decide to use one and strip names and amounts from the text yourself.", "opt"),
            ("Без лимитов на минуты: Pro или пробный период. Pro живёт ещё две недели после последней удачной проверки подписки, даже без сети.",
             "No minute limits: Pro or the trial. Pro stays alive for two more weeks after the last successful subscription check, even without a network.", "pro"),
        ])
        + note("warn", "Что эта статья не делает", "What this article does not do",
               "Здесь описан порядок работы с программой, юридической консультации в статье нет. Heardly не заявляет соответствия отраслевым требованиям и законам о персональных данных. Правила хранения записей и согласия определяют ваш закон, ваша организация и ваш договор.",
               "This article describes a way of working with the app. It is not legal advice. Heardly makes no claim of compliance with industry rules or data-protection laws. The rules for storing recordings and consent come from your law, your organisation and your contract.")

        + h2("what", "1. Что уходит в интернет, а что нет", "1. What goes online and what does not")
        + p('Звук с микрофона и звук приложений не передаётся никуда: распознавание целиком идёт на Mac. Расшифровки лежат обычными файлами. Всё, что Heardly всё же отправляет, перечислено ниже. <a href="../docs/privacy.html">Страница о приватности</a>.',
            'Microphone audio and app audio are never transmitted: recognition runs entirely on the Mac. Transcripts are plain files. Everything Heardly does send is listed below. <a href="../docs/privacy.html">The privacy page</a>.')
        + ul([
            ("первый запуск: загрузка модели распознавания; позже, раз в три дня и после обновления приложения, проверка, нет ли обновления модели для русского языка;",
             "first launch: downloading the recognition model; later, every three days and after an app update, a check for a Russian-language model update;"),
            ("запуск приложения: короткий пинг с идентификатором устройства, версией Heardly и статусом (бесплатный, пробный или Pro), не чаще раза в 6 часов;",
             "app launch: a short ping with a device ID, the Heardly version and the status (free, trial or Pro), at most once every 6 hours;"),
            ("проверка подписки, не чаще раза в сутки: email подписки и признак устройства, без содержимого записей (команда <code>heardly</code> проверяет подписку при каждом запуске);",
             "subscription check, at most once a day: the subscription email and a device marker, no recording content (the <code>heardly</code> command checks the subscription on every run);"),
            ("обновления: проверка новой версии раз в час, пока приложение запущено, и загрузка файла;",
             "updates: checking for a new version every hour while the app runs, and downloading its file;"),
            ("сбой или зависание приложения: отчёт со стеком вызовов, версиями приложения и macOS и выборочные замеры скорости работы, без текста расшифровок и звука;",
             "a crash or freeze: a report with the call stack and the app and macOS versions, plus sampled timing measurements, without transcript text or audio;"),
            ("связь с чатами, только если вы её подключили: текст звонков во время записи (шаг 2).",
             "the chat link, only if you connected it: the text of your calls while you record (step 2)."),
        ])

        + h2("setup", "2. Настройте Mac перед сессией", "2. Set up the Mac before the session")
        + steps([
            ("Выключите Wi-Fi", "Turn Wi-Fi off",
             p("После загрузки модели диктовка, звонки и файлы распознаются без сети. Если выключить Wi-Fi, ничего из этого не отправится: ни пинг при запуске, ни проверка подписки, ни обновления, ни отчёты о сбоях.",
               "Once the model is downloaded, dictation, calls and files are recognised without a network. With Wi-Fi off none of that is sent: no launch ping, subscription checks, updates or crash reports.")
             + fig("private-conversations-wifi", "Переключатель Wi-Fi в выключенном положении",
                   "The Wi-Fi switch in the off position", size="mid")),
            ("Только если подключали Heardly к чату", "Only if you connected Heardly to a chat",
             p("По умолчанию связи с чатами нет, и делать здесь ничего не нужно. Она появляется, только если вы сами подключили Heardly к Claude или ChatGPT и подтвердили доступ на Mac. Тогда в Настройки → Система включён «Живой звонок в чатах», и во время записи текст звонка идёт на сервер-посредник Heardly и в подключённый чат. Перед закрытой встречей выключите этот переключатель: отправка остановится. Копия последних звонков при этом остаётся на сервере. Чтобы стереть её и отключить чаты, нажмите «Отвязать» в строке «Отвязать чаты».",
               "By default Heardly has no link to any chat, and there is nothing to do here. The link only exists if you connected Heardly to Claude or ChatGPT yourself and approved access on the Mac. Then “Live call in chats” in Settings → System is on, and while you record, the call text goes to the Heardly relay and the connected chat. Turn that switch off before a confidential session: sending stops. A copy of your last calls stays on the server, though. To erase it and disconnect the chats, press Unlink in the “Unlink chats” row.")
             + fig("private-conversations-switch", "Настройки → Система: переключатель «Живой звонок в чатах» выключен",
                   "Settings → System: the “Live call in chats” switch is off")),
            ("Уберите папку расшифровок из облака", "Keep the transcripts folder out of the cloud",
             p("Каждая запись — это .txt в папке расшифровок (по умолчанию <code>~/Documents/Heardly</code>). У Heardly нет облака и синхронизации, но папку может подхватить iCloud Drive или другой сервис, если он следит за «Документами». Нажмите «Изменить…» и выберите папку вне синхронизируемых, например в домашней директории.",
               "Every recording is a .txt in the transcripts folder (by default <code>~/Documents/Heardly</code>). Heardly has no cloud and no sync, but iCloud Drive or another service may pick the folder up if it watches “Documents”. Press “Change…” and choose a folder that is not synced, for example in your home directory.")
             + real("settings-recordings", "Настройки → Записи: «Папка для расшифровок» с кнопками «Открыть в Finder» и «Изменить…»",
                    "Settings → Recordings: the transcripts folder with the Open in Finder and Change… buttons")),
        ])

        + h2("record", "3. Запишите разговор", "3. Record the conversation")
        + steps([
            ("Спросите согласие и включите запись", "Ask for consent and start recording",
             p("Скажите, что ведёте запись, и зачем. Для очной встречи оставьте включённым только «Микрофон», для видеозвонка — «Микрофон» и «Звук приложений». Нажмите «Режим реального времени».",
               "Say that you are recording, and why. For an in-person session keep only “Microphone” on; for a video call use “Microphone” and “App Audio”. Press “Real-time mode”.")
             + real("menubar-popup", "Попап Heardly: переключатели «Микрофон» и «Звук приложений», кнопка «Режим реального времени»",
                    "The Heardly panel: the Microphone and App Audio switches and the Real-time mode button", size="narrow")),
            ("Остановите и проверьте", "Stop and check",
             p("«Стоп» — запись попадает в Историю и в папку обычным .txt. Если очная встреча идёт с одного микрофона, все реплики подписаны «Я»: Heardly различает источники звука; людей по голосу он не разделяет.",
               "Press Stop: the recording lands in History and in the folder as a plain .txt. If an in-person session runs on one microphone, every line is labelled “Me”: Heardly tells sound sources apart; it does not separate people by voice.")),
        ])
        + p('Уже есть диктофонная запись? Бросьте её в попап: файл расшифруется тоже локально. <a href="../docs/files.html">Расшифровка файлов</a>.',
            'Already have a dictaphone recording? Drop it into the panel: the file is transcribed locally too. <a href="../docs/files.html">Transcribing files</a>.')

        + h2("anon", "4. Если ИИ всё же нужен: уберите личное сами", "4. If you still want an AI: strip the personal details yourself")
        + p("Когда вы вставляете расшифровку в чат, этот текст уходит провайдеру чата. Поэтому сначала замените всё, что указывает на человека. Откройте .txt в любом редакторе и пройдитесь поиском и заменой.",
            "When you paste a transcript into a chat, that text goes to the chat's provider. So first replace everything that points to a person. Open the .txt in any editor and run find and replace.")
        + fig("private-conversations-anon", "Поиск и замена в редакторе: имя, компания, телефон и сумма заменены на метки",
              "Find and replace in an editor: a name, a company, a phone number and an amount replaced with placeholders")
        + p("Не забудьте падежи («Иванову», «у Иванова»), сокращения, адреса, даты рождения и номера документов. Список замен храните отдельно от текста, чтобы вернуть имена в готовый документ вручную.",
            "Do not forget other forms of a name (initials, nicknames, and case endings in Russian), addresses, birth dates and document numbers. Keep the list of replacements apart from the text, so you can put the names back into the finished document by hand.")
        + prompt(
            "Ниже расшифровка консультации. Имена, компании, телефоны и суммы заменены метками: «Клиент А», [компания], [телефон], [сумма].\n"
            "Сделай краткие заметки: о чём шла речь, какие вопросы остались открытыми, что клиент просил сделать.\n"
            "Метки не раскрывай и не пытайся угадать. Используй только текст ниже.\n\n"
            "[вставьте обезличенный текст]",
            "Below is a consultation transcript. Names, companies, phone numbers and amounts are replaced with placeholders: “Client A”, [company], [phone], [amount].\n"
            "Write short notes: what was discussed, which questions are still open, what the client asked for.\n"
            "Do not guess or reveal the placeholders. Use only the text below.\n\n"
            "[paste the anonymised text]")
        + p("Если облачный ИИ не нужен, читайте расшифровку сами: в Истории есть поиск по тексту записей, а файлы открываются в любом редакторе.",
            "If you skip cloud AI, read the transcript yourself: History searches the text of your recordings, and the files open in any editor.")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример заметок по обезличенному тексту:", "An example of notes from an anonymised text:")
        + result(
            "<h4>О чём шла речь</h4><ul><li>[Компания] не вернула [сумму] после расторжения договора <span class=\"tc\">03:10</span></li><li>Клиент А хочет сначала написать претензию, а не идти в суд <span class=\"tc\">11:45</span></li></ul>"
            "<h4>Открытые вопросы</h4><ul><li>Есть ли у клиента А акт приёмки?</li><li>Куда была отправлена последняя переписка?</li></ul>"
            "<h4>Что просил клиент</h4><ul><li>Прислать план действий до пятницы</li></ul>"
            "<p class=\"muted\">Имена и суммы вернёте сами, по своему списку замен.</p>",
            "<h4>What was discussed</h4><ul><li>[Company] did not return [amount] after the contract was ended <span class=\"tc\">03:10</span></li><li>Client A wants to send a written claim first, not go to court <span class=\"tc\">11:45</span></li></ul>"
            "<h4>Open questions</h4><ul><li>Does Client A have an acceptance act?</li><li>Where was the latest correspondence sent?</li></ul>"
            "<h4>What the client asked for</h4><ul><li>Send an action plan by Friday</li></ul>"
            "<p class=\"muted\">You put names and amounts back yourself, from your replacement list.</p>")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-plan", "План действий без личных данных", "An action plan without personal data",
                   "Из обезличенных заметок чат соберёт план, к которому вы потом допишете имена.",
                   "From the anonymised notes the chat builds a plan, and you add the names afterwards.",
                   "Составь по заметкам план действий для Клиента А по шагам, с примерными сроками. Ничего не добавляй от себя, отметь, чего не хватает.",
                   "Build an action plan for Client A from the notes, step by step with rough dates. Add nothing of your own and mark what is missing.")
        + followup("next-questions", "Вопросы к следующей встрече", "Questions for the next session",
                   "Список недостающего поможет подготовиться заранее.",
                   "A list of what is missing helps you prepare in advance.",
                   "Какие вопросы мне стоит задать на следующей встрече, чтобы закрыть открытые пункты? Список по приоритету.",
                   "Which questions should I ask at the next session to close the open points? A list by priority.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-consent", "Согласие — до записи", "Consent comes before recording",
             "Во многих странах и организациях запись без предупреждения недопустима. Скажите в начале, зачем вы записываете, и сохраните ответ так, как требует ваша практика.",
             "In many countries and organisations recording without telling people is not acceptable. Say at the start why you are recording, and keep the answer the way your practice requires."),
            ("tip-files", "Файлы лежат открыто", "The files sit in the open",
             "Расшифровки — обычные .txt: их увидит любой, у кого есть доступ к вашей учётной записи на Mac и к резервным копиям. Включите FileVault и пароль входа, а ненужные записи удаляйте из Истории и из папки.",
             "Transcripts are plain .txt files: anyone with access to your Mac account and your backups can see them. Turn on FileVault and a login password, and delete records you no longer need from History and from the folder."),
            ("tip-wifi", "Проверьте работу без сети заранее", "Test it offline beforehand",
             "Сделайте тестовую запись с выключенным Wi-Fi до первой настоящей сессии. Если модель ещё не загрузилась, работать без интернета не получится.",
             "Make a test recording with Wi-Fi off before your first real session. If the model has not finished downloading, it will not work without the internet."),
        ])
    ),
}
