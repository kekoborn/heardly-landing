# -*- coding: utf-8 -*-
"""Use cases, group C — product and hiring. Facts: see SPEC.md (facts sheet)."""
from ucparts import *

PAGES = {}

PRIV_RU = ('Звук не покидает Mac: распознавание идёт локально. Пока включён «Живой звонок в чатах», <b>текст</b> звонка (не звук) каждые 1–2 секунды уходит на сервер-посредник Heardly и в подключённый чат. '
           'Для чувствительных разговоров выключите переключатель в «Настройки → Система». Подробнее — в разделе <a href="../docs/mcp-copilot.html#privacy">о приватности</a>.')
PRIV_EN = ('Audio never leaves your Mac: recognition is local. While “Live call in chats” is on, the call <b>text</b> (not audio) goes to the Heardly relay and to the connected chat every 1–2 seconds. '
           'For sensitive conversations, turn the switch off in Settings → System. Details are in <a href="../docs/mcp-copilot.html#privacy">the privacy section</a>.')

# ───────────────────────────────────────────── custdev-interview
PAGES["custdev-interview"] = {
    "title_ru": "Подсказки на кастдев-интервью и разбор сразу после",
    "title_en": "Hints during a customer interview and a debrief right after",
    "lede_ru": "Пока вы разговариваете с респондентом, помощник custdev подсказывает следующий вопрос и следит, что вы не пропустили. После звонка чат собирает боли с цитатами и отмечает, что с вашими гипотезами.",
    "lede_en": "While you talk to a respondent, the custdev assistant suggests the next question and tracks what you have not asked yet. After the call a chat collects the pains with quotes and marks where each of your hypotheses stands.",
    "cat": "product", "tools": ["live", "chat"], "minutes": 12, "plan": "pro",
    "cover": "custdev-interview-cover", "thumb": "custdev-interview-thumb",
    "related": ["research-synthesis", "own-call-script", "sales-copilot"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и интервью по звонку: Zoom, Meet, Telegram — любое приложение, где слышно собеседника.",
             "Heardly on your Mac and an interview held on a call: Zoom, Meet, Telegram — any app where you can hear the other person.", "req"),
            ("Согласие респондента на запись. Heardly не подключается к звонку, и участник не видит, что вы записываете.",
             "The respondent’s consent to be recorded. Heardly does not join the call, so the participant cannot see you are recording.", "req"),
            ("Heardly, подключённый к Claude Code, Claude или ChatGPT (раз и навсегда) и включённый «Живой звонок в чатах».",
             "Heardly connected to Claude Code, Claude or ChatGPT (once) and “Live call in chats” turned on.", "pro"),
            ("Список гипотез, которые вы проверяете: две-четыре строки, хватит.",
             "A list of the hypotheses you are testing: two to four lines are enough.", "opt"),
        ])

        + h2("prepare", "1. Подготовьтесь к интервью", "1. Get ready for the interview")
        + steps([
            ("Подключите Heardly к чату один раз", "Connect Heardly to a chat once",
             p('В Heardly откройте «Настройки → Система» и включите «Живой звонок в чатах». Затем добавьте Heardly в Claude Code, Claude или ChatGPT по инструкции: <a href="../docs/mcp.html">как подключить</a>. Дальше это работает в любом чате этого приложения.',
               'In Heardly open Settings → System and turn on “Live call in chats”. Then add Heardly to Claude Code, Claude or ChatGPT following <a href="../docs/mcp.html">the connection guide</a>. After that it works in any chat of that app.')
             + real("mcp-settings", "Настройки Heardly, раздел «Система»: переключатель «Живой звонок в чатах»",
                    "Heardly settings, the System section: the “Live call in chats” switch")),
            ("Предупредите респондента", "Tell the respondent",
             p("Скажите в начале: «Я записываю разговор, чтобы не отвлекаться на заметки. Расшифровка нужна только для исследования». Если человек против, не записывайте.",
               "Say it at the start: “I am recording this so I don’t have to take notes. The transcript is only for research.” If the person objects, do not record.")),
            ("Начните запись", "Start recording",
             p("Оставьте включёнными «Микрофон» и «Звук приложений» и нажмите «Режим реального времени». Респондент будет в строках «Компьютер», вы — в строках «Я».",
               "Keep “Microphone” and “App Audio” on and press “Real-time mode”. The respondent shows up on the “Computer” lines, you on the “Me” lines.")
             + real("menubar-popup", "Попап Heardly: переключатели «Микрофон» и «Звук приложений» и кнопка «Режим реального времени»",
                    "The Heardly panel: the Microphone and App Audio switches and the Real-time mode button", size="narrow")),
        ])

        + h2("assistant", "2. Запустите помощника custdev", "2. Start the custdev assistant")
        + p("Помощник custdev встроен в Heardly. Он читает расшифровку по ходу звонка и подсказывает, что спросить дальше. Говорить за вас он не будет: подсказки появляются в карточке Heardly в чате, а задавать их или нет, решаете вы. Если карточки нет (например, в терминале), помощник пишет подсказку в чат теми же двумя строками.",
            "The custdev assistant is built into Heardly. It reads the transcript as the call goes and suggests what to ask next. It does not talk for you: hints appear in the Heardly card in the chat, and you decide whether to ask them. Where there is no card (a terminal, for example), the assistant writes the hint into the chat as the same two lines.")
        + steps([
            ("Запустите его в своём клиенте", "Start it in your client",
             p("В Claude Code введите команду и, если хотите, допишите после неё, о чём интервью и чего вы добиваетесь. В claude.ai и Claude Desktop — меню «+» → Heardly → custdev. В ChatGPT напишите фразу из запроса ниже.",
               "In Claude Code type the command and, if you like, add what the interview is about and what you want to learn. In claude.ai and Claude Desktop use the “+” menu → Heardly → custdev. In ChatGPT write the phrase from the prompt below.")
             + fig("custdev-interview-start", "Claude Code: команда /mcp__heardly__custdev с описанием интервью",
                   "Claude Code: the /mcp__heardly__custdev command with a description of the interview")),
        ])
        + prompt("/mcp__heardly__custdev Интервью с владелицей небольшого агентства о недельной отчётности. Цель: понять, как отчёт собирают сейчас и что в нём самое дорогое.",
                 "/mcp__heardly__custdev An interview with the owner of a small agency about weekly reporting. Goal: learn how the report is built today and what is the most expensive part of it.",
                 "Запрос для Claude Code", "Prompt for Claude Code")
        + prompt("запусти помощника на звонке, custdev. Интервью про недельную отчётность в небольших агентствах.",
                 "start the call assistant, custdev. An interview about weekly reporting at small agencies.",
                 "Запрос для ChatGPT", "Prompt for ChatGPT")
        + note("warn", "Проверено только в Claude Code", "Verified in Claude Code only",
               "Из способов запуска на живом сервере проверен только Claude Code. В других клиентах следуйте их справке: меню и названия могут отличаться.",
               "Of the ways to start the assistant, only Claude Code was verified on the live server. In other clients follow their help: menus and names may differ.")

        + h2("during", "3. Ведите интервью, глядя на карточку", "3. Run the interview and glance at the card")
        + p("Подсказка — две строки. В первой таймкод реплики респондента и вопрос, который можно сразу произнести. Во второй этап скрипта и зачем он нужен. Вот как это выглядит после ответа про отчёт:",
            "A hint is two lines. The first has the timecode of the respondent’s line and a question you can say out loud right away. The second has the script stage and why it matters. This is what it looks like after an answer about the report:")
        + fig("custdev-interview-card", "Карточка Heardly Live в чате: реплики звонка и подсказка «Что вы сделали, когда цифры не сошлись?»",
              "The Heardly Live card in a chat: call lines and the hint “What did you do when the numbers didn’t match?”")
        + p("Что делает встроенный сценарий. Идёт по шести темам: контекст, последний случай, текущее решение, боль и цена, критерии выбора, закрытие. Задаёт открытые вопросы о прошлом поведении («расскажите про последний раз»); вопросов о будущем («стали бы вы пользоваться») не предлагает. На общие слова просит пример и цифры, своё решение не предлагает. Если ответ уже получен или вопрос уже задавали, молчит.",
            "What the built-in script does. It goes through six topics: context, last time, current solution, pain and cost, choice criteria, closing. It suggests open questions about past behaviour (“tell me about the last time”) and none about the future (“would you use it”). On vague words it asks for an example and numbers, and it never offers your own solution. If the answer is already there or the question was already asked, it stays silent.")
        + p("Подсказки приходят с задержкой в несколько секунд: текст доходит до чата раз в 1–2 секунды, а помощник молчит, пока респондент не закончил мысль. Смотрите на карточку в паузах. Слушать респондента вам всё равно самим.",
            "Hints arrive a few seconds late: the text reaches the chat every 1–2 seconds, and the assistant stays quiet until the respondent has finished the thought. Look at the card in the pauses. Listening is still your job.")

        + h2("stop", "4. Остановите запись и посмотрите, что не закрыто", "4. Stop the recording and see what is left open")
        + p("Нажмите «Стоп» в Heardly. Когда запись закончилась, помощник выводит короткий итог: что из сценария не закрыто. Это ваш список для второй встречи.",
            "Press Stop in Heardly. When the recording has ended, the assistant prints a short list of what from the script was not closed. That is your list for a second meeting.")
        + fig("custdev-interview-end", "Чат после остановки записи: список «По скрипту не закрыто» из трёх пунктов",
              "The chat after the recording stops: a three-item list “Not closed from the script”")

        + h2("debrief", "5. Разберите интервью", "5. Debrief the interview")
        + p("Пока разговор свежий, попросите чат собрать разбор по тексту звонка. Подставьте свои гипотезы: чат отметит, что подтвердилось, что нет, а по чему данных не было. В ChatGPT и Claude запрос начинают с @Heardly; в Claude Code @ не нужен, просто напишите «разбери последний звонок Heardly как кастдев-интервью».",
            "While the conversation is fresh, ask the chat for a debrief from the call text. Put in your own hypotheses: the chat marks what held up, what did not, and what had no data. In ChatGPT and Claude start the prompt with @Heardly; in Claude Code you do not need the @, just write “debrief the last Heardly call as a customer-development interview”.")
        + prompt(
            "@Heardly разбери последний звонок как кастдев-интервью.\n"
            "1. Боли респондента: по каждой одна строка, цитата дословно и таймкод.\n"
            "2. Что человек делал в прошлом, а что только говорит, что сделал бы. Разделяй.\n"
            "3. Мои гипотезы: подтверждена, опровергнута или нет данных. К каждой цитата и таймкод.\n"
            "   — Время уходит на сбор данных.\n"
            "   — Готовы платить за готовый шаблон отчёта.\n"
            "   — Решение принимает владелец.\n"
            "4. О чём я не спросил.\n"
            "Цитаты и таймкоды бери только из расшифровки. Если ответа нет, так и пиши.",
            "@Heardly debrief the last call as a customer-development interview.\n"
            "1. The respondent’s pains: one line each, the quote verbatim and a timecode.\n"
            "2. What the person did in the past versus what they only say they would do. Keep them apart.\n"
            "3. My hypotheses: confirmed, refuted or no data. A quote and a timecode for each.\n"
            "   — Time goes into collecting data.\n"
            "   — They would pay for a ready-made report template.\n"
            "   — The owner makes the decision.\n"
            "4. What I did not ask about.\n"
            "Take quotes and timecodes only from the transcript. If there is no answer, say so.")

        + h2("result", "6. Что получится", "6. What you get")
        + p("Пример по интервью на 25 минут (люди и компания вымышлены):", "An example from a 25-minute interview (people and company are fictional):")
        + result(
            "<h4>Боли</h4><ul>"
            "<li>Недельный отчёт собирает вручную из трёх таблиц, около двух часов: <q>Сводила три таблицы вручную, часа два</q> <span class=\"tc\">04:09</span></li>"
            "<li>Цифры не сходятся, проверяет всё дважды <span class=\"tc\">06:48</span></li>"
            "<li>Пробовала автоматическую выгрузку и бросила: слишком сложно настраивать <span class=\"tc\">09:15</span></li></ul>"
            "<h4>Делала и говорит</h4><ul><li>Делала: сводила таблицы, пробовала выгрузку.</li><li>Говорит, но не делала: «было бы здорово, если бы отчёт собирался сам».</li></ul>"
            "<h4>Гипотезы</h4><table><tr><th>Гипотеза</th><th>Статус</th><th>Основание</th></tr>"
            "<tr><td>Время уходит на сбор данных</td><td>Подтверждена</td><td><span class=\"tc\">04:09</span> <span class=\"tc\">11:02</span></td></tr>"
            "<tr><td>Платят за готовый шаблон</td><td>Опровергнута</td><td>Шаблон есть, проблема в данных <span class=\"tc\">14:20</span></td></tr>"
            "<tr><td>Решает владелец</td><td>Нет данных</td><td>Не спросили</td></tr></table>"
            "<h4>О чём не спросили</h4><ul><li>Сколько платит за инструменты сейчас</li><li>Что должно быть, чтобы она перешла на другое решение</li></ul>",
            "<h4>Pains</h4><ul>"
            "<li>Builds the weekly report by hand from three spreadsheets, about two hours: <q>I merged three spreadsheets by hand, about two hours</q> <span class=\"tc\">04:09</span></li>"
            "<li>The numbers never match, so she checks everything twice <span class=\"tc\">06:48</span></li>"
            "<li>Tried an automatic export and dropped it: too hard to set up <span class=\"tc\">09:15</span></li></ul>"
            "<h4>Did versus says</h4><ul><li>Did: merged the spreadsheets, tried the export.</li><li>Says but has not done: “it would be great if the report built itself”.</li></ul>"
            "<h4>Hypotheses</h4><table><tr><th>Hypothesis</th><th>Status</th><th>Evidence</th></tr>"
            "<tr><td>Time goes into collecting data</td><td>Confirmed</td><td><span class=\"tc\">04:09</span> <span class=\"tc\">11:02</span></td></tr>"
            "<tr><td>They pay for a ready template</td><td>Refuted</td><td>She has a template, the problem is the data <span class=\"tc\">14:20</span></td></tr>"
            "<tr><td>The owner decides</td><td>No data</td><td>Not asked</td></tr></table>"
            "<h4>Not asked</h4><ul><li>What she pays for tools today</li><li>What would make her switch to another solution</li></ul>")

        + h2("next", "7. Что спросить дальше", "7. Follow-up prompts")
        + followup("next-second", "Вопросы для второй встречи", "Questions for a second meeting",
                   "Из пробелов и слабых мест разбора получается план повторного разговора.",
                   "The gaps and weak spots of the debrief turn into a plan for a repeat conversation.",
                   "По этому интервью составь пять вопросов для второй встречи: сначала то, что не закрыли, потом места, где ответ был общим. Только открытые вопросы о прошлом опыте.",
                   "From this interview write five questions for a second meeting: first what we did not close, then the places where the answer was general. Open questions about past experience only.")
        + followup("next-thanks", "Письмо с благодарностью", "A thank-you email",
                   "Короткое письмо респонденту, которое оставляет дверь для повторного разговора.",
                   "A short email to the respondent that leaves the door open for a repeat conversation.",
                   "Напиши респонденту короткое благодарное письмо: две конкретные вещи, которые мне помогли, и просьба о пятнадцати минутах позже. Без продажи.",
                   "Write the respondent a short thank-you email: two concrete things that helped me and a request for fifteen minutes later. No selling.")
        + followup("next-compare", "Сравнить с прошлым интервью", "Compare with the previous interview",
                   "Чат помнит три последних звонка. Для большего числа интервью смотрите <a href=\"research-synthesis.html\">сводку по папке записей</a>.",
                   "The chat keeps the last three calls. For more interviews see <a href=\"research-synthesis.html\">the synthesis over a folder of recordings</a>.",
                   "Сравни этот звонок с двумя предыдущими: какие боли повторяются, какие встретились один раз, что один респондент опровергает у другого. Цитаты с таймкодами.",
                   "Compare this call with the two before it: which pains repeat, which appeared once, what one respondent contradicts in another. Quotes with timecodes.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-notell", "Не читайте подсказки вслух", "Do not read hints out loud",
             "Подсказка напоминает, о чём спросить. Переформулируйте вопрос своими словами и слушайте ответ. Если подсказка не подходит, пропустите её.",
             "A hint is only a reminder of what to ask. Rephrase the question in your own words and listen to the answer. If a hint does not fit, skip it."),
            ("tip-names", "Heardly не знает, кто есть кто", "Heardly does not know who is who",
             "Реплики подписаны по источнику звука: вы — «Я», собеседник по звонку — «Компьютер». Голоса Heardly не различает. Если вы встречаетесь лично и говорите в один микрофон, все реплики будут «Я», и чат поймёт, кто спрашивает, только по смыслу.",
             "Lines are labelled by audio source: you are “Me”, the other person on the call is “Computer”. Heardly does not tell voices apart. If you meet in person and speak into one microphone, every line is “Me” and the chat can only tell who asks from the meaning."),
            ("tip-evidence", "Один звонок гипотезу не доказывает", "One call does not prove a hypothesis",
             "Пометка «подтверждена» значит «в этом разговоре прозвучало». Решения по продукту принимают по нескольким интервью. Цитаты и таймкоды сверяйте с записью.",
             "“Confirmed” means “it came up in this conversation”. Product decisions rest on several interviews. Check quotes and timecodes against the recording."),
            ("tip-limits", "Ход может оборваться, текст уходит в чат", "A turn can be cut off, and the text goes to the chat",
             "Клиент ограничивает длину одного хода, поэтому помощник может замолчать посреди звонка. Запустите его снова. " + PRIV_RU,
             "The client limits how long one turn may run, so the assistant can go quiet in the middle of a call. Start it again. " + PRIV_EN),
        ])
    ),
}

