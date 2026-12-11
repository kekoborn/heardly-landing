# -*- coding: utf-8 -*-
"""Use cases, group D — dictation and engineering. Facts: see SPEC.md (facts sheet)."""
from ucparts import *

PAGES = {}

# ───────────────────────────────────────────── dictate-prompts
DP_RU = ("Посмотри модуль оплаты в папке billing. Сейчас при смене тарифа счёт иногда выставляется дважды, если пользователь "
         "нажал кнопку два раза подряд. Думаю, запрос на создание счёта не идемпотентный. Нужен ключ из id пользователя и id тарифа. "
         "База у нас Postgres, ключ храним с уникальным индексом. Фронтенд, то есть React, не трогай, только бэкенд на TypeScript. "
         "Сначала покажи план: какие файлы поменяешь и какие тесты добавишь. Код пока не пиши. Если что-то неясно, спроси меня. "
         "В конце набросай текст задачи для Jira.")
DP_EN = ("Take a look at the billing module. Right now, when a user switches plans, the invoice is sometimes created twice if they "
         "click the button twice in a row. I think the create-invoice request isn't idempotent. We need a key made of the user id and "
         "the plan id. The database is Postgres, and we store the key with a unique index. Don't touch the frontend, that's React, only "
         "the TypeScript backend. First show me a plan: which files you'll change and which tests you'll add. Don't write code yet. "
         "If anything is unclear, ask me. At the end, draft the ticket text for Jira.")

