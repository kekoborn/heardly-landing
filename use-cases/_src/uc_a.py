# -*- coding: utf-8 -*-
"""Use cases, group A — meetings. Facts: see SPEC.md (facts sheet)."""
from ucparts import *

PAGES = {}

# ───────────────────────────────────────────── meeting-summary (reference article)
PAGES["meeting-summary"] = {
    "title_ru": "Резюме и задачи после любой встречи",
    "title_en": "A summary and action items after any meeting",
    "lede_ru": "Heardly записывает звонок без бота, а чат превращает расшифровку в короткое резюме: что решили, кто что делает и к какому сроку, что осталось открытым.",
    "lede_en": "Heardly records the call without a bot, and a chat turns the transcript into a short summary: what was decided, who does what by when, and what is still open.",
    "cat": "meetings", "tools": ["live", "chat"], "minutes": 5, "plan": "mixed",
    "cover": "meeting-summary-cover", "thumb": "meeting-summary-thumb",
    "related": ["follow-up-email", "catch-up-live", "meeting-memory"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и запись звонка: Zoom, Meet, Telegram, браузер — любое приложение.",
             "Heardly on your Mac and a recorded call: Zoom, Meet, Telegram, a browser tab — any app.", "req"),
            ("Любой ИИ-чат: Claude, ChatGPT или другой. Расшифровку вы вставите сами.",
             "Any AI chat: Claude, ChatGPT or another one. You paste the transcript yourself.", "req"),
            ("Heardly, подключённый к Claude или ChatGPT: чат сам прочитает звонок, копировать ничего не нужно.",
             "Heardly connected to Claude or ChatGPT: the chat reads the call itself, nothing to copy.", "pro"),
        ])

        + h2("record", "1. Запишите встречу", "1. Record the meeting")
        + steps([
            ("Включите оба источника", "Turn on both sources",
             p("В попапе Heardly должны быть включены «Микрофон» (ваш голос) и «Звук приложений» (собеседники). Нажмите «Режим реального времени».",
               "In the Heardly panel, keep both “Microphone” (your voice) and “App Audio” (everyone else) on. Press “Real-time mode”.")
             + real("menubar-popup", "Попап Heardly в строке меню: кнопка записи и переключатели источников",
                    "The Heardly menu bar panel: the record button and the source switches", size="narrow")),
            ("Говорите как обычно", "Talk as usual",
             p("Текст появляется в окне живой расшифровки с временем и подписью: «Я» — вы, «Компьютер» — собеседники. В звонок никто не подключается, поэтому предупредите участников, что ведёте запись.",
               "Text appears in the live window with a time and a label: “Me” is you, “Computer” is everyone else. Nobody joins the call, so tell the others you are recording.")
             + real("live-window", "Окно живой расшифровки: строки с временем и подписями «Я» и «Компьютер»",
                    "The live window: lines with a time and the Me / Computer labels")),
            ("Нажмите «Стоп»", "Press Stop",
             p("Запись сохранится в Историю, в раздел «Звонки и встречи», и обычным файлом в папку расшифровок.",
               "The recording is saved to History under “Calls and meetings” and as a plain file in your transcripts folder.")),
        ])

        + h2("ask", "2. Попросите резюме", "2. Ask for the summary")
        + p("Есть два пути. Первый работает на любом тарифе, второй избавляет от копирования.",
            "There are two ways. The first works on any plan, the second saves you the copying.")
        + h3("ask-paste", "Вариант А. Вставить расшифровку в чат", "Option A. Paste the transcript into a chat")
        + p("Откройте запись в Истории, нажмите «Копировать» и вставьте текст в чат вместе с запросом ниже. Подойдёт любой чат, в том числе бесплатный.",
            "Open the recording in History, press Copy and paste the text into a chat together with the prompt below. Any chat will do, including a free one.")
        + real("history-calls", "История, раздел «Звонки и встречи»: список записей и расшифровка",
               "History, Calls and meetings: the list of recordings and a transcript")
        + prompt(
            "Ниже расшифровка встречи. «Я» — это я, «Компьютер» — остальные участники.\n"
            "Сделай резюме:\n"
            "1. Что решили (одна строка на решение).\n"
            "2. Задачи: кто, что, к какому сроку.\n"
            "3. Открытые вопросы, на которые никто не ответил.\n"
            "Имена и сроки бери только из текста. Если срок не назван, пиши «срок не назван».\n\n"
            "[вставьте расшифровку]",
            "Below is a meeting transcript. “Me” is me, “Computer” is everyone else on the call.\n"
            "Write a summary:\n"
            "1. What was decided (one line per decision).\n"
            "2. Action items: who, what, by when.\n"
            "3. Open questions nobody answered.\n"
            "Take names and dates only from the text. If no date was given, write “no date given”.\n\n"
            "[paste the transcript]")
        + fig("meeting-summary-paste", "Расшифровка встречи вставлена в чат вместе с запросом на резюме",
              "A meeting transcript pasted into a chat together with the summary request")
        + h3("ask-mcp", "Вариант Б. Спросить чат, подключённый к Heardly", "Option B. Ask a chat connected to Heardly")
        + p('Если Heardly подключён к <a href="../docs/mcp.html">Claude или ChatGPT</a>, чат читает звонок сам — во время записи и после неё. Напишите <code>@Heardly</code>, затем запрос. Чат помнит три последних звонка.',
            'If Heardly is connected to <a href="../docs/mcp.html">Claude or ChatGPT</a>, the chat reads the call itself, during the recording and after it. Type <code>@Heardly</code>, then the prompt. The chat keeps the last three calls.')
        + prompt(
            "@Heardly сделай резюме последнего звонка: решения, задачи с ответственными и сроками, открытые вопросы. Имена и сроки — только из расшифровки.",
            "@Heardly summarise the last call: decisions, action items with owners and dates, open questions. Names and dates only from the transcript.")

        + h2("result", "3. Что получится", "3. What you get")
        + p("Пример по получасовой встрече о запуске лендинга:", "An example from a half-hour meeting about a landing page launch:")
        + result(
            "<h4>Решили</h4><ul><li>Запуск переносим на 14 ноября: оплата картой ещё не подключена <span class=\"tc\">14:12</span></li>"
            "<li>Тариф «Команда» на старте не показываем <span class=\"tc\">14:21</span></li></ul>"
            "<h4>Задачи</h4><ul><li><b>Марина</b> — новый первый экран, к среде</li><li><b>Олег</b> — подключить оплату картой, к пятнице</li>"
            "<li><b>Я</b> — согласовать тексты с юристом, срок не назван</li></ul>"
            "<h4>Открытые вопросы</h4><ul><li>Кто пишет письмо подписчикам о запуске?</li></ul>",
            "<h4>Decided</h4><ul><li>The launch moves to 14 November: card payments are not connected yet <span class=\"tc\">14:12</span></li>"
            "<li>The Team plan stays hidden at launch <span class=\"tc\">14:21</span></li></ul>"
            "<h4>Action items</h4><ul><li><b>Marina</b> — new hero section, by Wednesday</li><li><b>Oleg</b> — connect card payments, by Friday</li>"
            "<li><b>Me</b> — clear the copy with the lawyer, no date given</li></ul>"
            "<h4>Open questions</h4><ul><li>Who writes the launch email to subscribers?</li></ul>")

        + h2("next", "4. Что спросить дальше", "4. Follow-up prompts")
        + followup("next-email", "Письмо участникам", "An email to the attendees",
                   "Тот же чат напишет письмо с итогами, а вы проверите его и отправите.",
                   "The same chat writes the recap email; you only check it and send it.",
                   "Напиши короткое письмо участникам с итогами: решения и задачи списком, без вступлений. Тон — дружелюбный, на «вы».",
                   "Write a short recap email to the attendees: decisions and action items as lists, no preamble. Friendly tone.")
        + followup("next-mine", "Только мои задачи", "Only my action items",
                   "Если на встрече много людей, попросите выделить только ваши задачи.",
                   "In a big meeting, ask for just your own part.",
                   "Какие задачи на этой встрече взял на себя я? Приведи мою фразу, где я это пообещал.",
                   "Which action items did I take on in this meeting? Quote the line where I promised each one.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-names", "Назовите имена вслух", "Say the names out loud",
             "Подпись «Я» или «Компьютер» зависит от источника звука, голоса Heardly не различает. Если на звонке четверо, чат поймёт, кто есть кто, только по обращениям: «Олег, возьмёшь оплату?». Проговаривайте имя и срок, когда раздаёте задачи.",
             "Heardly labels a line “Me” or “Computer” by where the sound came from; it does not tell voices apart. With four people on the call, the chat can only tell who is who from how people address each other: “Oleg, can you take payments?”. Say the name and the date when you hand out a task."),
            ("tip-check", "Сверяйте сроки с расшифровкой", "Check dates against the transcript",
             "Чат может перепутать «к среде» и «в среду». Прежде чем рассылать резюме, откройте запись и проверьте сроки по времени реплики.",
             "A chat can mix up “by Wednesday” and “on Wednesday”. Before you send the summary, open the recording and check the dates at the time of the line."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук не покидает Mac: распознавание идёт локально. Текст звонка уходит туда, куда вы его отправили: в чат, в который вставили расшифровку, или — в варианте Б — на сервер-посредник Heardly и в подключённый чат. Подробнее — в разделе <a href="../docs/mcp-copilot.html#privacy">о приватности</a>.',
             'Audio never leaves your Mac: recognition is local. The call text goes where you send it: to the chat you pasted it into or, in option B, to the Heardly relay and the connected chat. Details are in <a href="../docs/mcp-copilot.html#privacy">the privacy section</a>.'),
        ])
    ),
}