# ───────────────────────────────────────────── research-synthesis
PAGES["research-synthesis"] = {
    "title_ru": "Сводка по десяти интервью: боли по частоте и лучшие цитаты",
    "title_en": "A synthesis of ten interviews: pains by frequency and the best quotes",
    "lede_ru": "Расшифруйте всю папку записей одной командой в терминале, отдайте тексты Claude Code и получите таблицу болей с цитатами и таймкодами. Без терминала то же делается через экспорт из Heardly.",
    "lede_en": "Transcribe a whole folder of recordings with one terminal command, hand the texts to Claude Code and get a table of pains with quotes and timecodes. Without a terminal the same works through Heardly’s export.",
    "cat": "product", "tools": ["files", "cli", "claude-code"], "minutes": 15, "plan": "pro",
    "cover": "research-synthesis-cover", "thumb": "research-synthesis-thumb",
    "related": ["custdev-interview", "meeting-memory", "podcast-to-posts"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Папка с записями интервью: по одному файлу на респондента. Подойдёт любое аудио и видео, которое открывает macOS: m4a, mp3, wav, mp4, mov.",
             "A folder of interview recordings, one file per respondent. Any audio or video macOS opens will do: m4a, mp3, wav, mp4, mov.", "req"),
            ("Согласие респондентов на то, что запись будет расшифрована и анализироваться.",
             "Respondents’ consent that the recording will be transcribed and analysed.", "req"),
            ("Heardly Pro или пробный период: команда <code>heardly</code> устанавливается в «Настройки → Система» → «Команда в терминале» → «Установить».",
             "Heardly Pro or the trial: the <code>heardly</code> command is installed in Settings → System → “Terminal command” → Install.", "pro"),
            ("Claude Code или другой агент, который читает файлы в папке. Подойдёт любой, раздел 3 написан для Claude Code.",
             "Claude Code or another agent that reads files in a folder. Any will do, section 3 is written for Claude Code.", "req"),
        ])

        + h2("folder", "1. Соберите записи в одну папку", "1. Put the recordings in one folder")
        + p("Назовите файлы по номеру респондента: так в сводке будет понятно, откуда цитата. Имя файла попадёт в таблицу.",
            "Name the files by respondent number: that way the synthesis shows where a quote comes from. The file name ends up in the table.")
        + fig("research-synthesis-files", "Папка interviews с десятью записями: 01-anna.m4a … 10-kirill.m4a",
              "The interviews folder with ten recordings: 01-anna.m4a … 10-kirill.m4a")

        + h2("loop", "2. Расшифруйте папку циклом", "2. Transcribe the folder in a loop")
        + p('Откройте терминал в папке с проектом и запустите цикл. Флаг <code>-s</code> размечает говорящих по голосу, <code>-t</code> добавляет таймкоды, <code>-o</code> пишет результат в указанный файл (в цикле это .txt рядом с записью). Подробности — в <a href="../docs/cli.html">справке по команде</a>.',
            'Open a terminal in the project folder and run the loop. The <code>-s</code> flag labels speakers by voice, <code>-t</code> adds timecodes, <code>-o</code> writes the result to the file you name (in the loop, a .txt next to the recording). See <a href="../docs/cli.html">the command reference</a> for details.')
        + prompt('for f in interviews/*.m4a; do heardly "$f" -s -t -o "${f%.m4a}.txt"; done',
                 'for f in interviews/*.m4a; do heardly "$f" -s -t -o "${f%.m4a}.txt"; done',
                 "Команда", "Command")
        + fig("research-synthesis-term", "Терминал: цикл heardly по папке и первые строки готовой расшифровки с таймкодами",
              "A terminal: the heardly loop over a folder and the first lines of a finished transcript with timecodes",
              "На снимке три коротких демо-записи, настоящий вывод команды. У вас файлов будет десять.",
              "The screenshot shows three short demo clips and the real output of the command. You will have ten files.")
        + p("Каждая строка в файле выглядит так: <code>[00:00:04] Спикер 1: текст</code>. Ход выполнения команда пишет в терминал, в файл он не попадает. Откройте один файл и убедитесь, что текст читается, прежде чем отдавать все десять.",
            "Each line in a file looks like this: <code>[00:00:04] Спикер 1: text</code>; the label is always in Russian, whatever your interface language. The command prints its progress to the terminal, not to the file. Open one file and make sure the text reads well before handing over all ten.")
        + note("tip", "Если голоса разделить не удалось", "If the voices could not be separated",
               "Команда честно скажет об этом и отдаст текст без подписей. Для интервью это не страшно: интервьюера чат узнает по вопросам.",
               "The command says so plainly and returns the text without labels. For interviews that is fine: the chat recognises the interviewer by the questions.")

        + h2("claude", "3. Попросите Claude Code свести всё в таблицу", "3. Ask Claude Code to merge it all into a table")
        + p("Запустите <code>claude</code> в папке с расшифровками и отправьте запрос. Агент прочитает все файлы и ответит одним документом.",
            "Run <code>claude</code> in the folder with the transcripts and send the prompt. The agent reads every file and answers with one document.")
        + fig("research-synthesis-claude", "Claude Code: запрос свести боли десяти интервью по частоте с цитатами и таймкодами",
              "Claude Code: a prompt to merge the pains of ten interviews by frequency with quotes and timecodes")
        + prompt(
            "В папке 10 расшифровок интервью, по файлу на респондента (01-anna.txt и так далее). Строки выглядят так: [чч:мм:сс] Спикер N: текст. Интервьюер — тот, кто задаёт вопросы.\n"
            "Сделай сводку:\n"
            "1. Боли респондентов. Для каждой: сколько человек из десяти её назвали и кто (имена файлов).\n"
            "2. По одной лучшей цитате на боль: дословно, с файлом и таймкодом.\n"
            "3. Неожиданное: что противоречит ожиданиям или прозвучало у одного-двух, но звучит важно.\n"
            "Считай только то, что человек говорит о своём опыте, а не о будущем. Цитаты не пересказывай. Если не уверен в подсчёте, пометь это.",
            "The folder has 10 interview transcripts, one file per respondent (01-anna.txt and so on). Lines look like this: [hh:mm:ss] Спикер N: text (“Спикер” is the Russian word for speaker). The interviewer is the one asking questions.\n"
            "Make a synthesis:\n"
            "1. The respondents’ pains. For each: how many of the ten named it and who (file names).\n"
            "2. One best quote per pain: verbatim, with the file and a timecode.\n"
            "3. Surprises: what contradicts expectations or came up with one or two people but sounds important.\n"
            "Count only what a person says about their own experience, not about the future. Do not paraphrase quotes. If you are unsure of a count, mark it.")

        + h3("noterminal", "Без терминала", "Without a terminal")
        + p("Если терминал не ваше, почти то же даёт приложение. Перетащите записи в попап Heardly или нажмите «или выберите файл»: файлы встанут в очередь, результат появится в Истории, в разделе «Файлы», с таймкодами, но без разметки говорящих.",
            "If a terminal is not your thing, the app gives nearly the same result. Drop the recordings into the Heardly panel or press “or choose file”: the files queue up and the results appear in History under “Files”, with timecodes but without speaker labels.")
        + real("history-files", "История, раздел «Файлы»: зона для перетаскивания, список готовых расшифровок и текст с таймкодами",
               "History, Files: the drop zone, the list of finished transcripts and the text with timecodes")
        + p("Откройте запись, нажмите «Экспорт» и сохраните TXT с включённым переключателем «С таймкодами». Положите файлы в папку и отдайте их Claude Code или загрузите в чат вместе с запросом выше. Бесплатно в месяц доступно 40 минут файлов, десять интервью с этим не поместятся, нужен Pro.",
            "Open a recording, press Export and save a TXT with the “With timecodes” switch on. Put the files in a folder and give it to Claude Code, or upload them to a chat with the prompt above. The free plan allows 40 minutes of files per month, ten interviews will not fit, so you need Pro.")
        + real("export-panel", "Панель экспорта: форматы TXT, SRT, VTT и другие, переключатель «С таймкодами»",
               "The export panel: TXT, SRT, VTT and other formats, the “With timecodes” switch")

        + h2("result", "4. Что получится", "4. What you get")
        + p("Пример по десяти интервью (респонденты и цифры вымышлены; две цитаты взяты из демо-записей со снимка выше):",
            "An example from ten interviews (respondents and numbers are fictional; two quotes come from the demo clips in the screenshot above):")
        + result(
            "<h4>Боли по частоте</h4><table><tr><th>Боль</th><th>Кто</th><th>Лучшая цитата</th></tr>"
            "<tr><td>Отчёт собирают вручную из нескольких таблиц</td><td><b>8 из 10</b></td><td><q>Я каждую неделю вручную собираю отчёты с трёх таблиц</q> <span class=\"tc\">01-anna · 00:00:02</span></td></tr>"
            "<tr><td>Цифры в источниках не сходятся</td><td><b>6 из 10</b></td><td><q>Цифры в таблицах не сходятся, и я проверяю всё дважды</q> <span class=\"tc\">01-anna · 00:00:07</span></td></tr>"
            "<tr><td>Отчёт готов слишком поздно для решений</td><td><b>4 из 10</b></td><td><q>Директор получает отчёт в пятницу вечером, когда решения уже приняты</q> <span class=\"tc\">02-oleg · 00:00:04</span></td></tr>"
            "<tr><td>Автоматическую выгрузку пробовали и бросили</td><td><b>3 из 10</b></td><td><q>Пробовала подключить автоматическую выгрузку, но бросила</q> <span class=\"tc\">01-anna · 00:00:13</span></td></tr></table>"
            "<h4>Неожиданное</h4><ul>"
            "<li>Двое не жалуются на потраченное время, они боятся, что клиент усомнится в цифрах <span class=\"tc\">06-irina · 00:09:40</span></li>"
            "<li>Один респондент сказал, что заплатил бы за отчёт, готовый к утру понедельника <span class=\"tc\">02-oleg · 00:00:11</span></li></ul>",
            "<h4>Pains by frequency</h4><table><tr><th>Pain</th><th>Who</th><th>Best quote</th></tr>"
            "<tr><td>The report is built by hand from several spreadsheets</td><td><b>8 of 10</b></td><td><q>I build the report by hand every week from three spreadsheets</q> <span class=\"tc\">01-anna · 00:00:02</span></td></tr>"
            "<tr><td>The numbers across sources do not match</td><td><b>6 of 10</b></td><td><q>The numbers from three spreadsheets never match, so I check everything twice</q> <span class=\"tc\">03-dan · 00:00:04</span></td></tr>"
            "<tr><td>The report comes too late for decisions</td><td><b>4 of 10</b></td><td><q>The director gets the report on Friday evening, when decisions are already made</q> <span class=\"tc\">02-oleg · 00:00:04</span></td></tr>"
            "<tr><td>Tried an automatic export and dropped it</td><td><b>3 of 10</b></td><td><q>I tried an automatic export once, but setting it up was too complicated</q> <span class=\"tc\">03-dan · 00:00:09</span></td></tr></table>"
            "<h4>Surprises</h4><ul>"
            "<li>Two do not mind the time spent, they fear the client will doubt the numbers <span class=\"tc\">06-irina · 00:09:40</span></li>"
            "<li>One respondent said they would pay for a report ready by Monday morning <span class=\"tc\">02-oleg · 00:00:11</span></li></ul>")

        + h2("next", "5. Что спросить дальше", "5. Follow-up prompts")
        + followup("next-verify", "Проверить цитаты", "Verify the quotes",
                   "Модель может слегка перефразировать. Попросите её сверить каждую цитату с файлом, пока вы не понесли сводку команде.",
                   "A model can slightly rephrase. Ask it to check every quote against the file before you take the synthesis to your team.",
                   "Для каждой цитаты из сводки открой файл и проверь, что она есть там дословно, на этом таймкоде. Что не совпало, перечисли и исправь.",
                   "For every quote in the synthesis open the file and check that it is there verbatim at that timecode. List what does not match and fix it.")
        + followup("next-cards", "Карточка на каждого респондента", "A card per respondent",
                   "Когда записей много, текст может не поместиться в один заход. Сначала короткие карточки, потом сводка по ним.",
                   "When there are many recordings, the text may not fit in one go. First short cards, then a synthesis over them.",
                   "По каждому файлу сделай карточку в cards.md: роль респондента, три главные боли, одна цитата с таймкодом, что он уже пробовал. Потом сделай сводку по cards.md.",
                   "For each file make a card in cards.md: the respondent’s role, three main pains, one quote with a timecode, what they have already tried. Then make the synthesis over cards.md.")
        + followup("next-next", "Что проверить на следующих интервью", "What to check in the next interviews",
                   "Из пробелов сводки получается список вопросов для следующего раунда.",
                   "The gaps in the synthesis become a list of questions for the next round.",
                   "Где в сводке мало данных или ответы расходятся? Составь шесть вопросов для следующего раунда интервью, чтобы закрыть эти места.",
                   "Where is the synthesis thin or do answers disagree? Write six questions for the next interview round to close those spots.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-s", "Разметка говорящих — только в терминале", "Speaker labels exist only in the terminal",
             "Флаг <code>-s</code> различает голоса по звучанию, и только в команде <code>heardly</code>. В приложении файлы расшифровываются без подписей, а живые звонки делятся на «Я» и «Компьютер» по источнику звука. Метки «Спикер 1» и «Спикер 2» не называют людей: кто интервьюер, чат определит по вопросам.",
             "The <code>-s</code> flag tells voices apart by sound, and only in the <code>heardly</code> command. In the app, files are transcribed without labels and live calls are split into “Me” and “Computer” by audio source. “Speaker 1” and “Speaker 2” do not name people: the chat works out who the interviewer is from the questions."),
            ("tip-count", "Счёт «8 из 10» проверяйте", "Check counts like “8 of 10”",
             "Агент считает по тексту и может неверно понять смысл ответа, поэтому счёт бывает неточным. Откройте две-три цитаты и пару файлов из самых важных строк таблицы. Здесь помогает запрос «проверить цитаты» выше.",
             "The agent counts from the text and can misread what an answer meant, so a count can be off. Open two or three quotes and a couple of files behind the most important rows. The “verify the quotes” prompt above helps."),
            ("tip-size", "Десять интервью — это много текста", "Ten interviews are a lot of text",
             "Если файлы не помещаются в один заход, используйте карточки: сводка по ним короче и устойчивее. Расшифровка в цикле тоже занимает время, запускайте её, когда Mac свободен.",
             "If the files do not fit in one go, use cards: a synthesis over them is shorter and steadier. Transcribing in a loop also takes time, so run it when your Mac is free."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук не покидает Mac: расшифровка идёт локально. Тексты уходят туда, куда вы их отдали: Claude Code отправляет прочитанные файлы своему провайдеру. Если интервью конфиденциальные, сначала замените имена и названия компаний, а потом отдавайте агенту. Читайте также про <a href="../docs/cli.html">работу из терминала</a>.',
             'Audio never leaves your Mac: transcription is local. The texts go where you hand them: Claude Code sends the files it reads to its provider. If the interviews are confidential, replace names and company names first and only then give them to the agent. See also <a href="../docs/cli.html">working from the terminal</a>.'),
        ])
    ),
}