PAGES["dictate-prompts"] = {
    "title_ru": "Длинные промпты для Claude Code, Cursor и ChatGPT голосом",
    "title_en": "Dictate long prompts into Claude Code, Cursor and ChatGPT",
    "lede_ru": "Heardly вставляет надиктованный текст в любое поле, в том числе в терминал. Вы описываете задачу вслух и получаете промпт с контекстом, который было лень печатать, а словарь замен следит, чтобы React и Jira писались как надо.",
    "lede_en": "Heardly inserts what you say into any text field, a terminal included. You describe the task out loud and get a prompt with the context you would not have bothered to type, while a replacement list keeps React and Jira spelled the way you write them.",
    "cat": "engineering", "tools": ["dictation"], "minutes": 8, "plan": "free",
    "cover": "dictate-prompts-cover", "thumb": "dictate-prompts-thumb",
    "related": ["brain-dump-to-plan", "voice-messages", "bug-from-call"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac. Диктовка работает в бесплатном тарифе и без ограничений по времени.",
             "Heardly on your Mac. Dictation works on the free plan with no time limit.", "req"),
            ("Любое поле ввода: терминал с Claude Code, чат в Cursor, ChatGPT, Claude.",
             "Any text field: a terminal running Claude Code, the chat in Cursor, ChatGPT, Claude.", "req"),
            ("Доступ для Heardly в «Системные настройки → Конфиденциальность и безопасность → Универсальный доступ». Без него текст не вставится сам и останется в буфере обмена.",
             "Heardly allowed in System Settings → Privacy & Security → Accessibility. Without it the text is not inserted for you and stays on the clipboard.", "req"),
            ("Десять слов, которые вы говорите чаще всего и которые модель путает: названия систем, технологий, коллег.",
             "Ten words you say most often and the model gets wrong: names of systems, technologies, colleagues.", "opt"),
        ])

        + h2("why", "1. Что вы выигрываете, когда говорите", "1. What you gain by speaking")
        + p("Печатая, вы пишете короткий промпт: длинный лень. Вслух выходит наоборот. Вы называете то, что при печати обычно отбрасываете: что уже пробовали, почему подозреваете именно этот модуль, чего трогать нельзя. Агенту нужен как раз этот контекст.",
            "When you type, you write a short prompt because a long one is a chore. Out loud it goes the other way. You say what you would normally drop while typing: what you already tried, why you suspect this very module, what must not be touched. That context is exactly what an agent needs.")
        + p("Чтобы мысли шли по порядку, держите в голове четыре вопроса:",
            "To keep your thoughts in order, keep four questions in mind:")
        + prompt(
            "1. Задача: что должно получиться.\n"
            "2. Контекст: где это в проекте, что уже пробовал.\n"
            "3. Ограничения: что не трогать, какие технологии.\n"
            "4. Ответ: сначала план или сразу код, и спросить меня, если что-то неясно.",
            "1. Task: what should come out of it.\n"
            "2. Context: where it lives in the project, what you already tried.\n"
            "3. Limits: what not to touch, which technologies.\n"
            "4. Answer: a plan first or code right away, and ask me if anything is unclear.",
            "Порядок мыслей", "Order of thoughts")

        + h2("dict", "2. Заведите словарь замен", "2. Set up the replacement list")
        + p("Модель слышит названия так, как они звучат, и пишет их по-своему. Словарь замен приводит их к виду, в котором пишете вы.",
            "The model hears names the way they sound and spells them its own way. The replacement list turns them into the form you write.")
        + steps([
            ("Откройте словарь", "Open the list",
             p("Настройки → Диктовка, строка «Словарь замен», кнопка «Изменить». Правила сохраняются сами, кнопки сохранения нет.",
               "Settings → Dictation, the “Replacement list” row, the “Edit” button. Rules save themselves; there is no save button.")
             + real("replacements", "Окно «Словарь замен»: правила в формате «как слышится → как писать»",
                    "The “Replacement list” window: rules written as “how it sounds → how to write it”", size="mid")),
            ("Впишите правила по одному в строку", "Write one rule per line",
             p("Слева то, как слово слышится, справа то, как оно должно выглядеть. Разделитель — стрелка (подойдут и ->, => и =). Правило работает на целые слова, регистр при поиске не важен. Строки без разделителя Heardly пропускает.",
               "Sound on the left, the spelling you want on the right, with an arrow between (->, => and = work too). A rule matches whole words only and the search ignores case. Lines without a separator are skipped.")
             + fig("dictate-prompts-rules", "Слева правила замен для технических терминов, справа один и тот же текст без правил и с ними",
                   "On the left, replacement rules for tech terms; on the right, the same text without the rules and with them",
                   "Пример правил для разработчика и то, как меняется текст.", "Example rules for a developer and how the text changes.")),
            ("Начните с десяти правил", "Start with ten rules",
             p("Не описывайте весь рабочий словарь сразу. Продиктуйте пару абзацев, посмотрите в Истории, что модель написала не так, и добавьте именно это.",
               "Do not try to describe your whole working vocabulary at once. Dictate a couple of paragraphs, look in History for what the model got wrong, and add exactly that.")),
        ])
        + p('Правила работают при диктовке, в живой расшифровке и в файлах. Подробнее о формате — в разделе <a href="../docs/replacements.html">«Словарь замен»</a>.',
            'The rules apply to dictation, the live transcript and files. More on the format in <a href="../docs/replacements.html">the replacement list page</a>.')

        + h2("keys", "3. Выберите клавишу, режим и язык", "3. Pick the key, the mode and the language")
        + real("settings-general", "Настройки → Основные: горячая клавиша, активация диктовки при нажатии или удержании, язык распознавания",
               "Settings → General: the hotkey, activation by toggle or hold, and the recognition language", size="mid")
        + ul([
            ("<b>Горячая клавиша.</b> По умолчанию правый ⌘. Если вы часто пользуетесь им в сочетаниях, поменяйте, например, на правый ⌥ или ⌥ + Space.",
             "<b>Hotkey.</b> Right ⌘ by default. If you use it in shortcuts a lot, switch to something else, for example right ⌥ or ⌥ + Space."),
            ("<b>«Нажатие»</b> (стоит по умолчанию) — первое нажатие включает запись, второе выключает. Берите для длинных промптов: руки свободны.",
             "<b>“Toggle”</b> (the default) — the first press starts recording, the second stops it. Use it for long prompts: your hands are free."),
            ("<b>«Удержание»</b> — запись идёт, пока клавиша зажата. Подходит для коротких реплик вроде «да, делай» в ответ агенту.",
             "<b>“Hold”</b> — recording lasts as long as the key is down. Good for short replies like “yes, go ahead” to an agent."),
            ("<b>Язык распознавания.</b> Модель сама определяет язык по речи, а выбранный язык решает, какие слова-паразиты вычищать («ну», «типа» для русского). Если говорите по-русски с английскими терминами, оставьте русский, а термины отдайте словарю замен.",
             "<b>Recognition language.</b> The model detects the language from your speech; the language you pick decides which filler words are stripped (“you know”, “I mean” for English). If you speak English with terms from another language, keep English and leave the odd terms to the replacement list."),
        ])

        + h2("do", "4. Надиктуйте промпт", "4. Dictate the prompt")
        + steps([
            ("Поставьте курсор в поле ввода", "Put the cursor in the input field",
             p("Откройте терминал с Claude Code, чат в Cursor или ChatGPT и щёлкните в строку ввода. Текст вставится туда, где стоит курсор.",
               "Open the terminal with Claude Code, the chat in Cursor or ChatGPT and click into the input line. The text goes in where the cursor is.")
             + fig("dictate-prompts-rec", "Терминал с Claude Code, курсор в пустой строке ввода, под окном панель диктовки с волной и таймером",
                   "A terminal running Claude Code with the cursor in an empty input line and the dictation bar with a waveform and timer below it", size="mid")),
            ("Нажмите клавишу и говорите", "Press the key and talk",
             p("Появится панель диктовки: волна показывает, что микрофон вас слышит, идёт таймер. Если волна стоит, пока вы говорите, Heardly вас не слышит. Говорите обычным темпом и знаки препинания не проговаривайте: модель расставит их сама.",
               "The dictation bar appears: the waveform shows the microphone hears you, a timer runs. If the wave stays flat while you talk, Heardly does not hear you. Speak at a normal pace and do not say the punctuation: the model adds it.")
             + real("dictation-bar-large", "Большая панель диктовки: волна, таймер, подсказки «Стоп» и «Отмена esc»",
                    "The large dictation bar: waveform, timer, the Stop and Cancel esc hints", size="narrow")),
            ("Остановите запись", "Stop recording",
             p("Нажмите ту же клавишу. Heardly вставит текст в поле и вернёт в буфер обмена то, что там лежало раньше. Передумали — нажмите esc: в поле ничего не попадёт, и запись нигде не сохранится.",
               "Press the same key. Heardly inserts the text into the field and puts back whatever was on your clipboard. Changed your mind? Press esc: nothing is inserted and nothing is saved.")),
            ("Прочитайте и отправьте", "Read it and send",
             p("Текст стоит в поле как обычный, его можно поправить руками. Проверьте имена, файлы и числа, затем отправляйте.",
               "The text sits in the field like any typed text, so you can edit it by hand. Check names, files and numbers, then send.")
             + fig("dictate-prompts-inserted", "В строке ввода Claude Code стоит длинный надиктованный промпт, термины написаны как в словаре замен",
                   "The Claude Code input line holds a long dictated prompt with the terms spelled as in the replacement list")),
        ])
        + p("Пример того, что можно сказать за полминуты:", "An example of what you can say in about half a minute:")
        + prompt(DP_RU, DP_EN, "Что сказать", "What to say")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Heardly вставит текст так, как будто вы напечатали его сами, а правила из словаря замен превратят «реакт» в React, «постгрес» в Postgres и «джира» в Jira:",
            "Heardly inserts the text as if you had typed it, and the replacement rules turn what the model heard into React, Postgres and Jira:")
        + result("<p>" + DP_RU + "</p>", "<p>" + DP_EN + "</p>", "Что окажется в поле ввода", "What lands in the input field")

        + h2("next", "6. Что сказать дальше", "6. What to say next")
        + p("Когда агент ответил, продолжайте тоже голосом: поставьте курсор в строку ввода и нажмите клавишу.",
            "Once the agent has replied, carry on by voice too: put the cursor in the input line and press the key.")
        + followup("next-answer", "Ответить на вопросы агента", "Answer the agent's questions",
                   "Короткие ответы удобно давать в режиме «Удержание».",
                   "Short answers are easiest in “Hold” mode.",
                   "Да, ключ делаем из id пользователя и id тарифа. Миграцию пиши отдельным файлом, откат тоже нужен.",
                   "Yes, the key is the user id plus the plan id. Put the migration in a separate file, and write the rollback too.")
        + followup("next-fix", "Поправить план", "Adjust the plan",
                   "Говорите правки так же, как сказали бы коллеге.",
                   "Say corrections the way you would tell a colleague.",
                   "Второй пункт плана убери. Тесты на двойной клик оставь и добавь проверку, что при ошибке базы счёт не создаётся.",
                   "Drop the second item of the plan. Keep the double-click tests and add a check that no invoice is created when the database fails.")
        + followup("next-check", "Сверить с задачей", "Check against the brief",
                   "Длинную мысль легко недосказать. Попросите агента сверить своё решение с тем, что вы наговорили.",
                   "A long thought is easy to leave half-said. Ask the agent to check its solution against what you dictated.",
                   "Перечитай мой первый запрос и проверь, ничего ли ты не пропустил из требований.",
                   "Re-read my first message and check you have not missed any of the requirements.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-forms", "Правило ловит только целое слово и только такое написание", "A rule matches only the whole word and only that spelling",
             "«реакт → React» не сработает на «реакте» или «реакта»: формы по падежам нужны отдельными строками. Правило не поймает и другое написание: если модель написала «тайп скрипт» в два слова, слева нужна именно такая форма. Поэтому прежде чем писать правило, посмотрите в Истории, как модель записала слово. И осторожнее с обычными словами: правило на обычное слово заменит его везде, а не только в техническом смысле.",
             "A rule for “react” will not fire on “reacts” or “reacting”: each form needs its own line. It will not catch another spelling either: if the model writes “type script” as two words, the left side must be exactly that. So before writing a rule, look in History at how the model wrote the word. And be careful with ordinary words: a rule on an everyday word replaces it everywhere, not only in the technical sense."),
            ("tip-ids", "Пути и идентификаторы лучше печатать", "Better type paths and identifiers",
             "Что-то вроде src/billing/invoices.ts вслух не продиктовать: модель услышит слова. Назовите файл словами («модуль выставления счетов») и пусть агент найдёт его сам, либо допечатайте путь руками после диктовки.",
             "Something like src/billing/invoices.ts cannot be dictated: the model hears words. Describe the file in words (“the invoicing module”) and let the agent find it, or type the path by hand after dictating."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук не покидает Mac: распознавание идёт локально, и после загрузки модели диктовка работает без интернета. Текст промпта уходит в тот сервис, куда вы его отправили, так же, как если бы вы напечатали его. Настройки клавиши и режима описаны на странице <a href="../docs/dictation.html">«Диктовка»</a>.',
             'Audio never leaves your Mac: recognition is local, and once the model is downloaded dictation works offline. The prompt text goes to the service you send it to, exactly as if you had typed it. Key and mode settings are described on the <a href="../docs/dictation.html">Dictation page</a>.'),
        ])
    ),
}