# ───────────────────────────────────────────── catch-up-live
PAGES["catch-up-live"] = {
    "title_ru": "Вернуться в разговор, не переспрашивая",
    "title_en": "Catch up mid-call without asking “sorry, what?”",
    "lede_ru": "Отвлеклись или подключились с опозданием: спросите чат, подключённый к Heardly, что было за последние минуты, и ответьте по делу, не прося повторить.",
    "lede_en": "Got distracted or joined late? Ask the chat connected to Heardly what happened in the last few minutes and answer on point, without asking anyone to repeat.",
    "cat": "meetings", "tools": ["live", "chat"], "minutes": 5, "plan": "pro",
    "cover": "catch-up-live-cover", "thumb": "catch-up-live-thumb",
    "related": ["meeting-summary", "foreign-language-call", "sales-copilot"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и звонок в любом приложении: Zoom, Meet, Telegram, браузер.",
             "Heardly on your Mac and a call in any app: Zoom, Meet, Telegram, a browser tab.", "req"),
            ("Heardly, подключённый к Claude или ChatGPT, и включённый переключатель «Живой звонок в чатах». Подключение делается один раз, по <a href=\"../docs/mcp.html\">инструкции</a>; переключатель включается при подключении.",
             "Heardly connected to Claude or ChatGPT, with the “Live call in chats” switch on. You connect once, following <a href=\"../docs/mcp.html\">the guide</a>; the switch turns on when you connect.", "pro"),
            ("Чат открыт рядом со звонком, например в соседнем окне или на втором экране.",
             "The chat open next to the call, for example in a second window or on a second screen.", "opt"),
        ])

        + h2("setup", "1. Подготовьтесь до звонка", "1. Set up before the call")
        + p("Подключение чата делается один раз, дальше этот шаг не повторяется.",
            "You connect a chat once; after that this step is not repeated.")
        + steps([
            ("Проверьте «Живой звонок в чатах»", "Check “Live call in chats”",
             p("В Heardly откройте «Настройки» → «Система». Переключатель включается, когда вы подключаете чат и подтверждаете доступ на Mac; если он выключен, включите его. Пока он включён, подключённые чаты видят звонок, пока идёт запись. Если выключить, чаты перестанут его видеть: это пауза, привязка остаётся.",
               "In Heardly open Settings → System. The switch turns on when you connect a chat and approve access on the Mac; if it is off, turn it on. While it is on, connected chats see the call as long as a recording is running. Turning it off is a pause: the chats stop seeing the call, and the link stays.")
             + real("mcp-settings", "Настройки → Система: переключатель «Живой звонок в чатах»",
                    "Settings → System: the “Live call in chats” switch")),
            ("Начните запись в режиме реального времени", "Start recording in real-time mode",
             p("Как обычно: «Микрофон» и «Звук приложений» включены, затем «Режим реального времени». Если подключаетесь к звонку, который уже идёт, начните запись сразу, как зашли: то, что было до этого, Heardly не слышал.",
               "As usual: “Microphone” and “App Audio” on, then “Real-time mode”. If you join a call that is already running, start recording as soon as you enter: Heardly did not hear what was said before that.")
             + real("menubar-popup", "Попап Heardly: источники звука и кнопка записи",
                    "The Heardly panel: the sound sources and the record button", size="narrow")),
            ("Позовите Heardly в чате", "Call Heardly in the chat",
             p("Напишите в Claude или ChatGPT <code>@Heardly</code>. Откроется карточка Heardly Live: статус записи и последние реплики. Дальше вы пишете в этом же чате обычными словами.",
               "Type <code>@Heardly</code> in Claude or ChatGPT. The Heardly Live card opens with the recording status and the latest lines. From there you write in the same chat in plain words.")
             + real("mcp-live-card", "Чат с @Heardly: карточка Heardly Live с репликами и статусом «Идёт запись»",
                    "A chat with @Heardly: the Heardly Live card with lines and the “Recording” status")),
        ])

        + h2("ask", "2. Спросите, что вы пропустили", "2. Ask what you missed")
        + p("В момент, когда поняли, что потеряли нить, напишите в чат. Не ждите паузы в разговоре: пишите сразу и слушайте дальше, пока чат отвечает.",
            "The moment you notice you lost the thread, type into the chat. Do not wait for a pause: type right away and keep listening while the chat answers.")
        + prompt(
            "@Heardly я отвлёкся на пару минут. Что я пропустил? Коротко: о чём говорили, что решили и был ли вопрос ко мне. Сейчас 14:37.",
            "@Heardly I got distracted for a couple of minutes. What did I miss? Keep it short: what was discussed, what was decided, and was there a question for me. It is 14:37 now.")
        + fig("catch-up-live-ask", "Чат: карточка Heardly Live и запрос «Я отвлёкся на пару минут. Что я пропустил?»",
              "A chat: the Heardly Live card and the request “I got distracted for a couple of minutes. What did I miss?”")
        + p("Время в запросе нужно, чтобы чат точно знал, что значит «последние минуты»: в расшифровке у реплик есть время, а часов у чата может не быть.",
            "The time in the prompt tells the chat what “the last few minutes” means: lines in the transcript carry times, but the chat may not have a clock.")
        + h3("ask-late", "Если вы подключились позже", "If you joined late")
        + p("Скажите чату, с какого момента вы слышите звонок: он не знает, когда вы зашли.",
            "Tell the chat when you started listening: it does not know when you joined.")
        + prompt(
            "@Heardly я зашёл на звонок в 14:20. Что обсуждали с 14:05 до этого момента? Три-четыре пункта и последний открытый вопрос.",
            "@Heardly I joined the call at 14:20. What was discussed between 14:05 and then? Three or four points and the last open question.")
        + note("tip", "Бесплатный путь", "The free way",
               "Без Pro и подключения к чату можно открыть окно живой расшифровки, нажать «Последние» (она копирует расшифровку за последние секунды: число вы задаёте сами) и вставить текст в любой чат с тем же запросом.",
               "Without Pro and the chat connection you can open the live window, press “Copy last” (it copies the last stretch of the transcript, and you set the number of seconds) and paste the text into any chat with the same prompt.")

        + h2("result", "3. Что получится", "3. What you get")
        + p("Пример: вы отвлеклись на пять минут во время планёрки о запуске.",
            "An example: you were distracted for five minutes during a launch planning meeting.")
        + result(
            "<p>За последние пять минут (14:32–14:37) обсуждали перенос релиза:</p>"
            "<ul><li>Андрей предложил сдвинуть запуск на 14 ноября: не готов биллинг <span class=\"tc\">14:32</span></li>"
            "<li>Марина: дизайн успеет к пятнице, если тексты придут до среды <span class=\"tc\">14:34</span></li>"
            "<li><b>Вас спросили:</b> «Успеет ли поддержка подготовить ответы к запуску?» Ответа пока не было <span class=\"tc\">14:36</span></li></ul>",
            "<p>Over the last five minutes (14:32–14:37) the team discussed moving the release:</p>"
            "<ul><li>Andrew proposed moving the launch to 14 November: billing is not ready <span class=\"tc\">14:32</span></li>"
            "<li>Marina: design can make Friday if the copy arrives by Wednesday <span class=\"tc\">14:34</span></li>"
            "<li><b>You were asked:</b> “Can support have answers ready for the launch?” No answer yet <span class=\"tc\">14:36</span></li></ul>")

        + h2("next", "4. Что спросить дальше", "4. Follow-up prompts")
        + followup("next-quote", "Что именно сказали", "What exactly was said",
                   "Если пересказа мало, попросите дословную цитату и время.",
                   "If a paraphrase is not enough, ask for the exact words and the time.",
                   "Приведи дословно, что спросили у меня в 14:36, и кто спрашивал, если это понятно из реплик.",
                   "Quote exactly what I was asked at 14:36, and who asked, if the lines make that clear.")
        + followup("next-return", "Как вернуться в разговор", "How to rejoin the conversation",
                   "Чат подскажет вашу собственную реплику: решаете вы, говорить её или нет.",
                   "The chat suggests a line for your own side: you decide whether to say it.",
                   "Что мне уточнить вслух, чтобы вернуться в тему, если я не готов отвечать на вопрос про поддержку? Предложи пару коротких фраз.",
                   "What can I say to rejoin the topic if I am not ready to answer the support question? Suggest a couple of short phrases.")
        + followup("next-after", "Резюме всего звонка", "A summary of the whole call",
                   "После звонка тот же чат соберёт итоги целиком; чат помнит три последних звонка.",
                   "After the call the same chat builds the full recap; it keeps the last three calls.",
                   "@Heardly сделай резюме всего звонка: решения, задачи с ответственными и сроками, открытые вопросы.",
                   "@Heardly summarise the whole call: decisions, action items with owners and dates, open questions.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-delay", "Последняя фраза появится не сразу", "The last sentence does not show up instantly",
             "Heardly добавляет реплику, когда человек договорил, поэтому есть задержка в несколько секунд. Если спрашиваете «что только что сказали», подождите пару секунд или переспросите.",
             "Heardly adds a line when the speaker finishes it, so there is a delay of a few seconds. If you ask “what was just said”, wait a moment or ask again."),
            ("tip-names", "Имён участников Heardly не знает", "Heardly does not know participants’ names",
             "Реплики подписаны «Я» и «Компьютер» по источнику звука; голоса Heardly не различает. Чат узнаёт Андрея и Марину только по обращениям в разговоре.",
             "Lines are labelled “Me” and “Computer” by sound source; Heardly does not tell voices apart. The chat only learns who Andrew and Marina are from how people address each other."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             "Звук не покидает Mac. Пока включён «Живой звонок в чатах», текст звонка (не звук) каждые 1–2 секунды уходит на сервер-посредник Heardly и в подключённый чат. Для чувствительных звонков выключите переключатель. Heardly никого не уведомляет о записи, поэтому предупредите участников. Подробнее — <a href=\"../docs/mcp-copilot.html#privacy\">о приватности</a>.",
             "Audio never leaves your Mac. While “Live call in chats” is on, the call text (not the audio) goes to the Heardly relay and the connected chat every 1–2 seconds. Turn the switch off for sensitive calls. Heardly does not notify anyone about the recording, so tell the participants. Details are in <a href=\"../docs/mcp-copilot.html#privacy\">the privacy section</a>."),
        ])
    ),
}