# ───────────────────────────────────────────── hiring-interview
PAGES["hiring-interview"] = {
    "title_ru": "Собеседование: что ещё не спросили и скоркарта с цитатами",
    "title_en": "A job interview: what is not asked yet and a scorecard with quotes",
    "lede_ru": "Во время собеседования помощник interview показывает интервьюеру, что ещё не выяснено. После звонка чат собирает скоркарту по вашим критериям: что услышали, цитата и время.",
    "lede_en": "During the interview the interview assistant shows the interviewer what is still unclear. After the call a chat builds a scorecard on your criteria: what you heard, a quote and the time.",
    "cat": "hr", "tools": ["live", "chat"], "minutes": 12, "plan": "pro",
    "cover": "hiring-interview-cover", "thumb": "hiring-interview-thumb",
    "related": ["own-call-script", "private-conversations", "meeting-summary"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и собеседование по видеозвонку: Zoom, Meet, Telegram — любое приложение, где слышно кандидата.",
             "Heardly on your Mac and an interview on a video call: Zoom, Meet, Telegram — any app where you can hear the candidate.", "req"),
            ("Согласие кандидата на запись. Предупредите его заранее, это требование этики и, возможно, ваших правил и закона.",
             "The candidate’s consent to be recorded. Tell them in advance: it is a matter of ethics and possibly of your policy and the law.", "req"),
            ("Критерии оценки для вакансии: четыре-пять пунктов и ваша шкала.",
             "Evaluation criteria for the role: four or five items and your scale.", "req"),
            ("Heardly, подключённый к Claude Code, Claude или ChatGPT, и включённый «Живой звонок в чатах».",
             "Heardly connected to Claude Code, Claude or ChatGPT and “Live call in chats” turned on.", "pro"),
        ])
        + note("warn", "Только сторона интервьюера", "The interviewer’s side only",
               "Помощник interview работает на стороне того, кто проводит собеседование. Heardly не предназначен для подсказок кандидату во время собеседования, и эта статья не про это.",
               "The interview assistant works for the person running the interview. Heardly is not meant for hinting a candidate during an interview, and this article is not about that.")

        + h2("notice", "1. Предупредите кандидата", "1. Tell the candidate")
        + p("Напишите заранее, что будете записывать, зачем и что человек может отказаться. Heardly не подключается к звонку, и кандидат сам не узнает, что запись идёт.",
            "Write in advance that you will record, why, and that the person can decline. Heardly does not join the call, so the candidate cannot tell a recording is going.")
        + fig("hiring-interview-notice", "Письмо кандидату: «Я буду записывать разговор, чтобы не отвлекаться на заметки. Если вы против, напишите мне»",
              "An email to the candidate: “I will record the conversation so I don’t have to take notes. If you would rather I didn’t, tell me”")
        + p("Если кандидат против, не записывайте и ведите заметки руками. В начале звонка повторите вслух, что запись идёт.",
            "If the candidate objects, do not record and take notes by hand. At the start of the call say out loud that the recording is on.")

        + h2("start", "2. Запустите помощника перед звонком", "2. Start the assistant before the call")
        + p("Включите в Heardly «Режим реального времени» с «Микрофоном» и «Звуком приложений»: вы будете в строках «Я», кандидат в строках «Компьютер». Затем запустите помощника interview. После команды можно дописать, на какую позицию вы собеседуете и что для вас важно.",
            "Start “Real-time mode” in Heardly with “Microphone” and “App Audio”: you will be on the “Me” lines and the candidate on the “Computer” lines. Then start the interview assistant. After the command you can add which role you are hiring for and what matters to you.")
        + prompt("/mcp__heardly__interview Позиция — продакт-менеджер. Важно: личный вклад, цифры, как принимает решения.",
                 "/mcp__heardly__interview The role is product manager. What matters: personal contribution, numbers, how they make decisions.",
                 "Запрос для Claude Code", "Prompt for Claude Code")
        + prompt("запусти помощника на звонке, interview. Позиция — продакт-менеджер. Важно: личный вклад, цифры, как принимает решения.",
                 "start the call assistant, interview. The role is product manager. What matters: personal contribution, numbers, how they make decisions.",
                 "Запрос для ChatGPT", "Prompt for ChatGPT")
        + p("В claude.ai и Claude Desktop помощника выбирают в меню «+» → Heardly. Из способов запуска на живом сервере проверен только Claude Code, в других клиентах следуйте их справке.",
            "In claude.ai and Claude Desktop you pick the assistant from the “+” menu → Heardly. Of the ways to start it, only Claude Code was verified on the live server; in other clients follow their help.")
        + fig("hiring-interview-card", "Карточка Heardly Live: кандидат сказал «мы запустили онбординг», подсказка — «А что делали лично вы в этом запуске?»",
              "The Heardly Live card: the candidate said “we launched onboarding” and the hint is “What did you personally do in that launch?”")
        + p("Встроенный сценарий идёт по блокам: знакомство, проекты, решения, работа в команде, мотивация, вопросы кандидата. На любое «мы» он советует уточнить «А что делали лично вы?», на общие слова просит пример и цифры. Он не подсказывает ответов и не оценивает вслух. Если блок не закрыт, напомнит о нём.",
            "The built-in script goes through the blocks: intro, projects, decisions, teamwork, motivation, the candidate’s questions. On any “we” it suggests asking “What did you personally do?”, on vague claims it asks for an example and numbers. It does not hint at answers and does not judge out loud. If a block is not closed, it reminds you.")

        + h2("gaps", "3. Спросите, чего ещё не было", "3. Ask what has not come up yet")
        + p("За десять минут до конца спросите чат, какие блоки вы ещё не прошли, и потратьте остаток времени на них. В Claude Code вместо @Heardly напишите «по последнему звонку Heardly: …».",
            "Ten minutes before the end ask the chat which blocks you have not covered yet and spend the remaining time on them. In Claude Code, instead of @Heardly write “from the last Heardly call: …”.")
        + prompt("@Heardly какие блоки интервью мы ещё не прошли? Только по тексту звонка.",
                 "@Heardly which interview blocks have we not covered yet? Only from the call text.")
        + fig("hiring-interview-gaps", "Чат: блоки «Знакомство» и «Проекты» пройдены; «Решения», «Работа в команде», «Мотивация» и «Вопросы кандидата» ещё нет",
              "The chat: Intro and Projects are covered; Decisions, Teamwork, Motivation and the candidate’s questions are not")

        + h2("scorecard", "4. Соберите скоркарту", "4. Build the scorecard")
        + p("Когда звонок закончился, дайте чату свои критерии и шкалу. Просите факты и цитаты. Вердикт остаётся за вами.",
            "When the call is over, give the chat your criteria and scale. Ask for facts and quotes. The verdict stays with you.")
        + prompt(
            "@Heardly сделай скоркарту кандидата по последнему звонку.\n"
            "Критерии: личный вклад; результат в цифрах; принятие решений; работа в команде; мотивация.\n"
            "По каждому: что мы услышали, цитата дословно и таймкод, и предварительная оценка от 1 до 4 по моей шкале (1 — нет подтверждений, 4 — много конкретных примеров).\n"
            "Опирайся только на то, что сказано в звонке. Если критерий не обсуждали, так и пиши «не спросили» и не оценивай. Оценивай только по рабочим критериям.",
            "@Heardly build a scorecard for the candidate from the last call.\n"
            "Criteria: personal contribution; result in numbers; decision making; teamwork; motivation.\n"
            "For each: what we heard, the quote verbatim and a timecode, and a preliminary score from 1 to 4 on my scale (1 — no evidence, 4 — many concrete examples).\n"
            "Rely only on what was said in the call. If a criterion was not discussed, write “not asked” and do not score it. Score only against the job criteria.")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример по сорокаминутному собеседованию (кандидат вымышленный):", "An example from a forty-minute interview (the candidate is fictional):")
        + result(
            "<h4>Скоркарта</h4><table><tr><th>Критерий</th><th>Что услышали</th><th>Оценка</th></tr>"
            "<tr><td>Личный вклад</td><td><q>Сам написал гипотезу и провёл двенадцать интервью</q> <span class=\"tc\">12:55</span><br>Ответил после уточнения: сначала говорил «мы» <span class=\"tc\">12:41</span></td><td>3</td></tr>"
            "<tr><td>Результат в цифрах</td><td><q>Процентов на десять выросла</q> <span class=\"tc\">13:20</span><br>Цифра приблизительная, источник не назван</td><td>2</td></tr>"
            "<tr><td>Принятие решений</td><td><q>Выбрал сначала починить оплату, потому что там уходили заявки</q> <span class=\"tc\">31:40</span></td><td>3</td></tr>"
            "<tr><td>Работа в команде</td><td>Рассказал про спор с разработчиком, итог описал расплывчато <span class=\"tc\">35:05</span></td><td>2</td></tr>"
            "<tr><td>Мотивация</td><td><b>Не спросили</b></td><td>—</td></tr></table>"
            "<h4>Для второго раунда</h4><ul><li>Откуда взялась цифра про рост на десять процентов</li><li>Почему он ищет работу сейчас</li></ul>",
            "<h4>Scorecard</h4><table><tr><th>Criterion</th><th>What we heard</th><th>Score</th></tr>"
            "<tr><td>Personal contribution</td><td><q>I wrote the hypothesis myself and ran twelve interviews</q> <span class=\"tc\">12:55</span><br>Answered after the follow-up: he first said “we” <span class=\"tc\">12:41</span></td><td>3</td></tr>"
            "<tr><td>Result in numbers</td><td><q>Went up by about ten percent</q> <span class=\"tc\">13:20</span><br>Approximate figure, source not named</td><td>2</td></tr>"
            "<tr><td>Decision making</td><td><q>I chose to fix payments first because that is where leads were dropping</q> <span class=\"tc\">31:40</span></td><td>3</td></tr>"
            "<tr><td>Teamwork</td><td>Described a dispute with a developer, vague about the outcome <span class=\"tc\">35:05</span></td><td>2</td></tr>"
            "<tr><td>Motivation</td><td><b>Not asked</b></td><td>—</td></tr></table>"
            "<h4>For the second round</h4><ul><li>Where the ten percent figure came from</li><li>Why he is looking for a job now</li></ul>")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-q", "Вопросы для второго раунда", "Questions for the second round",
                   "Пробелы скоркарты превращаются в конкретные вопросы.",
                   "The gaps of the scorecard turn into concrete questions.",
                   "По скоркарте составь пять вопросов для второго интервью: сначала критерии, которые мы не обсудили, потом те, где ответ был расплывчатым. Вопросы о прошлом опыте, не гипотетические.",
                   "From the scorecard write five questions for the second interview: first the criteria we did not discuss, then those where the answer was vague. Questions about past experience, not hypothetical ones.")
        + followup("next-note", "Заметка для коллег", "A note for colleagues",
                   "Короткий отзыв, где только факты из разговора.",
                   "A short write-up with only the facts from the conversation.",
                   "Напиши отзыв о собеседовании для коллег: что кандидат делал сам, какие цифры назвал, что осталось неясным. Без оценок личных качеств, только то, что он сказал, со ссылками на таймкоды.",
                   "Write an interview write-up for my colleagues: what the candidate did personally, which numbers they gave, what stayed unclear. No judgments of personal traits, only what they said, with timecode references.")
        + followup("next-check", "Проверить свои вопросы", "Check your own questions",
                   "Полезно сверить, одинаково ли вы спрашиваете разных кандидатов. Чат помнит три последних звонка.",
                   "It helps to check whether you ask different candidates the same way. The chat keeps the last three calls.",
                   "Сравни вопросы, которые я задавал в этом и предыдущем собеседовании: какие совпали, какие я задал только одному кандидату.",
                   "Compare the questions I asked in this and the previous interview: which matched and which I asked only one candidate.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-notice", "Предупреждайте и храните аккуратно", "Tell people and store carefully",
             "Heardly не уведомляет участников о записи. Сверьтесь с правилами вашей компании и местными нормами о записи и персональных данных. Расшифровка лежит файлом в папке «~/Documents/Heardly» (место меняется в «Настройки → Записи», строка «Папка для расшифровок»), удаляйте её по вашим правилам.",
             "Heardly does not notify participants of a recording. Check your company’s rules and local norms on recording and personal data. The transcript is a plain file in “~/Documents/Heardly” (you can change the location in Settings → Recordings, “Transcripts folder”); delete it according to your policy."),
            ("tip-decision", "Скоркарта — это черновик", "The scorecard is a draft",
             "Чат видит только текст. Тон, паузы и мимика в нём не отражены, а оценка на шкале — предложение модели. Просите цитаты, сверяйте их с записью и оценивайте только по рабочим критериям вакансии. Решение о найме принимаете вы.",
             "The chat sees only text. Tone, pauses and facial expression are not in it, and a score on a scale is the model’s suggestion. Ask for quotes, check them against the recording and judge only against the job’s criteria. You make the hiring decision."),
            ("tip-voices", "Если интервьюеров несколько", "If there are several interviewers",
             "Heardly не различает людей по голосу: все, кто говорит в ваш микрофон, — «Я». Если собеседуют двое-трое за одним компьютером, чат поймёт, кто задал вопрос, только по смыслу.",
             "Heardly does not tell people apart by voice: everyone speaking into your microphone is “Me”. If two or three interviewers sit at one computer, the chat can only tell who asked a question from the meaning."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             PRIV_RU + " Если кандидат попросил не передавать запись, выключите переключатель и пишите заметки сами.",
             PRIV_EN + " If the candidate asks that the recording not be shared, turn the switch off and take notes yourself."),
        ])
    ),
}