# ───────────────────────────────────────────── brain-dump-to-plan
BD_RU = ("Так, значит, переезд. Договор у меня до тридцатого, хозяйка просила предупредить за месяц, а я ещё не писала, надо написать. "
         "Коробки, да, надо коробки, где-то взять, у Ани, кажется, остались после её переезда. Ещё интернет, надо перенести интернет, "
         "или нет, лучше новый подключить, там другой оператор в доме. Диван не влезет, наверное, надо померить, рулетки нет. "
         "Так, что ещё. Залог, залог вернуть, это важно, сфотографировать квартиру перед выездом. И ещё грузчики, или Олег с машиной, "
         "надо спросить Олега. Ой, и адрес поменять в банке и в доставке. Короче, всё это надо успеть до конца месяца, а у меня ещё работа.")
BD_EN = ("Okay, so, the move. My lease runs until the thirtieth, the landlady asked for a month's notice and I haven't written to her yet, "
         "I need to do that. Boxes, yes, I need boxes, somewhere to get them, Anna probably still has some from her move. Then internet, "
         "I need to move the internet, or no, better to set up a new one, it's a different provider in that building. The sofa probably "
         "won't fit, I should measure, I don't have a tape measure. Okay, what else. The deposit, getting the deposit back, that's important, "
         "photograph the flat before leaving. And movers, or Oleg with his car, I need to ask Oleg. Oh, and change the address at the bank "
         "and for deliveries. Anyway, all of this has to happen before the end of the month and I still have work.")