# ───────────────────────────────────────────── foreign-language-call
PAGES["foreign-language-call"] = {
    "title_ru": "Звонок на иностранном языке: понять, перевести, ответить",
    "title_en": "A call in another language: follow it, translate it, reply",
    "lede_ru": "Heardly записывает звонок на языке оригинала, а чат переведёт последние минуты, объяснит термины и подготовит вашу реплику.",
    "lede_en": "Heardly records the call in its original language, and the chat translates the last minutes, explains terms and drafts your reply.",
    "cat": "meetings", "tools": ["live", "chat"], "minutes": 7, "plan": "pro",
    "cover": "foreign-language-call-cover", "thumb": "foreign-language-call-thumb",
    "related": ["catch-up-live", "meeting-summary", "lecture-notes"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и звонок на одном из 17 языков из списка: русский, английский, украинский, немецкий, французский, испанский, итальянский, португальский, китайский, японский, корейский, арабский, турецкий, польский, нидерландский, шведский, хинди.",
             "Heardly on your Mac and a call in one of the 17 languages in the list: Russian, English, Ukrainian, German, French, Spanish, Italian, Portuguese, Chinese, Japanese, Korean, Arabic, Turkish, Polish, Dutch, Swedish, Hindi.", "req"),
            ("Любой ИИ-чат. Без Pro расшифровку можно скопировать из окна живой расшифровки и вставить в чат самим.",
             "Any AI chat. Without Pro you can copy the transcript from the live window and paste it into a chat yourself.", "req"),
            ("Heardly, подключённый к Claude или ChatGPT, и включённый «Живой звонок в чатах»: чат читает звонок сам, копировать не нужно. Подключение — по <a href=\"../docs/mcp.html\">инструкции</a>.",
             "Heardly connected to Claude or ChatGPT with “Live call in chats” on: the chat reads the call itself, no copying. You connect following <a href=\"../docs/mcp.html\">the guide</a>.", "pro"),
        ])

        + h2("lang", "1. Проверьте язык распознавания", "1. Check the recognition language")
        + p("Heardly записывает речь на том языке, на котором её произносят, и ничего не переводит. Язык каждой фразы модель определяет сама. Строка «Язык распознавания» влияет на очистку слов-паразитов и на проверку орфографии, поэтому её стоит выставить на язык звонка. Подробнее — на странице <a href=\"../docs/model.html\">«Модель и языки»</a>.",
            "Heardly writes down speech in the language it is spoken in and translates nothing. The model detects the language of each phrase itself. The “Recognition language” row only drives the filler-word cleanup and the spell check, so set it to the language of the call. More on <a href=\"../docs/model.html\">Model and languages</a>.")
        + steps([
            ("Откройте «Настройки» → «Основные»", "Open Settings → General",
             p("Найдите строку «Язык распознавания» и нажмите «Изменить».",
               "Find the “Recognition language” row and press “Change”.")
             + real("settings-general", "Настройки → Основные: строка «Язык распознавания» с кнопкой «Изменить»",
                    "Settings → General: the “Recognition language” row with the “Change” button")),
            ("Выберите язык звонка", "Pick the language of the call",
             p("В окне «Язык распознавания» нажмите на нужный язык: выбранный обведён. Для звонка по-английски это «Английский», для звонка по-немецки это «Немецкий». Нажмите «Готово». Переключатель «Автоопределение» справа сверху лучше выключить: тогда очистка идёт по выбранному языку.",
               "In the “Recognition language” sheet click the language you will hear: the chosen one is outlined. For a call in English that is “English”, for a call in German it is “German”. Press “Done”. Switch “Auto-detect” at the top right off, so the cleanup follows the language you picked.")
             + real("language-sheet", "Окно «Язык распознавания»: список языков, выбранный язык обведён, кнопка «Готово»",
                    "The “Recognition language” sheet: the language list, the chosen language outlined, the “Done” button", size="mid")),
        ])
        + note("warn", "Один язык на запись", "One language per recording",
               "Выбранный язык один на всю запись. Если на звонке говорят на двух языках, выберите тот, на котором говорят чаще, и перечитайте текст: в живой записи Heardly определяет язык разговора по первым словам и может пропустить короткие реплики на втором языке.",
               "The language is set once for the whole recording. If two languages are spoken on the call, pick the one used more and reread the text: in a live recording Heardly works out the call’s language from the first words and may skip short lines in the other language.")

        + h2("call", "2. Запишите звонок и позовите чат", "2. Record the call and call the chat")
        + steps([
            ("Начните запись как обычно", "Start recording as usual",
             p("«Микрофон» и «Звук приложений» включены, затем «Режим реального времени». Реплики собеседника придут в окно с подписью «Компьютер», ваши с подписью «Я».",
               "“Microphone” and “App Audio” on, then “Real-time mode”. Your counterpart’s lines arrive in the window labelled “Computer”, yours labelled “Me”.")
             + real("live-window", "Окно живой расшифровки: реплики с временем и подписями",
                    "The live window: lines with a time and source labels")),
            ("Напишите @Heardly в чате", "Type @Heardly in the chat",
             p("В карточке Heardly Live реплики появляются на языке звонка, то есть так, как их произнесли. Переводит их уже чат, когда вы попросите.",
               "In the Heardly Live card the lines appear in the call’s language, exactly as spoken. The chat translates them when you ask.")
             + fig("foreign-language-call-card", "Чат с @Heardly: карточка Heardly Live с репликами на языке звонка",
                   "A chat with @Heardly: the Heardly Live card with lines in the call’s language")),
        ])

        + h2("ask", "3. Попросите перевод, объяснение и черновик ответа", "3. Ask for a translation, an explanation and a draft reply")
        + prompt(
            "@Heardly переведи последние три минуты звонка на русский с временем реплик. Деловые термины и аббревиатуры (SOW, net 30, go-live) объясни одной строкой, как они здесь употреблены.",
            "@Heardly translate the last three minutes of the call into English with the times of the lines. Explain any business terms (Rahmenvertrag, Abnahme) in one line each, as they are used here.")
        + prompt(
            "Помоги ответить на последний вопрос собеседника. Напиши короткую фразу на английском, которую я скажу или напишу в чат звонка, и русский перевод под ней. Контакт: Олег, техлид, подтвержу после звонка.",
            "Help me answer the other person’s last question. Write a short sentence in German that I can say or type into the call chat, with an English translation below it. The contact is Oleg, tech lead; I will confirm after the call.")
        + p("Результат вы проверяете сами: чата хватит, чтобы следить за разговором, но интонацию он не слышал, а в расшифровке бывают ошибки на редких именах и терминах.",
            "You check the result yourself: the chat translates well enough to follow along, but it did not hear the tone, and the transcript can have errors on rare names and terms.")

        + h2("result", "4. Что получится", "4. What you get")
        + p("Пример: звонок с поставщиком по-английски, вы читаете перевод по-русски.",
            "An example: a call with a supplier in German, and you read the translation in English.")
        + result(
            "<p>Перевод последних трёх минут (11:08–11:10):</p>"
            "<ul><li>Начнём подключение 3-го, как только будет подписан SOW (приложение к договору с описанием работ) <span class=\"tc\">11:08</span></li>"
            "<li>Счёт оплачивается в течение 30 дней после получения (net 30); первый выставят в день запуска <span class=\"tc\">11:09</span></li>"
            "<li>Просит назвать технического контакта с вашей стороны. Ответа пока не было <span class=\"tc\">11:10</span></li></ul>"
            "<h4>Ваш ответ</h4><p>«Our technical contact is Oleg, our tech lead. I will confirm his email right after the call.» <span class=\"muted\">(Наш технический контакт — Олег, техлид. Подтвержу его почту сразу после звонка.)</span></p>",
            "<p>Translation of the last three minutes (10:08–10:10):</p>"
            "<ul><li>We can start setup on the 3rd, once the framework agreement is signed <span class=\"tc\">10:08</span></li>"
            "<li>The invoice is due 30 days after receipt; the first one is issued at go-live <span class=\"tc\">10:09</span></li>"
            "<li>He asks who your technical contact is. Not answered yet <span class=\"tc\">10:10</span></li></ul>"
            "<p><b>Rahmenvertrag</b> is a framework agreement: a master contract whose terms later orders fall under.</p>"
            "<h4>Your reply</h4><p>“Unser technischer Ansprechpartner ist Oleg, unser Tech-Lead. Ich bestätige seine E-Mail direkt nach dem Gespräch.” <span class=\"muted\">(Our technical contact is Oleg, our tech lead. I will confirm his email right after the call.)</span></p>")

        + h2("next", "5. Что спросить дальше", "5. Follow-up prompts")
        + followup("next-terms", "Словарь звонка", "A glossary of the call",
                   "Когда звонок закончился, соберите термины в короткую шпаргалку для следующего разговора.",
                   "After the call, collect the terms into a short cheat sheet for the next conversation.",
                   "@Heardly выпиши из звонка все термины и аббревиатуры, которые мне стоит знать: оригинал, перевод, одна строка пояснения.",
                   "@Heardly list every term and abbreviation from the call that I should know: original, translation, one line of explanation.")
        + followup("next-recap", "Итоги на вашем языке", "A recap in your language",
                   "Чат прочитает звонок на оригинале и напишет итоги на вашем языке.",
                   "The chat reads the call in the original and writes the recap in your language.",
                   "Сделай резюме звонка на русском: что решили, что от меня ждут и к какому сроку. Цитаты оставь на языке оригинала.",
                   "Summarise the call in English: what was decided, what is expected from me and by when. Keep the quotes in the original language.")
        + followup("next-mail", "Письмо на языке собеседника", "An email in the other person’s language",
                   "Подготовьте письмо с подтверждениями, а перед отправкой прочитайте его: ответственность за текст на вас.",
                   "Draft the email with confirmations, and read it before you send: the text is your responsibility.",
                   "Напиши короткое письмо на английском с подтверждением даты старта 3-го и контакта Олега. Тон вежливый, деловой.",
                   "Write a short email in German confirming the 3rd as the start date and Oleg as the contact. Polite, businesslike tone.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-honest", "Что делает Heardly, а что чат", "What Heardly does and what the chat does",
             "Heardly записывает речь на языке оригинала. Перевод, объяснения и черновики делает чат, поэтому качество перевода определяет он. Ответственные формулировки (цены, сроки, договорённости) сверяйте с оригиналом: у реплик есть время, найти фразу легко.",
             "Heardly writes the speech down in the original language. Translation, explanations and drafts come from the chat, so the chat decides how good the translation is. Check anything that carries weight (prices, dates, agreements) against the original: lines have times, so the phrase is easy to find."),
            ("tip-accent", "Акцент и шум", "Accents and noise",
             "Сильный акцент, плохая связь и перебивания снижают качество распознавания. Если чат переводит странную фразу, посмотрите оригинал в окне живой расшифровки.",
             "Strong accents, a bad connection and people talking over each other lower recognition quality. If the chat translates a strange sentence, look at the original in the live window."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             "Звук не покидает Mac, распознавание локальное. Текст звонка (не звук) уходит на сервер-посредник Heardly и в подключённый чат, пока включён «Живой звонок в чатах»; вставленный вручную текст уходит в тот чат, куда вы его вставили. Предупредите участников, что идёт запись: Heardly никого не уведомляет. Подробнее — <a href=\"../docs/mcp-copilot.html#privacy\">о приватности</a>.",
             "Audio never leaves your Mac; recognition is local. The call text (not the audio) goes to the Heardly relay and the connected chat while “Live call in chats” is on; text you paste goes to the chat you paste it into. Tell participants the call is recorded: Heardly does not notify anyone. Details are in <a href=\"../docs/mcp-copilot.html#privacy\">the privacy section</a>."),
        ])
    ),
}