# ───────────────────────────────────────────── client-revisions
PAGES["client-revisions"] = {
    "title_ru": "Правки клиента одним списком по слайдам и экранам",
    "title_en": "A client’s revisions as one list by slide and screen",
    "lede_ru": "После созвона по макету или презентации чат собирает все правки в один список: слайд, что сделать, цитата со временем, кто делает. И пишет клиенту, что нужно с его стороны.",
    "lede_en": "After a review call on a design or a deck, a chat gathers every revision into one list: slide, what to do, a quote with the time, who does it. And it drafts a note to the client with what you need from their side.",
    "cat": "product", "tools": ["live", "chat"], "minutes": 10, "plan": "pro",
    "cover": "client-revisions-cover", "thumb": "client-revisions-thumb",
    "related": ["follow-up-email", "meeting-summary", "proposal-from-call"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и созвон с клиентом, где разбираете презентацию, лендинг или макет: Zoom, Meet, Telegram.",
             "Heardly on your Mac and a call with a client where you go through a deck, a landing page or a design: Zoom, Meet, Telegram.", "req"),
            ("Предупреждение клиента о записи: Heardly не подключается к звонку, и клиент не видит, что вы записываете.",
             "A heads-up to the client about the recording: Heardly does not join the call, and the client cannot see you are recording.", "req"),
            ("Список слайдов или экранов с названиями: одна строка, «1 Титул · 2 Проблема…».",
             "A list of slides or screens with names: one line, “1 Title · 2 Problem…”.", "req"),
            ("Heardly, подключённый к Claude или ChatGPT, и включённый «Живой звонок в чатах».",
             "Heardly connected to Claude or ChatGPT and “Live call in chats” turned on.", "pro"),
        ])

        + h2("record", "1. Предупредите клиента и начните запись", "1. Tell the client and start recording")
        + steps([
            ("Предупредите вслух", "Say it out loud",
             p("В начале созвона скажите: «Я записываю, чтобы ничего не потерять в правках». Если клиент против, ведите заметки руками.",
               "At the start of the call say: “I am recording so no revision gets lost.” If the client objects, take notes by hand.")),
            ("Нажмите «Режим реального времени»", "Press “Real-time mode”",
             p("«Микрофон» и «Звук приложений» должны быть включены: вы будете в строках «Я», клиент в строках «Компьютер».",
               "Keep “Microphone” and “App Audio” on: you will be on the “Me” lines and the client on the “Computer” lines.")
             + real("menubar-popup", "Попап Heardly: «Режим реального времени», «Микрофон» и «Звук приложений»",
                    "The Heardly panel: Real-time mode, Microphone and App Audio", size="narrow")),
        ])

        + h2("say", "2. Называйте номер слайда вслух", "2. Say the slide number out loud")
        + p("Heardly слышит звонок, но не видит ваш экран. Что клиент показывает курсором, в расшифровку не попадёт. Всё, что привяжет правку к месту, должно прозвучать словами: «на третьем слайде», «экран пять, шапка». Повторяйте за клиентом: «Слайд три, цены — крупнее. Записал». Так в тексте окажется и правка, и номер.",
            "Heardly hears the call but cannot see your screen. What the client points at with a cursor will not reach the transcript. Anything that ties a revision to a place has to be spoken: “on the third slide”, “screen five, the header”. Repeat after the client: “Slide three, pricing — bigger. Noted.” That puts both the revision and the number into the text.")
        + fig("client-revisions-card", "Карточка Heardly Live: клиент говорит «на третьем слайде», вы повторяете «слайд три, цены — крупнее»",
              "The Heardly Live card: the client says “on the third slide” and you repeat “slide three, pricing — bigger”")
        + p("Заодно проговаривайте, кто делает: «логотип ждём от вас до четверга». По этим словам чат отнесёт правку к «мы правим» или «ждём клиента».",
            "Also say who does what: “we wait for the logo from you until Thursday”. From those words the chat sorts a revision into “we fix” or “waiting on client”.")

        + h2("collect", "3. Соберите правки в один список", "3. Collect the revisions into one list")
        + p("Когда звонок закончился, пришлите чату структуру презентации. Тогда фразы вроде «в блоке про цены» привяжутся к номеру. Heardly сам не знает ваших слайдов, их названия берутся только из вашего сообщения.",
            "When the call has ended, send the chat the structure of the deck. Then phrases like “in the pricing block” map to a number. Heardly itself does not know your slides; the names come only from your message.")
        + fig("client-revisions-ask", "Сообщение в чат: «собери правки клиента из звонка в один список по слайдам» и структура презентации из девяти слайдов",
              "A message to the chat: “collect the client’s revisions from the call into one list by slide” and the structure of a nine-slide deck")
        + prompt(
            "@Heardly собери правки клиента из последнего звонка в один список по слайдам.\n"
            "Структура презентации: 1 Титул · 2 Проблема · 3 Цены · 4 Тарифы · 5 О нас (логотип) · 6 Команда · 7 Кейсы · 8 Этапы · 9 Контакты.\n"
            "Для каждой правки: слайд, что сделать, цитата клиента дословно и таймкод, кто делает — «мы правим» или «ждём клиента» (и чего именно).\n"
            "Правки без номера слайда вынеси отдельно и задай по ним вопрос. Противоречия между правками отметь. Ничего не придумывай сверх звонка.",
            "@Heardly collect the client’s revisions from the last call into one list by slide.\n"
            "Deck structure: 1 Title · 2 Problem · 3 Pricing · 4 Plans · 5 About us (logo) · 6 Team · 7 Cases · 8 Stages · 9 Contacts.\n"
            "For each revision: the slide, what to do, the client’s quote verbatim and a timecode, who does it — “we fix” or “waiting on client” (and what exactly).\n"
            "Put revisions with no slide number in a separate list and raise a question for each. Flag contradictions between revisions. Add nothing beyond the call.")

        + h2("write", "4. Напишите клиенту", "4. Write to the client")
        + p("Из того же списка получается письмо: что вы делаете и что нужно от клиента.",
            "The same list yields a note: what you are doing and what you need from the client.")
        + prompt(
            "Напиши клиенту письмо по этому списку. Две части: что мы вносим (по номерам слайдов) и что нужно от вас — пронумерованный список, с названием слайда и сроком, если клиент его называл. Без вступлений, вежливо, на «вы». Не обещай сроков, которых не называли.",
            "Write the client a note from this list. Two parts: what we are changing (by slide number) and what we need from you — a numbered list with the slide and the date if the client gave one. No preamble, polite. Do not promise dates that were not given.")
        + fig("client-revisions-mail", "Письмо клиенту: «Мы вносим правки по слайдам 3 и 7» и список из трёх вещей, которые нужны от клиента",
              "A note to the client: “We are fixing slides 3 and 7” and a list of three things we need from the client")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример по получасовому разбору презентации (клиент и слайды вымышлены):", "An example from a half-hour review of a deck (client and slides are fictional):")
        + result(
            "<h4>Правки</h4><table><tr><th>Где</th><th>Правка</th><th>Кто</th></tr>"
            "<tr><td><b>Слайд 3 · Цены</b></td><td>Увеличить цены<br><q>цены мелкие, их не видно из зала</q> <span class=\"tc\">08:14</span></td><td>Мы правим</td></tr>"
            "<tr><td><b>Слайд 5 · О нас</b></td><td>Заменить логотип<br><q>логотип на пятом старый, пришлю новый до четверга</q> <span class=\"tc\">08:31</span></td><td>Ждём клиента: логотип до четверга</td></tr>"
            "<tr><td><b>Слайд 7 · Кейсы</b></td><td>Убрать кейс «Север»<br><q>этот кейс уберите, там NDA</q> <span class=\"tc\">15:02</span></td><td>Мы правим</td></tr>"
            "<tr><td><b>Слайд 9 · Контакты</b></td><td>Заменить телефон<br><q>телефон поменяйте, пришлю в чате</q> <span class=\"tc\">21:40</span></td><td>Ждём клиента: номер</td></tr></table>"
            "<h4>Без номера слайда</h4><ul><li>«Хочется, чтобы было поживее» <span class=\"tc\">24:10</span> — неясно, про какой слайд и что значит «поживее». Нужен вопрос клиенту.</li></ul>"
            "<h4>Нужно от клиента</h4><ol><li>Новый логотип для слайда 5, до четверга</li><li>Телефон для слайда 9</li><li>Что значит «поживее»</li></ol>",
            "<h4>Revisions</h4><table><tr><th>Where</th><th>Revision</th><th>Owner</th></tr>"
            "<tr><td><b>Slide 3 · Pricing</b></td><td>Make the prices larger<br><q>the prices are small, nobody can see them</q> <span class=\"tc\">08:14</span></td><td>We fix</td></tr>"
            "<tr><td><b>Slide 5 · About us</b></td><td>Replace the logo<br><q>the logo on five is the old one, I’ll send the new one by Thursday</q> <span class=\"tc\">08:31</span></td><td>Waiting on client: logo by Thursday</td></tr>"
            "<tr><td><b>Slide 7 · Cases</b></td><td>Remove the “Sever” case<br><q>take that case out, it’s under NDA</q> <span class=\"tc\">15:02</span></td><td>We fix</td></tr>"
            "<tr><td><b>Slide 9 · Contacts</b></td><td>Replace the phone number<br><q>change the phone number, I’ll send it in the chat</q> <span class=\"tc\">21:40</span></td><td>Waiting on client: the number</td></tr></table>"
            "<h4>No slide number</h4><ul><li>“I’d like it to feel livelier” <span class=\"tc\">24:10</span> — unclear which slide and what “livelier” means. A question for the client.</li></ul>"
            "<h4>Needed from the client</h4><ol><li>The new logo for slide 5, by Thursday</li><li>The phone number for slide 9</li><li>What “livelier” means</li></ol>")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-tasks", "Задачи в трекере", "Tasks in your tracker",
                   "Если у вас в чате подключён Linear, Jira или Notion, список превращается в задачи. Heardly сам с трекерами не работает, это делает ваш коннектор в чате.",
                   "If your chat has Linear, Jira or Notion connected, the list becomes tasks. Heardly itself does not work with trackers; your connector in the chat does.",
                   "Создай по строкам «мы правим» по одной задаче в моём трекере: заголовок со слайдом, в описании цитата клиента и таймкод. Строки «ждём клиента» пока не трогай.",
                   "Create one task in my tracker for each “we fix” row: a title with the slide, the client’s quote and timecode in the description. Leave the “waiting on client” rows alone for now.")
        + followup("next-conflict", "Противоречия в правках", "Contradictions between revisions",
                   "На долгом разборе клиент может сказать «крупнее» на одном слайде и «компактнее» на другом.",
                   "In a long review a client can say “bigger” on one slide and “more compact” on another.",
                   "Есть ли в правках противоречия между собой или с тем, что клиент говорил раньше в этом звонке? Приведи обе цитаты с таймкодами.",
                   "Do any revisions contradict each other, or what the client said earlier in this call? Give both quotes with timecodes.")
        + followup("next-scope", "Что выходит за рамки договорённого", "What goes beyond the agreed scope",
                   "Вставьте в чат пункты из договора или брифа, и чат отметит правки, которых там нет.",
                   "Paste the items from the contract or brief into the chat, and it will flag revisions that are not in there.",
                   "Вот объём из брифа: [вставьте]. Какие из правок выходят за этот объём? Список с цитатами. Решение об оплате не принимай, только отметь.",
                   "Here is the scope from the brief: [paste]. Which revisions go beyond it? A list with quotes. Do not decide on payment, just flag them.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-screen", "Heardly не видит экран", "Heardly cannot see the screen",
             "Номер слайда в списке появляется только если его кто-то произнёс или если фраза вроде «в блоке про цены» совпала с вашей структурой. Если клиент молча показывает курсором, повторите вслух: «Слайд шесть, подпись под фото».",
             "A slide number appears in the list only if someone said it or a phrase like “in the pricing block” matches your structure. If the client just points with a cursor, say it out loud: “Slide six, the caption under the photo”."),
            ("tip-owner", "Владельца правки проверяйте", "Check the owner of each revision",
             "«Мы правим» и «ждём клиента» чат определяет по словам. Если никто не сказал, кто делает, он задаст вопрос или пометит неясно. Пробегитесь по столбцу «Кто» перед отправкой письма и сверьте сроки с таймкодами.",
             "The chat decides “we fix” or “waiting on client” from the words. If nobody said who does it, it asks or marks it unclear. Run down the owner column before you send the note and check dates against the timecodes."),
            ("tip-names", "Подписи — «Я» и «Компьютер»", "Labels are “Me” and “Computer”",
             "Голоса Heardly не различает: если на стороне клиента трое, все они — «Компьютер». Кто из них что просил, чат поймёт только по обращениям. Просите называть имя перед правкой, если это важно.",
             "Heardly does not tell voices apart: if three people are on the client’s side, they are all “Computer”. The chat can only tell who asked for what from how people address each other. Ask people to say their name before a revision if it matters."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             PRIV_RU + " Макеты и файлы клиента Heardly не видит, чат получает только текст звонка.",
             PRIV_EN + " Heardly does not see the client’s designs or files; the chat receives only the call text."),
        ])
    ),
}