PAGES["brain-dump-to-plan"] = {
    "title_ru": "Из потока мыслей в план: наговорите, а чат разложит",
    "title_en": "From a brain dump to a plan: talk it out, let a chat sort it",
    "lede_ru": "Наговорите три минуты как есть, без структуры, прямо в поле чата. Чат разложит мысли на задачи по срокам и отдельно покажет, что осталось неясным.",
    "lede_en": "Talk for three minutes as it comes, with no structure, straight into a chat input. The chat sorts it into tasks by deadline and shows separately what is still unclear.",
    "cat": "everyday", "tools": ["dictation"], "minutes": 6, "plan": "free",
    "cover": "brain-dump-to-plan-cover", "thumb": "brain-dump-to-plan-thumb",
    "related": ["dictate-prompts", "voice-messages", "meeting-summary"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac. Диктовка бесплатна и не ограничена по времени.",
             "Heardly on your Mac. Dictation is free and has no time limit.", "req"),
            ("Любой ИИ-чат: Claude, ChatGPT или другой, бесплатного тарифа достаточно.",
             "Any AI chat: Claude, ChatGPT or another one; a free plan is enough.", "req"),
            ("Заметки или другое поле ввода, если не хотите говорить сразу в чат.",
             "Notes or another text field, if you would rather not talk straight into the chat.", "opt"),
        ])

        + h2("say", "1. Наговорите всё подряд", "1. Say everything, in any order")
        + p("Мысли о переезде, запуске или отпуске лежат в голове комом: печатать их неудобно, потому что приходится сразу выстраивать порядок. Голосом порядок не нужен. Говорите, как думаете: возвращайтесь назад, поправляйте себя, оставляйте хвосты.",
            "Thoughts about a move, a launch or a trip sit in your head as one lump, and typing them is awkward because you have to put them in order as you go. By voice you do not. Talk the way you think: go back, correct yourself, leave loose ends.")
        + steps([
            ("Проверьте режим «Нажатие»", "Check that “Toggle” mode is on",
             p("Он стоит по умолчанию. Если переключали на «Удержание», верните: Настройки → Основные, строка «Активация диктовки при» → «Нажатие». Одно нажатие включает запись, второе выключает, и руки свободны.",
               "It is the default. If you switched to Hold, switch back: Settings → General, the “Activation” row → “Toggle”. One press starts recording, the next one stops it, and your hands are free.")
             + real("settings-general", "Настройки → Основные: переключатель «Активация диктовки при» с режимами «Нажатие» и «Удержание»",
                    "Settings → General: the Activation switch with the Toggle and Hold modes", size="mid")),
            ("Поставьте курсор в поле чата и нажмите клавишу", "Click into the chat input and press the key",
             p("Клавиша по умолчанию — правый ⌘. Внизу экрана появится панель диктовки с волной и таймером.",
               "The default key is right ⌘. The dictation bar with a waveform and timer appears at the bottom of the screen.")
             + real("dictation-bar-large", "Большая панель диктовки: волна и таймер записи", "The large dictation bar: waveform and recording timer", size="narrow")),
            ("Говорите две-три минуты", "Talk for two or three minutes",
             p("Не исправляйте оговорки и не бойтесь пауз. Знаки препинания проговаривать не нужно.",
               "Do not fix slips and do not worry about pauses. You do not need to say the punctuation.")),
            ("Нажмите клавишу ещё раз", "Press the key again",
             p("Весь текст окажется в поле чата. Heardly ничего не пересказывает и не сокращает: убирает только слова-паразиты вроде «ну» и «типа», а «так, значит», возвраты и оговорки остаются. Для чата это не мешает.",
               "All of the text lands in the chat input. Heardly does not shorten or retell anything. It only strips filler words like “um” and “you know”; the “okay, so”, the backtracking and the slips stay. A chat does not mind.")
             + fig("brain-dump-to-plan-dictated", "В поле ввода чата стоит длинный сбивчивый текст про переезд, продиктованный голосом",
                   "A long rambling text about a move, dictated by voice, sits in the chat input", size="mid")),
        ])
        + p("Вот с чего мог бы начаться такой поток:", "Here is how such a stream might begin:")
        + prompt(BD_RU, BD_EN, "Пример потока мыслей", "An example brain dump")

        + h2("history", "2. Если говорили не в чат", "2. If you did not talk into the chat")
        + p("Можно диктовать в Заметки или в любое другое поле. Всё, что вы наговорили, сохраняется в Историю, в раздел «Диктовки»: коротким текстом, без таймкодов. Оттуда текст можно забрать и вставить в чат.",
            "You can dictate into Notes or any other field. Everything you say is saved to History under “Dictations”: as short text, without timecodes. You can take it from there and paste it into the chat.")
        + real("history-dictations", "История, раздел «Диктовки»: список записей за сегодня, у каждой время и текст",
               "History, the “Dictations” section: today's entries, each with a time and its text")
        + p('Каждая запись лежит ещё и обычным текстовым файлом в папке расшифровок, а поиск в Истории ищет по тексту. Подробнее в разделе <a href="../docs/history.html">«История»</a>.',
            'Each entry is also a plain text file in your transcripts folder, and History search looks through the text. More on the <a href="../docs/history.html">History page</a>.')

        + h2("ask", "3. Попросите план", "3. Ask for the plan")
        + p("Допишите запрос над надиктованным текстом или под ним и отправьте. Просите конкретную форму: задачи по срокам и отдельный список неясного.",
            "Add the request above or below the dictated text and send it. Ask for a specific shape: tasks by deadline and a separate list of what is unclear.")
        + prompt(
            "Это мои мысли про переезд, надиктованные голосом. Сделай из них план:\n"
            "1. Задачи по порядку, сгруппированные по срокам: сейчас, в ближайшие две недели, в последние дни.\n"
            "2. Открытые вопросы: что мне нужно решить или узнать, прежде чем делать.\n"
            "3. Что я упомянула вскользь и непонятно, нужно ли.\n"
            "Ничего не придумывай: только то, что есть в тексте. Если срок не назван, так и напиши.",
            "This is my brain dump about a move, dictated by voice. Turn it into a plan:\n"
            "1. Tasks in order, grouped by deadline: now, within two weeks, in the last days.\n"
            "2. Open questions: what I need to decide or find out before doing it.\n"
            "3. What I mentioned in passing and it is unclear whether it matters.\n"
            "Do not invent anything: only what is in the text. If no deadline was given, say so.")
        + fig("brain-dump-to-plan-ask", "В чате отправлено сообщение: просьба сделать план и надиктованный текст про переезд",
              "A message sent in a chat: a request for a plan followed by the dictated text about a move", size="mid")

        + h2("result", "4. Что получится", "4. What you get")
        + p("Пример по тексту выше:", "An example from the text above:")
        + result(
            "<h4>Сейчас</h4><ul><li>Написать хозяйке о выезде: она просила предупредить за месяц, а договор до тридцатого</li><li>Спросить Олега про машину и помощь с вещами</li><li>Спросить у Ани про коробки</li></ul>"
            "<h4>В ближайшие две недели</h4><ul><li>Подключить интернет на новом адресе (другой оператор в доме)</li><li>Померить диван и дверной проём, найти рулетку</li><li>Найти грузчиков, если Олег не сможет</li></ul>"
            "<h4>В последние дни</h4><ul><li>Сфотографировать квартиру перед выездом</li><li>Вернуть залог</li><li>Поменять адрес в банке и в доставке</li></ul>"
            "<h4>Открытые вопросы</h4><ul><li>Какого числа выезд, если договор до тридцатого? От этого зависит дата письма хозяйке</li><li>Диван везём или оставляем?</li><li>Старый интернет отключать самим или это делает оператор?</li></ul>"
            "<h4>Сказано вскользь</h4><ul><li>«Работа»: сколько свободных вечеров до конца месяца? Это влияет на сроки</li></ul>",
            "<h4>Now</h4><ul><li>Write to the landlady about moving out: she asked for a month's notice and the lease ends on the thirtieth</li><li>Ask Oleg about his car and help with the things</li><li>Ask Anna about boxes</li></ul>"
            "<h4>Within two weeks</h4><ul><li>Set up internet at the new address (different provider in the building)</li><li>Measure the sofa and the doorway, find a tape measure</li><li>Find movers if Oleg can't</li></ul>"
            "<h4>In the last days</h4><ul><li>Photograph the flat before leaving</li><li>Get the deposit back</li><li>Change the address at the bank and for deliveries</li></ul>"
            "<h4>Open questions</h4><ul><li>What day do you move out, given the lease ends on the thirtieth? The date of the letter to the landlady depends on it</li><li>Is the sofa coming or staying?</li><li>Do you cancel the old internet yourself or does the provider do it?</li></ul>"
            "<h4>Mentioned in passing</h4><ul><li>“Work”: how many free evenings are left this month? It affects the dates</li></ul>")

        + h2("next", "5. Что спросить дальше", "5. Follow-up prompts")
        + followup("next-ask", "Закрыть вопросы по одному", "Close the questions one by one",
                   "Открытые вопросы удобно разбирать в диалоге, а отвечать на них голосом.",
                   "Open questions are easiest to work through as a dialogue, and you can answer them by voice.",
                   "Задавай мне открытые вопросы по одному. После каждого ответа обновляй план.",
                   "Ask me the open questions one at a time. After each answer, update the plan.")
        + followup("next-list", "Чек-лист для заметок", "A checklist for your notes",
                   "Когда план утверждён, заберите его в то место, где вы ведёте дела.",
                   "Once the plan is settled, move it to where you keep your to-dos.",
                   "Оформи план как чек-лист, одна строка на задачу, срок в скобках. Без вступлений и пояснений.",
                   "Format the plan as a checklist, one line per task, the deadline in brackets. No intro, no commentary.")
        + followup("next-msg", "Сообщение по одному пункту", "A message for one item",
                   "Из любого пункта можно сделать готовый текст.",
                   "Any item can become a ready-to-send text.",
                   "Напиши короткое сообщение хозяйке квартиры: я съезжаю, срок по договору до тридцатого, прошу назвать день передачи ключей. Тон вежливый, без лишних слов.",
                   "Write a short message to my landlady: I am moving out, the lease ends on the thirtieth, please suggest a day for handing over the keys. Polite tone, no extra words.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-check", "Сверяйте числа и имена", "Check numbers and names",
             "Чат берёт сроки и имена из вашего текста, но модель распознавания могла услышать «тридцатого» как «тридцать» или перепутать фамилию. Пробегите глазами исходный текст, прежде чем рассылать что-то по плану. Часто повторяющиеся имена занесите в словарь замен.",
             "The chat takes dates and names from your text, but the recognition model may have misheard a number or a surname. Skim the source text before you send anything based on the plan. Put names you use often into the replacement list."),
            ("tip-mcp", "Чат, подключённый по MCP, диктовки не читает", "A chat connected over MCP does not read dictations",
             "Подключение Heardly к чатам (Pro) отдаёт чату текст звонков, а не диктовок. Диктовку вставьте в чат сами: прямо при диктовке или из Истории.",
             "The Heardly connection to chats (Pro) hands a chat the text of calls, not of dictations. Insert the dictation into the chat yourself: straight away while dictating, or from History."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             "Звук остаётся на Mac, распознавание локальное. Но текст, который вы вставили в чат, уходит провайдеру этого чата. Личные подробности (адреса, суммы, имена) убирайте до отправки, если не хотите, чтобы они туда попали.",
             "Audio stays on your Mac and recognition is local. But the text you paste into a chat goes to that chat's provider. Remove personal details (addresses, amounts, names) before sending if you do not want them to end up there."),
        ])
    ),
}