# ───────────────────────────────────────────── meeting-memory
PAGES["meeting-memory"] = {
    "title_ru": "Память по всем встречам: что мы решили месяц назад",
    "title_en": "Meeting memory: what did we decide a month ago",
    "lede_ru": "Найдите решение по старой встрече поиском в Истории Heardly, а если нужен вывод по десяткам встреч, попросите агента прочитать папку с расшифровками: он ответит с датами и цитатами.",
    "lede_en": "Find a decision from an old meeting with Heardly History search, and when you need an answer across dozens of meetings, let an agent read the transcripts folder: it replies with dates and quotes.",
    "cat": "meetings", "tools": ["claude-code", "offline"], "minutes": 10, "plan": "mixed",
    "cover": "meeting-memory-cover", "thumb": "meeting-memory-thumb",
    "related": ["meeting-summary", "research-synthesis", "private-conversations"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly с записанными звонками. Поиск по Истории работает бесплатно и без интернета.",
             "Heardly with recorded calls. History search is free and works offline.", "req"),
            ("Для второго пути: агент, который читает файлы, например Claude Code, Codex или настольный агент. Подойдёт любой, у кого есть доступ к папке.",
             "For the second path: an agent that reads files, such as Claude Code, Codex or a desktop agent. Anything that can access a folder will do.", "opt"),
            ("Heardly Pro нужен только для чата через MCP, но он помнит лишь три последних звонка, поэтому для долгой памяти он не подходит.",
             "Heardly Pro is only needed for chat over MCP, which keeps just the last three calls, so it does not serve as long-term memory.", "pro"),
        ])

        + h2("search", "1. Быстрый путь: поиск по Истории", "1. The quick path: History search")
        + p("Если помните слово или фразу, хватит поиска в самом Heardly. Он ищет по названиям и по тексту расшифровок, и всё остаётся на вашем Mac. Все слова из запроса должны встретиться в записи; окончания можно отрезать: «скидк» найдёт и «скидка», и «скидку».",
            "If you remember a word or phrase, search inside Heardly is enough. It looks at titles and inside the transcripts, and everything stays on your Mac. Every word of the query has to appear in the entry; a word stem works too, so “negotiat” finds “negotiation” and “negotiating”.")
        + steps([
            ("Откройте «Историю» → «Звонки и встречи»", "Open History → “Calls and meetings”",
             p("Записи сгруппированы по дням: «Сегодня», «Вчера», дальше по датам. Слева список, справа расшифровка выбранной записи.",
               "Entries are grouped by day: “Today”, “Yesterday”, then by date. The list is on the left, the selected transcript is on the right.")
             + real("history-calls", "История, «Звонки и встречи»: поле «Поиск», список записей по дням и расшифровка справа",
                    "History, “Calls and meetings”: the Search field, the day-grouped list and the transcript on the right")),
            ("Введите слово из обсуждения", "Type a word from the discussion",
             p("Например «скидка» или «бюджет». Найдутся все записи, где оно прозвучало, даже если в названии его нет. Откройте запись и найдите нужное место по времени реплики.",
               "For example “discount” or “budget”. Every entry where it was said turns up, even if it is not in the title. Open the entry and find the spot by the line’s time.")),
            ("Скопируйте нужный кусок", "Copy the part you need",
             p("Кнопка «Копировать» забирает текст записи, и вы можете вставить его в любой чат. Так работает и бесплатный тариф.",
               "The “Copy” button takes the entry’s text so you can paste it into any chat. This works on the free plan too.")),
        ])
        + p("Поиск отвечает на вопрос «где мы это обсуждали». Если нужно собрать картину по нескольким встречам («как менялось решение»), лучше подходит второй путь.",
            "Search answers “where did we discuss this”. If you need a picture across several meetings (“how did the decision change”), the second path fits better.")

        + h2("agent", "2. Агент над папкой: ответ с датами и цитатами", "2. An agent over the folder: an answer with dates and quotes")
        + p("Каждая запись Heardly — обычный <code>.txt</code> в папке <code>~/Documents/Heardly</code> (путь виден в «Настройках» → «Записи»). Любой агент, который умеет читать файлы, может искать по ним сам. Строки выглядят так: <code>[00:04] [Я] Коллеги, собрались…</code>, <code>[00:12] [Компьютер] …</code>.",
            "Every Heardly entry is a plain <code>.txt</code> in <code>~/Documents/Heardly</code> (the path is shown in Settings → Recordings). Any agent that can read files can search them on its own. Lines look like this: <code>[00:04] [Me] Right, we’re here about…</code>, <code>[00:12] [Computer] …</code>.")
        + steps([
            ("Убедитесь, что файлы на месте", "Make sure the files are there",
             p("Откройте «Настройки» → «Записи» → «Открыть в Finder». Имя файла — название записи, дата изменения обычно показывает, когда запись сделана. Если хотите, чтобы дата была в названии, переименуйте файлы в Finder, например «2026-11-12 Планёрка по продажам». Heardly следит за папкой, и новое имя должно появиться в Истории.",
               "Open Settings → Recordings → “Open in Finder”. The file name is the entry’s title, and the modified date usually shows when it was recorded. If you want the date in the name, rename the files in Finder, for example “2026-11-12 Sales weekly”. Heardly watches the folder, so the new name should show up in History.")
             + fig("meeting-memory-files", "Папка расшифровок в Finder: файлы .txt с названиями встреч и датой изменения",
                   "The transcripts folder in Finder: .txt files named after the meetings, with a modified date")),
            ("Запустите агента в этой папке", "Start the agent in that folder",
             p("В Терминале перейдите в папку и запустите агента. Claude Code спросит, доверять ли папке, и работает с файлами этой папки.",
               "In Terminal go to the folder and start the agent. Claude Code asks whether you trust the folder, and works with the files in that folder.")
             + prompt("cd ~/Documents/Heardly && claude", "cd ~/Documents/Heardly && claude", "Команда", "Command")),
            ("Задайте вопрос", "Ask the question",
             p("Назовите тему, попросите даты и цитаты и разрешите ответ «не нашёл». Агент сам найдёт нужные файлы и прочитает их.",
               "Name the topic, ask for dates and quotes, and allow the answer “not found”. The agent finds the right files and reads them.")
             + prompt(
                "В этой папке расшифровки моих встреч. Строки вида [время] [Я или Компьютер] текст. Что мы решили про скидку для клиента «Север» и когда? Покажи, как менялась позиция от встречи к встрече: дата (из даты изменения файла), название файла, таймкод и дословная цитата. Если решения не было, так и скажи. Ничего не домысливай.",
                "This folder holds transcripts of my meetings. Lines look like [time] [Me or Computer] text. What did we decide about the Northwind discount, and when? Show how the position changed from meeting to meeting: date (from the file’s modified date), file name, timecode and an exact quote. If there was no decision, say so. Do not guess.")
             + fig("meeting-memory-term", "Терминал: Claude Code запущен в папке Heardly, ищет слово в .txt и читает три файла",
                   "Terminal: Claude Code started in the Heardly folder, searching the .txt files and reading three files")),
        ])

        + h2("result", "3. Что получится", "3. What you get")
        + p("Пример по трём встречам за месяц:", "An example from three meetings over a month:")
        + result(
            "<h4>Скидка для «Севера»</h4>"
            "<ul><li><b>12 нояб.</b>, «Планёрка по продажам» <span class=\"tc\">08:41</span> — решили: 10%, только при оплате за год. «Ладно, десять процентов, но только если платят сразу за год.»</li>"
            "<li><b>4 нояб.</b>, «Синк по ценам» <span class=\"tc\">19:05</span> — Олег предлагал 15%, Марина была против. «Если одному дадим пятнадцать, все начнут просить пятнадцать.»</li>"
            "<li><b>29 окт.</b>, «Созвон с клиентом «Север»» <span class=\"tc\">22:10</span> — клиент попросил 20% за контракт на два года. «Нам хотелось бы двадцать процентов, мы подписываем на два года.»</li></ul>"
            "<p>Итог: действует решение от 12 ноября. Ответа клиенту в этих записях нет.</p>",
            "<h4>The Northwind discount</h4>"
            "<ul><li><b>12 Nov</b>, “Sales weekly” <span class=\"tc\">08:41</span> — decided: 10%, only for annual payment. “Fine, ten percent, but only if they pay for the year upfront.”</li>"
            "<li><b>4 Nov</b>, “Pricing sync” <span class=\"tc\">19:05</span> — Oleg wanted 15%, Marina was against. “If we give fifteen to one client, everyone will ask for fifteen.”</li>"
            "<li><b>29 Oct</b>, “Customer call — Northwind” <span class=\"tc\">22:10</span> — the client asked for 20% for a two-year term. “We would like twenty percent, we are signing for two years.”</li></ul>"
            "<p>Result: the 12 November decision stands. There is no reply to the client in these recordings.</p>",
            "Что ответил агент", "What the agent replied")

        + h2("next", "4. Что спросить дальше", "4. Follow-up prompts")
        + followup("next-brief", "Бриф перед повторным созвоном", "A brief before a repeat call",
                   "Через час разговор с тем же клиентом: агент соберёт всё, что вы обсуждали раньше.",
                   "In an hour you talk to the same client again: the agent gathers everything discussed before.",
                   "Через час созвон с клиентом «Север». Собери бриф по всем записям, где о нём говорили: что мы обещали, что осталось открытым, что клиент просил и какие вопросы мне стоит задать. К каждому пункту дата и файл.",
                   "I have a call with Northwind in an hour. Build a brief from every recording that mentions them: what we promised, what is still open, what the client asked for, and what I should ask. Add a date and a file name to every item.")
        + followup("next-promises", "Мои невыполненные обещания", "My open promises",
                   "Реплики с подписью «Я» — ваши, так что агент найдёт, что вы обещали.",
                   "Lines labelled “Me” are yours, so the agent can find what you promised.",
                   "Найди в записях за последний месяц фразы с подписью [Я], где я обещал что-то сделать. Для каждой: дата, цитата и есть ли в более поздних встречах подтверждение, что это сделано.",
                   "Find in the last month’s recordings the lines labelled [Me] where I promised to do something. For each: the date, the quote, and whether a later meeting confirms it was done.")
        + followup("next-change", "Что изменилось с прошлого раза", "What changed since last time",
                   "Сравнение двух встреч об одном и том же.",
                   "Compare two meetings about the same thing.",
                   "Сравни, что говорили о запуске на встречах 4 ноября и 12 ноября. Что изменилось, что осталось прежним? Только по тексту записей.",
                   "Compare what was said about the launch in the 4 November and 12 November meetings. What changed, and what stayed the same? Only from the recordings.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-relay", "Чат через MCP помнит три звонка", "The MCP chat keeps three calls",
             "Подключённый к Heardly чат видит только три последних звонка. Для памяти на месяцы нужна папка: агент над папкой не ограничен этой цифрой.",
             "A chat connected to Heardly sees only the last three calls. For months of memory you need the folder: an agent over the folder is not limited to that number."),
            ("tip-privacy", "Что уходит агенту", "What the agent receives",
             "Файлы, которые читает агент, отправляются его провайдеру: Claude Code передаёт текст в Anthropic, другие агенты — своему сервису. Звук не покидает Mac, но тексты встреч уходят. Запускайте агента в папке только с теми записями, которые готовы показать, и держите чувствительные встречи вне этой папки.",
             "The files an agent reads go to its provider: Claude Code sends the text to Anthropic, other agents to their own service. Audio never leaves your Mac, but the meeting text does. Start the agent only in a folder with recordings you are ready to share, and keep sensitive meetings out of it."),
            ("tip-dates", "Проверяйте даты и цитаты", "Check dates and quotes",
             "Дата изменения файла может сдвинуться, если папку копировали или переносили. Если дата важна, поставьте её в название файла. Цитату всегда можно проверить по имени файла и таймкоду.",
             "A file’s modified date can shift if the folder was copied or moved. If the date matters, put it in the file name. A quote can always be checked by file name and timecode."),
            ("tip-names", "Без имён по голосу", "No names by voice",
             "Подпись «Я» или «Компьютер» зависит от источника звука, голоса Heardly не различает. Агент поймёт, что Олег предлагал 15%, только если это слышно из разговора. Когда ведёте встречу, называйте имена вслух.",
             "Heardly labels a line “Me” or “Computer” by sound source; it does not tell voices apart. The agent knows that Oleg proposed 15% only if that is clear from the conversation. When you run a meeting, say names out loud."),
        ])
    ),
}