# ───────────────────────────────────────────── bug-from-call
PAGES["bug-from-call"] = {
    "title_ru": "Баг со звонка: задача с шагами и цитатой и место в коде",
    "title_en": "A bug from a call: an issue with steps and a quote, and a place in the code",
    "lede_ru": "Клиент или тестировщик описывает баг на звонке. Claude Code читает расшифровку через Heardly, пишет задачу с шагами воспроизведения, цитатой и временем, заводит её через ваш GitHub или Linear и ищет подозрительное место в коде.",
    "lede_en": "A client or tester describes a bug on a call. Claude Code reads the transcript through Heardly, writes an issue with repro steps, a quote and a time, files it through your own GitHub or Linear and looks for the suspicious spot in the code.",
    "cat": "engineering", "tools": ["live", "chat", "claude-code"], "minutes": 12, "plan": "pro",
    "cover": "bug-from-call-cover", "thumb": "bug-from-call-thumb",
    "related": ["dictate-prompts", "meeting-memory", "research-synthesis"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac и запись звонка: Zoom, Meet, Telegram, браузер, любое приложение.",
             "Heardly on your Mac and a recorded call: Zoom, Meet, Telegram, a browser tab, any app.", "req"),
            ("Claude Code, запущенный в папке вашего проекта: тогда он видит код и может искать в нём.",
             "Claude Code launched in your project folder, so it can see and search the code.", "req"),
            ("Ваше собственное подключение к GitHub или Linear в Claude Code (MCP-сервер или команда gh). В самом Heardly трекера нет.",
             "Your own GitHub or Linear connection in Claude Code (an MCP server or the gh command). Heardly itself has no tracker.", "req"),
            ("Подписка Pro и включённый переключатель «Живой звонок в чатах»: тогда Claude Code читает звонок сам.",
             "A Pro subscription and the “Live call in chats” switch on, so Claude Code reads the call itself.", "pro"),
            ("Без Pro: скопируйте расшифровку из Истории и вставьте её в Claude Code вместе с тем же запросом.",
             "Without Pro: copy the transcript from History and paste it into Claude Code with the same prompt.", "opt"),
        ])

        + h2("connect", "1. Подключите Heardly к Claude Code", "1. Connect Heardly to Claude Code")
        + p("Подключение делается один раз, для следующих звонков повторять его не нужно. Мы проверяли его на живом сервере только с Claude Code.",
            "You connect once; later calls need no setup. We have verified it on the live server with Claude Code only.")
        + steps([
            ("Включите переключатель в Heardly", "Turn the switch on in Heardly",
             p("Настройки → Система → «Живой звонок в чатах». По умолчанию он выключен, а пока он выключен, чаты звонок не видят.",
               "Settings → System → “Live call in chats”. It is off by default, and while it is off chats cannot see the call.")
             + real("mcp-settings", "Настройки → Система: переключатель «Живой звонок в чатах» включён",
                    "Settings → System: the “Live call in chats” switch is on", size="mid")),
            ("Добавьте сервер в Claude Code", "Add the server to Claude Code",
             p("В терминале выполните <code>claude mcp add --scope user --transport http heardly https://live.heardly.pro/mcp</code>, запустите <code>claude</code>, введите <code>/mcp</code>, выберите heardly и нажмите Authenticate.",
               "In a terminal run <code>claude mcp add --scope user --transport http heardly https://live.heardly.pro/mcp</code>, start <code>claude</code>, type <code>/mcp</code>, pick heardly and choose Authenticate.")
             + real("mcp-claude-code", "Терминал: команда добавления сервера heardly и меню /mcp с пунктом Authenticate",
                    "A terminal: the command that adds the heardly server and the /mcp menu with the Authenticate item", size="mid")),
            ("Сверьте код", "Compare the code",
             p('Откроется браузер с коротким кодом, а на Mac появится окно Heardly с тем же кодом. Нажимайте «Разрешить», только если коды совпали. Подробности — на странице <a href="../docs/mcp-claude.html">«Подключить Claude»</a>.',
               'A browser opens with a short code, and a Heardly window with the same code appears on your Mac. Press “Allow” only if the codes match. Details on the <a href="../docs/mcp-claude.html">Connect Claude page</a>.')),
        ])

        + h2("call", "2. Запишите звонок", "2. Record the call")
        + p("Включите в попапе Heardly «Микрофон» и «Звук приложений», нажмите «Режим реального времени» и предупредите собеседника, что ведёте запись: Heardly в звонок не подключается, и никто не получит уведомления.",
            "In the Heardly panel keep “Microphone” and “App Audio” on, press “Real-time mode” and tell the other person you are recording: Heardly does not join the call, and nobody is notified.")
        + p("Чтобы из расшифровки получилась годная задача, задайте клиенту несколько вопросов вслух. Тогда ответы попадут в расшифровку:",
            "To get a usable issue out of the transcript, ask the client a few questions out loud. That puts the answers into the transcript:")
        + prompt(
            "Под какой учётной записью или ролью это происходит?\n"
            "Что именно вы нажимаете, по шагам?\n"
            "Что вы ожидали увидеть и что видите?\n"
            "В каком браузере или приложении, какой версии?\n"
            "Когда это началось и воспроизводится ли каждый раз?",
            "Which account or role is this happening under?\n"
            "What exactly do you click, step by step?\n"
            "What did you expect to see and what do you see?\n"
            "In which browser or app, which version?\n"
            "When did it start, and does it happen every time?",
            "Что спросить у клиента", "What to ask the client")
        + fig("bug-from-call-call", "Окно живой расшифровки: клиент описывает баг, строки подписаны «Компьютер», ваши вопросы «Я»; две ключевые реплики выделены",
              "The live transcript window: the client describes a bug on lines labelled Computer, your questions on lines labelled Me; two key lines are highlighted")
        + p("Не останавливайте запись раньше времени: остановленный звонок остаётся доступным для вопросов, но в расшифровке не будет того, что сказали после.",
            "Do not stop the recording early: a stopped call stays available for questions, but the transcript will not contain what was said after.")

        + h2("ask", "3. Попросите задачу", "3. Ask for the issue")
        + p("Запустите Claude Code в папке проекта и отправьте запрос. Он просит сначала показать текст задачи, а не заводить её сразу: так вы успеете проверить.",
            "Start Claude Code in the project folder and send the prompt. It asks to show the issue text first instead of filing it at once, so you have time to check it.")
        + prompt(
            "Прочитай последний звонок в Heardly: клиент описывает баг. Составь задачу:\n"
            "1. Заголовок в одну строку.\n"
            "2. Шаги воспроизведения.\n"
            "3. Ожидалось и получилось.\n"
            "4. Окружение, которое названо в звонке.\n"
            "5. Одна цитата клиента с временем из расшифровки.\n"
            "6. «Нужно уточнить»: чего в звонке не сказали. Ничего не додумывай.\n"
            "Сначала покажи мне текст. Когда я подтвержу, создай задачу в Linear через моё подключение.\n"
            "Потом найди в коде этого репозитория место, где это может ломаться, назови файл и функцию и пометь, что это гипотеза.",
            "Read the last call in Heardly: the client describes a bug. Write the issue:\n"
            "1. A one-line title.\n"
            "2. Repro steps.\n"
            "3. Expected and actual result.\n"
            "4. The environment mentioned in the call.\n"
            "5. One client quote with its time from the transcript.\n"
            "6. “To clarify”: what was not said on the call. Do not guess.\n"
            "Show me the text first. Once I confirm, create the issue in Linear through my connection.\n"
            "Then find in this repository the place where it could be breaking, name the file and function, and mark it as a hypothesis.")
        + fig("bug-from-call-term", "Claude Code в терминале: запрос, вызов heardly get_recording_transcript, поиск по коду и вопрос, создавать ли задачу",
              "Claude Code in a terminal: the prompt, a heardly get_recording_transcript call, a code search and a question whether to create the issue")
        + p("Вместо Linear напишите «GitHub Issues в этом репозитории», если у вас подключён GitHub.",
            "Write “GitHub Issues in this repository” instead of Linear if GitHub is what you have connected.")

        + h2("check", "4. Проверьте и создайте задачу", "4. Check it and file the issue")
        + steps([
            ("Сверьте цитату и время", "Check the quote and the time",
             p("Откройте запись в Истории и найдите реплику по времени. Цитата должна совпасть дословно.",
               "Open the recording in History and find the line by its time. The quote has to match word for word.")),
            ("Сравните шаги с тем, что вы сами видели", "Compare the steps with what you saw yourself",
             p("Если можете, воспроизведите баг по этим шагам. Так сразу видно, где задача неточна, а «Нужно уточнить» подскажет, что спросить у клиента дальше.",
               "If you can, reproduce the bug from these steps. That shows right away where the issue is off, and the “To clarify” block tells you what to ask the client next.")),
            ("Подтвердите создание", "Confirm filing",
             p("Ответьте «да»: Claude Code заведёт задачу через ваш коннектор и вернёт номер.",
               "Answer “yes” and Claude Code files the issue through your connector and returns its number.")
             + fig("bug-from-call-issue", "Карточка задачи в трекере: заголовок, шаги, ожидалось и получилось, окружение, цитата клиента со временем, что нужно уточнить",
                   "An issue card in a tracker: title, steps, expected and actual, environment, the client's quote with a time, what to clarify", size="mid")),
        ])

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример: клиент рассказал на звонке про пустой CSV-экспорт. Проект, файлы и номер вымышлены.",
            "An example: a client described an empty CSV export on a call. The project, files and number are made up.")
        + result(
            "<h4>APP-318. CSV-экспорт отчёта пустой для роли «Менеджер» при периоде «Этот месяц»</h4>"
            "<p><b>Шаги:</b> войти как менеджер → открыть отчёт, период «Этот месяц» → «Выгрузить CSV».</p>"
            "<p><b>Ожидалось:</b> файл с 340 строками, как на экране. <b>Получилось:</b> одна строка заголовков.</p>"
            "<p><b>Окружение:</b> под администратором не воспроизводится, началось после обновления во вторник.</p>"
            "<p><b>Со слов клиента:</b> <q>Файл скачивается, а в нём одна строка — заголовки</q> <span class=\"tc\">04:12</span></p>"
            "<p><b>Нужно уточнить:</b> браузер и версию, точную дату начала, пусто ли при других периодах.</p>"
            "<h4>Где искать в коде (гипотеза)</h4>"
            "<ul><li><code>src/reports/export.ts</code>, функция <code>buildCsvRows()</code>: фильтр по роли применяется после пагинации, поэтому у менеджера на странице с остатком строк остаётся пусто. Не проверено, начните с этого места.</li></ul>",
            "<h4>APP-318. CSV export of the report is empty for the “Manager” role with the “This month” period</h4>"
            "<p><b>Steps:</b> sign in as a manager → open the report, period “This month” → “Export CSV”.</p>"
            "<p><b>Expected:</b> a file with 340 rows, as on screen. <b>Actual:</b> one header line.</p>"
            "<p><b>Environment:</b> does not reproduce as an admin, started after Tuesday's update.</p>"
            "<p><b>Client's words:</b> <q>The file downloads and there is only one line in it, the headers</q> <span class=\"tc\">04:12</span></p>"
            "<p><b>To clarify:</b> browser and version, the exact start date, whether other periods are empty too.</p>"
            "<h4>Where to look in the code (a hypothesis)</h4>"
            "<ul><li><code>src/reports/export.ts</code>, function <code>buildCsvRows()</code>: the role filter runs after pagination, so for a manager a page with leftover rows ends up empty. Not verified, start there.</li></ul>",
            "Что напишет Claude Code", "What Claude Code writes")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-test", "Тест, который воспроизводит баг", "A test that reproduces the bug",
                   "Пока клиент не ответил, можно проверить гипотезу кодом.",
                   "While the client has not replied, you can test the hypothesis with code.",
                   "Напиши падающий тест, который воспроизводит этот баг: менеджер, период «Этот месяц», 340 строк. Исправление пока не делай.",
                   "Write a failing test that reproduces this bug: a manager, the “This month” period, 340 rows. Do not fix anything yet.")
        + followup("next-client", "Ответ клиенту", "A reply to the client",
                   "Claude Code уже знает, что в звонке не хватило.",
                   "Claude Code already knows what the call was missing.",
                   "Напиши клиенту короткое сообщение: мы приняли баг, вот номер задачи, и мы просим уточнить браузер и версию и пусто ли при других периодах. Дружелюбно, на «вы».",
                   "Write the client a short message: we have logged the bug, here is the issue number, and we ask for the browser and version and whether other periods are empty too. Friendly tone.")
        + followup("next-more", "Ещё баги из того же звонка", "More bugs from the same call",
                   "В длинном звонке клиенты обычно говорят о нескольких вещах.",
                   "In a long call clients usually mention several things.",
                   "Были ли в звонке ещё жалобы или баги, кроме CSV? Перечисли каждую одной строкой с временем, задачи пока не создавай.",
                   "Were there other complaints or bugs on the call besides the CSV one? List each in one line with its time; do not create issues yet.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-names", "Heardly не знает, кто есть кто", "Heardly does not know who is who",
             "Реплики подписаны по источнику звука: «Я» — ваш микрофон, «Компьютер» — всё, что играет из приложения. Если клиентов трое, все они «Компьютер». Фразу «со слов Анны» Claude Code сможет написать, только если Анну по имени назвали вслух.",
             "Lines are labelled by sound source: “Me” is your microphone, “Computer” is everything playing from the app. If three clients are on the call, all of them are “Computer”. Claude Code can write “according to Anna” only if Anna was named out loud."),
            ("tip-hypothesis", "Место в коде это гипотеза", "The place in the code is a hypothesis",
             "Claude Code ищет по описанию из звонка и по коду, но баг он не воспроизводил. Относитесь к файлу и функции как к подсказке, откуда начать, и проверяйте тестом.",
             "Claude Code searches from the description on the call and from the code, but it did not reproduce the bug. Treat the file and function as a hint about where to start, and check with a test."),
            ("tip-tracker", "Трекер подключаете вы", "You connect the tracker",
             "У Heardly нет интеграции с GitHub, Linear или Jira. Задачу заводит Claude Code через ваше собственное подключение. Если его нет, попросите: «выведи текст задачи, я создам её сам».",
             "Heardly has no GitHub, Linear or Jira integration. Claude Code files the issue through your own connection. If you have none, ask: “print the issue text, I will create it myself”."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук не покидает Mac. Пока включён «Живой звонок в чатах» и идёт запись, текст звонка (не звук) каждые несколько секунд уходит на сервер-посредник Heardly и в подключённый Claude Code. Для чувствительных звонков выключайте переключатель. Файлы проекта, которые читает Claude Code, он отправляет своему провайдеру: учитывайте это для закрытого кода. Подробнее в разделе <a href="../docs/mcp-copilot.html#privacy">о приватности</a>.',
             'Audio never leaves your Mac. While “Live call in chats” is on and a recording is running, the call text (not audio) goes every few seconds to the Heardly relay and to the connected Claude Code. Turn the switch off for sensitive calls. The project files Claude Code reads are sent to its provider: keep that in mind for closed-source code. Details in <a href="../docs/mcp-copilot.html#privacy">the privacy section</a>.'),
        ])
    ),
}

# ───────────────────────────────────────────── voice-messages
PAGES["voice-messages"] = {
    "title_ru": "Письма и сообщения голосом: почта, Slack, Telegram",
    "title_en": "Emails and messages by voice: mail, Slack, Telegram",
    "lede_ru": "Зажмите клавишу, скажите ответ, отпустите: текст окажется в поле, где стоит курсор. Короткие ответы в чате, письма абзацами, переписанный голосом абзац. Распознавание локальное и работает без интернета.",
    "lede_en": "Hold a key, say your reply, let go: the text appears in the field where the cursor is. Short chat replies, emails paragraph by paragraph, a paragraph rewritten by voice. Recognition is local and works offline.",
    "cat": "everyday", "tools": ["dictation", "offline"], "minutes": 7, "plan": "free",
    "cover": "voice-messages-cover", "thumb": "voice-messages-thumb",
    "related": ["dictate-prompts", "brain-dump-to-plan", "meeting-summary"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac. Диктовка бесплатна и без ограничений по времени.",
             "Heardly on your Mac. Dictation is free and has no time limit.", "req"),
            ("Любое приложение с текстовым полем: почта, Slack, Telegram, мессенджер в браузере.",
             "Any app with a text field: mail, Slack, Telegram, a messenger in a browser.", "req"),
            ("Загруженная локальная модель. После загрузки диктовка работает без интернета.",
             "The local model downloaded. After that, dictation works without internet.", "req"),
        ])

        + h2("hold", "1. Настройте «Удержание» для коротких ответов", "1. Set up “Hold” for short replies")
        + p("Для коротких ответов удобнее держать клавишу: зажали, сказали, отпустили, и текст на месте. Для длинных писем лучше «Нажатие»: одно нажатие включает запись, второе выключает.",
            "For short replies it is easier to hold the key: hold it, speak, let go, and the text is in. For long emails “Toggle” is better: one press starts recording, the second stops it.")
        + real("settings-general", "Настройки → Основные: горячая клавиша и переключатель «Активация диктовки при» между «Нажатие» и «Удержание»",
               "Settings → General: the hotkey and the Activation switch between Toggle and Hold", size="mid")
        + p("Настройки → Основные, строка «Активация диктовки при», режим «Удержание». Клавиша по умолчанию — правый ⌘, её можно сменить в строке «Горячая клавиша».",
            "Settings → General, the “Activation” row, “Hold” mode. The default key is right ⌘; change it in the “Hotkey” row.")

        + h2("chat", "2. Ответьте в чате", "2. Reply in a chat")
        + steps([
            ("Поставьте курсор в поле ответа", "Click into the reply field",
             p("Подойдёт Slack, Telegram или мессенджер в браузере: Heardly вставляет текст в любое приложение.",
               "Slack, Telegram or a messenger in a browser all work: Heardly inserts text into any app.")),
            ("Зажмите клавишу и скажите ответ", "Hold the key and say the reply",
             p("Пока клавиша зажата, внизу экрана видна панель с волной. Знаки препинания проговаривать не нужно.",
               "While the key is down, the bar with a waveform is visible at the bottom of the screen. You do not need to say the punctuation.")),
            ("Отпустите клавишу", "Let go of the key",
             p("Текст появится в поле. Прочитайте и отправьте. Если сказали не то, нажмите esc до того, как отпустите клавишу: в поле ничего не попадёт.",
               "The text appears in the field. Read it and send. If you said the wrong thing, press esc before you release the key: nothing is inserted.")
             + fig("voice-messages-chat", "Рабочий чат: вопрос коллеги и ответ, продиктованный голосом, в поле ввода",
                   "A team chat: a colleague's question and the reply dictated by voice in the input box", size="mid")),
        ])
        + prompt("Да, успеваем. Осталась одна правка в оплате, закончу к вечеру.",
                 "Yes, we are. One fix left in checkout, I'll finish by this evening.", "Что сказать", "What to say")

        + h2("mail", "3. Письмо абзацами", "3. An email paragraph by paragraph")
        + p("В длинном письме переключитесь на «Нажатие», нажмите клавишу, скажите абзац и нажмите ещё раз. Следующий абзац диктуйте так же: Heardly смотрит на текст перед курсором, если поле его отдаёт. Если там конец предложения, новая фраза начнётся с заглавной, а если вы остановились посреди фразы, текст продолжится со строчной. Если поле текст не отдаёт (так бывает в терминалах и части веб-форм), фраза начнётся с заглавной.",
            "For a longer email switch to “Toggle”, press the key, say a paragraph and press again. Dictate the next paragraph the same way: Heardly looks at the text before the cursor, if the field exposes it. If a sentence just ended, the new one starts with a capital letter; if you stopped mid-sentence, the text continues in lower case. If the field does not expose its text (terminals and some web forms), the phrase starts with a capital.")
        + prompt("Спасибо за письмо. Первые макеты пришлю в четверг до обеда, остальные в пятницу.",
                 "Thanks for your email. I'll send the first mock-ups on Thursday before lunch and the rest on Friday.",
                 "Что сказать", "What to say")

        + h2("rewrite", "4. Перепишите абзац голосом", "4. Rewrite a paragraph by voice")
        + p("Если абзац получился не таким, выделите его, нажмите клавишу и скажите новую версию. Продиктованный текст заменит выделенный.",
            "If a paragraph came out wrong, select it, press the key and say the new version. The dictated text replaces the selection.")
        + steps([
            ("Выделите абзац", "Select the paragraph", ""),
            ("Нажмите клавишу и скажите новую версию", "Press the key and say the new version",
             fig("voice-messages-select", "Письмо с выделенным абзацем про смету и панель диктовки под окном: идёт запись новой версии",
                 "An email with the paragraph about the estimate selected and the dictation bar below the window: the new version is being recorded", size="mid")),
            ("Остановите запись", "Stop recording",
             p("Выделенное заменится новым текстом. Остальное письмо не изменится.",
               "The selection is replaced by the new text. The rest of the email stays as it was.")),
        ])
        + prompt("По смете: пришлю разбивку по этапам в среду. Созвон не нужен, если вопросов не останется.",
                 "About the estimate: I'll send the breakdown by stage on Wednesday. No call needed unless questions remain.",
                 "Что сказать вместо выделенного", "What to say in place of the selection")

        + h2("quiet", "5. Тишина вокруг и имена", "5. A quiet setting and names")
        + p("Если играет музыка или идёт видео, звук попадает в микрофон вместе с вашей речью и портит распознавание. В Настройки → Диктовка есть строка «Звук других приложений»: «Не трогать», «Ставить на паузу», «Делать тише» или «Выключать звук». Если вы её не меняли, стоит «Выключать звук»: на время записи остальные приложения замолкают, а когда запись закончится, звук возвращается. «Ставить на паузу» останавливает музыку или видео и продолжает с того же места. Если микрофон у вас Bluetooth-гарнитура, которая ещё и играет звук, Heardly вместо тишины снижает громкость.",
            "If music or a video is playing, the sound reaches the microphone together with your voice and hurts recognition. Settings → Dictation has an “Other apps' sound” row: “Leave alone”, “Pause”, “Turn down” or “Silence”. If you have not touched it, “Silence” is on: the other apps go quiet while you record, and the sound comes back when the recording ends. “Pause” stops music or video and resumes from the same spot. If your mic is a Bluetooth headset that also plays the sound, Heardly turns the volume down instead of silencing.")
        + real("settings-dictation", "Настройки → Диктовка: вид диктовки, словарь замен и строка «Звук других приложений»",
               "Settings → Dictation: the dictation view, the replacement list and the “Other apps' sound” row", size="mid")
        + p("Имена коллег и клиентов, которые модель пишет по-разному, занесите в словарь замен: одно правило на строку, «как слышится → как писать».",
            "Names of colleagues and clients that the model keeps spelling differently go into the replacement list: one rule per line, “how it sounds → how to write it”.")
        + real("replacements", "Окно «Словарь замен»: правила в формате «как слышится → как писать»",
               "The “Replacement list” window: rules written as “how it sounds → how to write it”", size="mid")

        + h2("result", "6. Что получится", "6. What you get")
        + p("Письмо, в котором два абзаца надиктованы, а третий переписан голосом:",
            "An email in which two paragraphs were dictated and the third rewritten by voice:")
        + result(
            "<p><b>Тема:</b> Re: Сроки по сайту</p>"
            "<p>Добрый день, Ирина.</p>"
            "<p>Спасибо за письмо. Первые макеты пришлю в четверг до обеда, остальные в пятницу.</p>"
            "<p>По смете: пришлю разбивку по этапам в среду. Созвон не нужен, если вопросов не останется.</p>"
            "<p>Марина</p>",
            "<p><b>Subject:</b> Re: Website timeline</p>"
            "<p>Hello Irina,</p>"
            "<p>Thanks for your email. I'll send the first mock-ups on Thursday before lunch and the rest on Friday.</p>"
            "<p>About the estimate: I'll send the breakdown by stage on Wednesday. No call needed unless questions remain.</p>"
            "<p>Marina</p>",
            "Что в письме", "What the email says")

        + h2("next", "7. Что ещё можно сказать", "7. More things to say")
        + p("Ответы на типичные ситуации, которые удобно диктовать зажатой клавишей:",
            "Replies for typical situations that are easy to dictate with the key held:")
        + followup("next-no", "Вежливо отказаться", "Decline politely",
                   "Короткий отказ не требует правок, если сказать его целиком.",
                   "A short refusal needs no editing if you say it in one go.",
                   "Спасибо, что подумали обо мне. В этом месяце я не успеваю, давайте вернёмся к этому в январе.",
                   "Thank you for thinking of me. I can't take it on this month, let's come back to it in January.")
        + followup("next-move", "Перенести встречу", "Move a meeting",
                   "Хорошо работает в Telegram и Slack, где ответ нужен сразу.",
                   "Works well in Telegram and Slack, where the answer is needed right away.",
                   "Давай перенесём созвон на завтра на три часа дня. Если не подходит, предложи время сам.",
                   "Let's move the call to tomorrow at three in the afternoon. If that doesn't work, suggest a time.")
        + followup("next-confirm", "Подтвердить договорённость", "Confirm an agreement",
                   "Фразу из двух предложений проще сказать, чем напечатать.",
                   "A two-sentence phrase is easier to say than to type.",
                   "Подтверждаю: встречаемся в пятницу в одиннадцать у входа. Если что-то изменится, напишу утром.",
                   "Confirmed: we meet on Friday at eleven at the entrance. If anything changes I'll write in the morning.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-offline", "Без интернета тоже работает", "It works offline too",
             'Модель распознавания хранится на Mac: после загрузки диктовке не нужен интернет, например в самолёте. Каждая диктовка сохраняется в Истории, в разделе «Диктовки». Подробнее — на странице <a href="../docs/history.html">«История»</a>.',
             'The recognition model lives on your Mac: once it is downloaded, dictation needs no internet, for example on a plane. Every dictation is saved in History under “Dictations”. More on the <a href="../docs/history.html">History page</a>.'),
            ("tip-read", "Heardly вставляет сказанное как есть", "Heardly inserts what you said as is",
             "Heardly убирает слова-паразиты вроде «ну» и «эээ» и расставляет знаки препинания, но стиль не переписывает и мысли не правит. Если фраза вышла резкой, скажите её заново мягче: выделите и перепишите голосом, как в шаге 4. Перед отправкой всегда читайте письмо глазами, особенно имена, числа и даты.",
             "Heardly strips filler words like “um” and adds punctuation, but it does not restyle your text or fix your thinking. If a phrase came out blunt, say it again more gently: select it and rewrite it by voice, as in step 4. Always read the email before sending, especially names, numbers and dates."),
            ("tip-mic", "Если волна стоит на месте", "If the wave stays flat",
             'Если волна на панели не двигается, пока вы говорите, Heardly вас не слышит: проверьте микрофон в Настройки → Основные. Буфер обмена Heardly возвращает через полсекунды после вставки, поэтому скопированная ссылка или пароль не пропадут. О приглушении других приложений — на странице <a href="../docs/muffle.html">«Звук других приложений»</a>.',
             'If the wave on the bar does not move while you talk, Heardly does not hear you: check the microphone in Settings → General. Heardly puts the clipboard back half a second after inserting, so a copied link or password is not lost. More on silencing other apps on <a href="../docs/muffle.html">this page</a>.'),
            ("tip-paste", "Текст не вставился, но лежит в буфере", "The text did not go in but sits on the clipboard",
             "Для вставки Heardly нужен доступ в «Универсальном доступе». Без него текст остаётся в буфере обмена: вставьте его через ⌘V и выдайте доступ в Системных настройках. В Истории он сохранится в любом случае.",
             "Heardly needs Accessibility access to insert text. Without it the text stays on the clipboard: paste it with ⌘V and grant the access in System Settings. It is saved to History either way."),
        ])
    ),
}
