# -*- coding: utf-8 -*-
"""Use cases, group B — sales. Facts: see SPEC.md (facts sheet) and the relay playbooks."""
from ucparts import *

PAGES = {}

# ───────────────────────────────────────────── sales-copilot
PAGES["sales-copilot"] = {
    "title_ru": "Подсказки по скрипту продаж во время звонка",
    "title_en": "Script-based hints during a sales call",
    "lede_ru": "Встроенный помощник «Продажи» слушает звонок через Heardly и показывает на экране, какой вопрос задать следующим: про боль, бюджет, того, кто решает. Подсказку можно игнорировать, в ухе ничего не звучит.",
    "lede_en": "The built-in “Sales” assistant listens to the call through Heardly and shows on screen which question to ask next: about the pain, the budget, who decides. You can ignore a hint, and nothing speaks in your ear.",
    "cat": "sales", "tools": ["live", "chat"], "minutes": 10, "plan": "pro",
    "cover": "sales-copilot-cover", "thumb": "sales-copilot-thumb",
    "related": ["own-call-script", "follow-up-email", "custdev-interview"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Heardly на Mac, запись звонка без бота: Zoom, Meet, Telegram, браузер — любое приложение.",
             "Heardly on your Mac and bot-free call recording: Zoom, Meet, Telegram, a browser tab — any app.", "req"),
            ("Heardly 1.9.16 или новее, подписка Pro и Heardly, подключённый к Claude или ChatGPT один раз. Как подключить — на странице <a href=\"../docs/mcp.html\">«Heardly в ChatGPT и Claude»</a>. При входе Heardly на Mac покажет код: сверьте его со страницей и нажмите «Разрешить».",
             "Heardly 1.9.16 or newer, a Pro subscription, and Heardly connected to Claude or ChatGPT once. How to connect is on the <a href=\"../docs/mcp.html\">“Heardly in ChatGPT and Claude”</a> page. When you sign in, Heardly on the Mac shows a code: compare it with the page and press “Allow”.", "pro"),
            ("Второй монитор или окно чата рядом с Zoom: подсказки нужно видеть краем глаза.",
             "A second monitor, or the chat window next to Zoom: you need to see the hints out of the corner of your eye.", "opt"),
        ])

        + h2("setup", "1. Включите чаты в Heardly", "1. Turn on chats in Heardly")
        + steps([
            ("Включите «Живой звонок в чатах»", "Turn on “Live call in chats”",
             p("Откройте Настройки → Система и включите «Живой звонок в чатах». Пока переключатель выключен, чат не видит звонок и помощнику нечего слушать.",
               "Open Settings → System and turn on “Live call in chats”. While the switch is off, the chat cannot see the call and the assistant has nothing to listen to.")
             + real("mcp-settings", "Настройки → Система: переключатель «Живой звонок в чатах» включён",
                    "Settings → System: the “Live call in chats” switch is on")),
        ])

        + h2("start", "2. Запустите помощника на каждого клиента", "2. Start the assistant for each client")
        + p("Включите запись звонка, как обычно: «Микрофон» и «Звук приложений», затем «Режим реального времени». Потом запустите помощника в чате. Делайте это заново на каждый звонок и добавляйте одну строку о клиенте: Heardly не знает имён и не ведёт календарь, поэтому контекст даёте вы.",
            "Start recording the call as usual: “Microphone” and “App Audio”, then “Real-time mode”. Then start the assistant in the chat. Do it again for every call and add one line about the client: Heardly does not know names and has no calendar, so the context comes from you.")
        + steps([
            ("Выберите помощника «Продажи»", "Pick the “Sales” assistant",
             p("В claude.ai и Claude Desktop: меню «+» → Heardly → «Помощник на звонке: Продажи». Названия помощников на русском в любом языке интерфейса. В Claude Code — команда <code>/mcp__heardly__sales</code>. В ChatGPT напишите фразой, как в блоке ниже.",
               "In claude.ai and Claude Desktop: the “+” menu → Heardly → “Помощник на звонке: Продажи” (“Call assistant: Sales”). Assistant names are in Russian whatever the interface language. In Claude Code use the command <code>/mcp__heardly__sales</code>. In ChatGPT write a phrase, like in the block below.")
             + fig("sales-copilot-menu", "Меню «+» в чате: пункт Heardly, в нём список помощников и «Продажи»",
                   "The “+” menu in a chat: the Heardly item and its list of assistants with “Sales”", size="mid")),
            ("Добавьте строку о клиенте", "Add a line about the client",
             p("Текст после названия помощника он читает как дополнение к скрипту: о чём звонок и чего вы хотите добиться. Хватит одной фразы.",
               "The text after the assistant’s name is read as an addition to the script: what the call is about and what you want out of it. One sentence is enough.")
             + prompt("запусти помощника на звонке, продажи. Клиент — Анна, сеть кофеен, пришла с сайта, интересует тариф на 5 человек. Цель — договориться о демо.",
                      "start the call assistant, sales. The client is Anna, a coffee shop chain, came from the website, interested in a plan for 5 people. Goal: book a demo.")
             + prompt("/mcp__heardly__sales Клиент — Анна, сеть кофеен, тариф на 5 человек. Цель — договориться о демо.",
                      "/mcp__heardly__sales The client is Anna, a coffee shop chain, a plan for 5 people. Goal: book a demo.",
                      label_ru="Команда для Claude Code", label_en="Command for Claude Code")),
            ("Убедитесь, что карточка открылась", "Check that the card opened",
             p("В чате появится карточка Heardly Live с репликами звонка. Если её нет, напишите <code>@Heardly</code>. Подсказки будут появляться в этой же карточке, в блоке «Подсказки». В Claude Code (терминал) карточки нет, подсказки смотрите в ленте чата.",
               "A Heardly Live card with the call lines appears in the chat. If it is missing, type <code>@Heardly</code>. Hints show up in the same card, in the “Hints” block. Claude Code (a terminal) has no card, so look for the hints in the chat feed.")
             + real("mcp-copilot", "Карточка Heardly Live с репликами звонка и блоком подсказок",
                    "The Heardly Live card with the call lines and a hints block")),
        ])

        + h2("read", "3. Как читать подсказки", "3. How to read the hints")
        + p("Помощник идёт по скрипту продаж: контакт, ситуация, боль, решение, бюджет и сроки, следующий шаг. Когда клиент назвал цифру, срок, роль или возражение, он предлагает один короткий открытый вопрос. Формат всегда один: таймкод реплики клиента, сам вопрос и строка «Этап · Зачем».",
            "The assistant follows a sales script: contact, situation, pain, decision, budget and timing, next step. When the client names a number, a date, a role or an objection, it offers one short open question. The format is always the same: the timecode of the client’s line, the question itself, and a “Stage · Why” line.")
        + fig("sales-copilot-hint", "Карточка Heardly Live: реплики клиента и подсказка с вопросом и этапом скрипта",
              "The Heardly Live card: the client’s lines and a hint with a question and the script stage")
        + ul([
            ("Подсказка появляется на экране. Смотрите на неё, когда успеваете, и задавайте вопрос своими словами. Не подошла — пропустите.",
             "The hint appears on the screen. Look at it when you can and ask the question in your own words. If it does not fit, skip it."),
            ("Помощник не подсказывает клиенту ответы, не оценивает вас и не ведёт разговор вместо вас.",
             "The assistant does not feed answers to the client, does not grade you and does not run the conversation for you."),
            ("Помощнику велено писать подсказку не чаще, чем раз в 20 секунд, и только если по скрипту есть что уточнить.",
             "The assistant is told to write a hint no more often than once every 20 seconds, and only when the script has something to clarify."),
            ("Возражения помощник разбирает вопросом: на «дорого» подскажет «С чем сравниваете?».",
             "Objections get a question, not a rebuttal: for “too expensive” it suggests “What are you comparing it to?”."),
        ])

        + h2("restart", "4. Если помощник замолчал", "4. If the assistant goes quiet")
        + p("Каждый клиент ограничивает, сколько может длиться один ход ответа. На длинном звонке ход иногда обрывается, и подсказки перестают приходить. Запустите помощника ещё раз: он начнёт с последних реплик и продолжит с того же этапа.",
            "Every client limits how long one reply turn may run. On a long call the turn sometimes gets cut off and the hints stop. Start the assistant again: it begins from the latest lines and continues from the same stage.")
        + fig("sales-copilot-restart", "Ответ помощника оборвался, и в чате написано «запусти помощника снова»",
              "The assistant’s reply was cut off and the chat says “start the assistant again”", size="mid")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример по 25-минутному звонку с кофейней. Вы видели подсказки по ходу разговора, а когда нажали «Стоп», помощник написал в чат, что по скрипту не закрыто.",
            "An example from a 25-minute call with a coffee shop chain. You saw hints as the conversation went on, and when you pressed Stop the assistant wrote in the chat what was left open in the script.")
        + result(
            "<h4>Подсказки по ходу звонка</h4><ul>"
            "<li><span class=\"tc\">03:20</span> ▸ Спроси: Во сколько вам обходится одна потерянная заявка?<br><i>Этап: Боль · оценить цену проблемы</i></li>"
            "<li><span class=\"tc\">11:55</span> ▸ Спроси: Что происходит с заявкой, которую вечером никто не увидел?<br><i>Этап: Боль · понять последствия</i></li>"
            "<li><span class=\"tc\">17:30</span> ▸ Спроси: Кто, кроме вас, участвует в решении?<br><i>Этап: Решение · найти того, кто решает</i></li></ul>"
            "<h4>После «Стоп»</h4><p>Звонок закончен. По скрипту не закрыто:</p><ul>"
            "<li>Бюджет не назван</li><li>Дата следующего шага не зафиксирована</li></ul>",
            "<h4>Hints during the call</h4><ul>"
            "<li><span class=\"tc\">03:20</span> ▸ Ask: What does one lost request cost you?<br><i>Stage: Pain · put a price on the problem</i></li>"
            "<li><span class=\"tc\">11:55</span> ▸ Ask: What happens to a request nobody saw in the evening?<br><i>Stage: Pain · understand the consequences</i></li>"
            "<li><span class=\"tc\">17:30</span> ▸ Ask: Who besides you is part of the decision?<br><i>Stage: Decision · find who decides</i></li></ul>"
            "<h4>After Stop</h4><p>The call is over. Not closed from the script:</p><ul>"
            "<li>No budget named</li><li>No date set for the next step</li></ul>",
            title_ru="Что показал помощник", title_en="What the assistant showed")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-open", "Что осталось открытым", "What is still open",
                   "Если звонок закончился, а помощник замолчал, спросите прямо. Ответ подскажет, о чём писать клиенту.",
                   "If the call has ended and the assistant is quiet, just ask. The answer tells you what to write to the client.",
                   "Что из скрипта продаж мы не закрыли на этом звонке? По каждому пункту — реплика клиента с таймкодом.",
                   "What from the sales script did we not close on this call? For each item, the client’s line with a timecode.")
        + followup("next-obj", "Какие были возражения", "Which objections came up",
                   "Полезно перед письмом клиенту и перед следующим звонком.",
                   "Useful before the email to the client and before the next call.",
                   "Какие возражения прозвучали на звонке? Приведи слова клиента и время реплики, и скажи, что я ответил.",
                   "Which objections came up on the call? Quote the client and give the time of the line, and say what I answered.")
        + p('Письмо клиенту после звонка — в разборе <a href="follow-up-email.html">«Письмо и заметка в CRM после звонка»</a>.',
            'The email to the client after the call is in <a href="follow-up-email.html">“A follow-up email and a CRM note after the call”</a>.')

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-script", "Встроенный скрипт — пример", "The built-in script is an example",
             "Готовый скрипт общий: контакт, ситуация, боль, решение, бюджет и сроки, следующий шаг, ответы на возражения вопросом, цену не называть до этапа «Бюджет и сроки», если клиент не спросил сам. Если ваш процесс другой, сохраните свой скрипт: <a href=\"own-call-script.html\">как это сделать</a>.",
             "The ready-made script is generic: contact, situation, pain, decision, budget and timing, next step, objections answered with a question, no price before the budget stage unless the client asks. If your process is different, save your own script: <a href=\"own-call-script.html\">here is how</a>."),
            ("tip-delay", "Подсказка приходит с задержкой", "Hints arrive with a delay",
             "Heardly показывает фразу, когда человек её закончил, и только потом чат решает, нужна ли подсказка. Между словом клиента и подсказкой проходит пауза, так что мгновенной реакции на возражение ждать не стоит. Помощник слушает звонок всё время, и на долгих звонках это может расходовать лимит вашей подписки на чат.",
             "Heardly shows a phrase once the person has finished it, and only then does the chat decide whether a hint is needed. There is a pause between the client’s words and the hint, so do not expect an instant reaction to an objection. The assistant listens for the whole call, and on long calls that can use up your chat subscription’s limit."),
            ("tip-verified", "Что проверено", "What is verified",
             "На живом сервере проверен только Claude Code. Меню «+» в claude.ai и Claude Desktop и запуск фразой в ChatGPT собраны по справке клиентов: пункты в вашей версии могут называться иначе. Если подсказки приходят не на том языке, добавьте в строку о клиенте, на каком языке писать.",
             "Only Claude Code is verified on the live server. The “+” menu in claude.ai and Claude Desktop and starting by phrase in ChatGPT follow the clients’ own help, so items in your version may be named differently. If hints come in the wrong language, say in the client line which language to use."),
            ("tip-privacy", "Что уходит в интернет и кому сказать", "What goes online and who to tell",
             'Звук не покидает Mac. Пока включён «Живой звонок в чатах», текст звонка раз в одну-две секунды уходит на сервер-посредник Heardly и в подключённый чат. Для чувствительных звонков выключите переключатель. Предупредите клиента, что вы записываете разговор: Heardly никого об этом не уведомляет. Подробнее — в разделе <a href="../docs/mcp-copilot.html#privacy">о приватности</a>.',
             'Audio never leaves your Mac. While “Live call in chats” is on, the call text goes to the Heardly relay and the connected chat every second or two. Turn the switch off for sensitive calls. Tell the client you are recording: Heardly notifies nobody. Details are in <a href="../docs/mcp-copilot.html#privacy">the privacy section</a>.'),
        ])
    ),
}

# ───────────────────────────────────────────── own-call-script
_SCRIPT_RU = """Цель звонка: за 30 минут договориться, что мы настраиваем в первые две недели, и кто со стороны клиента за это отвечает.

Этапы и обязательные вопросы:
1. Приветствие и цель. Поздороваться, уточнить, сколько у клиента времени, назвать план звонка.
2. Что уже настроено. Какие инструменты клиент уже использует, кто ими пользуется, что работает плохо.
3. Главная задача на две недели. С чего начать, чтобы клиент увидел результат. Спросить, как он поймёт, что получилось.
4. Ответственные. Кто со стороны клиента даёт доступы, кто принимает результат, кто на связи ежедневно.
5. Риски. Что может задержать запуск: доступы, согласования, отпуска, сезонная нагрузка.
6. Следующий шаг. Договориться о дате следующего созвона и о том, что клиент делает до неё.

Правила:
- Один вопрос за раз.
- Если клиент называет задачу без срока, уточнить срок.
- Если называет «мы», уточнить, кто именно.
- Цены и условия договора на этом звонке не обсуждаем."""

_SCRIPT_EN = """Goal of the call: in 30 minutes agree what we set up in the first two weeks and who on the client’s side owns it.

Stages and required questions:
1. Greeting and goal. Say hello, ask how much time the client has, state the plan for the call.
2. What is already set up. Which tools the client already uses, who uses them, what works badly.
3. The main task for two weeks. Where to start so the client sees a result. Ask how they will know it worked.
4. Owners. Who on the client’s side gives access, who accepts the result, who is available every day.
5. Risks. What could delay the launch: access, approvals, holidays, seasonal load.
6. Next step. Agree on the date of the next call and what the client does before it.

Rules:
- One question at a time.
- If the client names a task without a date, ask for the date.
- If they say “we”, ask who exactly.
- We do not discuss prices or contract terms on this call."""

PAGES["own-call-script"] = {
    "title_ru": "Свой скрипт звонка: помощник ведёт вас по вашим этапам",
    "title_en": "Your own call script: the assistant follows your stages",
    "lede_ru": "Сохраните скрипт онбординга, первой консультации или поддержки одной фразой в чате. Он появится в списке помощников и на звонке будет подсказывать вопросы именно по вашим этапам.",
    "lede_en": "Save a script for onboarding, a first consultation or support with one phrase in the chat. It shows up in the assistants list and on the call suggests questions from your own stages.",
    "cat": "sales", "tools": ["chat"], "minutes": 10, "plan": "pro",
    "cover": "own-call-script-cover", "thumb": "own-call-script-thumb",
    "related": ["sales-copilot", "custdev-interview", "hiring-interview"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Текст скрипта: этапы звонка и обязательные вопросы. Можно набросать за пять минут, ниже есть пример.",
             "The text of your script: the stages of the call and the required questions. You can sketch one in five minutes, there is an example below.", "req"),
            ("Heardly 1.9.16 или новее, подписка Pro и Heardly, подключённый к Claude или ChatGPT. Подключение — на странице <a href=\"../docs/mcp.html\">«Heardly в ChatGPT и Claude»</a>.",
             "Heardly 1.9.16 or newer, a Pro subscription, and Heardly connected to Claude or ChatGPT. Connecting is covered on the <a href=\"../docs/mcp.html\">“Heardly in ChatGPT and Claude”</a> page.", "pro"),
            ("Включённый переключатель «Живой звонок в чатах» в Настройки → Система, когда дойдёте до звонка.",
             "The “Live call in chats” switch on in Settings → System when you get to the call.", "req"),
        ])

        + h2("write", "1. Напишите скрипт", "1. Write the script")
        + p("Хороший скрипт короткий и конкретный: цель звонка, нумерованные этапы, под каждым обязательные вопросы, в конце несколько правил. Помощник сверяет звонок с этим текстом и подсказывает, что ещё не спросили.",
            "A good script is short and concrete: the goal of the call, numbered stages, required questions under each, and a few rules at the end. The assistant checks the call against this text and points out what has not been asked yet.")
        + prompt(
            "сохрани мой скрипт «Онбординг клиента»\n\n" + _SCRIPT_RU,
            "save my script “Client onboarding”\n\n" + _SCRIPT_EN,
            label_ru="Запрос со скриптом", label_en="Prompt with a script")
        + ul([
            ("Название — до 60 знаков, в одну строку, без прямых кавычек, фигурных скобок и обратных апострофов, с буквой или цифрой. По названию скрипт потом находят и запускают.",
             "The title is up to 60 characters, on one line, with no straight double quotes, curly braces or backticks, and with a letter or a digit. The script is found and started by its title later."),
            ("Текст — до 12 000 знаков, меньше 20 знаков Heardly не примет. Всего можно хранить до 20 своих скриптов.",
             "The text is up to 12,000 characters; under 20 characters is not accepted. You can keep up to 20 of your own scripts."),
            ("Не кладите в скрипт пароли, закрытые цены и персональные данные клиентов: скрипт хранится на сервере-посреднике Heardly за вашим аккаунтом.",
             "Do not put passwords, confidential prices or clients’ personal data in a script: it is stored on the Heardly relay under your account."),
        ])

        + h2("save", "2. Сохраните его в чате", "2. Save it in the chat")
        + p("Отправьте запрос выше в чат с подключённым Heardly. Чат вызовет инструмент <code>save_call_script</code>, и скрипт сохранится.",
            "Send the prompt above to a chat with Heardly connected. The chat calls the <code>save_call_script</code> tool and the script is saved.")
        + fig("own-call-script-save", "Запрос «сохрани мой скрипт Онбординг клиента» со списком этапов и подтверждение сохранения",
              "The request “save my script Client onboarding” with a list of stages and the saved confirmation", size="mid")

        + h2("list", "3. Найдите его в списке и запустите", "3. Find it in the list and run it")
        + steps([
            ("Проверьте список", "Check the list",
             p("Спросите чат, какие помощники есть. В списке будут встроенные помощники («Продажи», «CustDev», «Расшивка и интервью», «Саммари звонка» и другие) и ваш скрипт.",
               "Ask the chat which assistants you have. The list shows the built-in assistants and your script. The built-in names are in Russian: Продажи is Sales, Расшивка и интервью is Interview, Саммари звонка is the call summary.")
             + prompt("какие у меня есть помощники на звонке?", "which call assistants do I have?")
             + fig("own-call-script-list", "Список помощников: шесть встроенных и ваш скрипт «Онбординг клиента»",
                   "The list of assistants: six built-in ones and your script “Client onboarding”")),
            ("Включите запись и запустите скрипт", "Start recording and run the script",
             p("Начните запись звонка в Heardly, затем запустите помощника по названию скрипта. В Claude Code и claude.ai он ещё и появится в списке команд: имя строится из названия, «Онбординг клиента» превращается в <code>own-онбординг-клиента</code> (до 40 знаков).",
               "Start recording the call in Heardly, then start the assistant by the script’s title. In Claude Code and claude.ai it also shows up in the command list: the name is built from the title, so “Client onboarding” becomes <code>own-client-onboarding</code> (up to 40 characters).")
             + prompt("запусти помощника на звонке, Онбординг клиента. Клиент — студия «Лоскут», первый звонок после оплаты.",
                      "start the call assistant, Client onboarding. The client is Loskut studio, first call after payment.")
             + fig("own-call-script-commands", "Список команд Heardly в Claude Code: встроенные и команда своего скрипта",
                   "The Heardly command list in Claude Code: the built-in ones and the command of your own script", size="mid")),
            ("Следите за подсказками", "Watch the hints",
             p("Работает так же, как встроенный «Продажи»: на экране появляется один вопрос и этап скрипта, а по команде «стоп» или когда запись закончилась, помощник перечисляет, что по скрипту осталось незакрытым. Подробнее о подсказках — в разборе <a href=\"sales-copilot.html\">«Подсказки по скрипту продаж во время звонка»</a>.",
               "It works the same as the built-in Sales assistant: one question and the script stage appear on screen, and when the recording ends the assistant lists what was left unclosed. More about the hints in <a href=\"sales-copilot.html\">“Script-based hints during a sales call”</a>.")),
        ])

        + h2("edit", "4. Обновите или удалите", "4. Update or delete")
        + p("Скрипт сохраняется под названием. Если отправить новый текст с тем же названием, он заменит прежний, а число скриптов не вырастет. Проверьте результат списком. Чтобы удалить, назовите скрипт: чат вызовет <code>delete_call_script</code>. Встроенных помощников удалить нельзя.",
            "A script is saved under its title. If you send new text with the same title, it replaces the old one and the count does not grow. Check the result in the list. To delete, name the script: the chat calls <code>delete_call_script</code>. Built-in assistants cannot be deleted.")
        + prompt("обнови мой скрипт «Онбординг клиента»: добавь в этап 5 вопрос «Кто согласует доступы на их стороне?»\n\n[вставьте весь текст скрипта целиком]",
                 "update my script “Client onboarding”: add to stage 5 the question “Who approves access on their side?”\n\n[paste the whole script text]",
                 label_ru="Обновить", label_en="Update")
        + prompt("удали мой скрипт «Онбординг клиента»", "delete my script “Client onboarding”",
                 label_ru="Удалить", label_en="Delete")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример подсказок по скрипту выше на первом звонке с новым клиентом:",
            "An example of hints from the script above on a first call with a new client:")
        + result(
            "<h4>Подсказки по скрипту «Онбординг клиента»</h4><ul>"
            "<li><span class=\"tc\">04:18</span> ▸ Спроси: Кто у вас отвечает за выгрузку и кому передавать результат?<br><i>Этап: Ответственные · назвать человека</i></li>"
            "<li><span class=\"tc\">09:40</span> ▸ Спроси: Как вы поймёте, что за две недели получилось?<br><i>Этап: Главная задача · договориться о критерии</i></li>"
            "<li><span class=\"tc\">15:05</span> ▸ Спроси: Что может задержать запуск на вашей стороне?<br><i>Этап: Риски · найти блокеры</i></li></ul>"
            "<h4>После «Стоп»</h4><p>Звонок закончен. По скрипту не закрыто:</p><ul><li>Дата следующего созвона не названа</li></ul>",
            "<h4>Hints from the “Client onboarding” script</h4><ul>"
            "<li><span class=\"tc\">04:18</span> ▸ Ask: Who owns the export, and who should get the result?<br><i>Stage: Owners · name a person</i></li>"
            "<li><span class=\"tc\">09:40</span> ▸ Ask: How will you know the two weeks worked?<br><i>Stage: Main task · agree on a criterion</i></li>"
            "<li><span class=\"tc\">15:05</span> ▸ Ask: What could delay the launch on your side?<br><i>Stage: Risks · find blockers</i></li></ul>"
            "<h4>After Stop</h4><p>The call is over. Not closed from the script:</p><ul><li>The date of the next call was not named</li></ul>",
            title_ru="Что показал помощник", title_en="What the assistant showed")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-draft", "Набросать скрипт с чатом", "Draft a script with the chat",
                   "Нет готового скрипта? Попросите чат собрать его из того, как вы обычно ведёте такие звонки, а потом сохраните.",
                   "No script yet? Ask the chat to build one from how you usually run such calls, then save it.",
                   "Помоги составить скрипт первой консультации для студии дизайна интерьеров: 5–6 этапов, под каждым 2 обязательных вопроса, в конце 3 правила. Текст не длиннее 3000 знаков.",
                   "Help me write a first-consultation script for an interior design studio: 5–6 stages, 2 required questions under each, 3 rules at the end. No longer than 3,000 characters.")
        + followup("next-compare", "Сверить звонок со скриптом", "Check a call against the script",
                   "После звонка можно спросить, что из скрипта осталось незакрытым, и получить цитаты.",
                   "After the call you can ask what from the script is still open and get quotes.",
                   "Сверь последний звонок со скриптом «Онбординг клиента»: по каждому этапу — что выяснили и в каком месте (таймкод), что осталось открытым.",
                   "Check the last call against the “Client onboarding” script: for each stage, what we found out and where (timecode), and what stayed open.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-short", "Хватит короткого скрипта", "A short script is enough",
             "Пять-семь этапов и по два вопроса на этап — достаточно. Правила в конце («один вопрос за раз», «цену не обсуждаем») уходят помощнику вместе с этапами, и он их учитывает. 12 000 знаков — только верхний предел.",
             "Five to seven stages with two questions each is plenty. The rules at the end (“one question at a time”, “we do not discuss prices”) go to the assistant together with the stages, and it takes them into account. 12,000 characters is only the upper limit."),
            ("tip-team", "Скрипты привязаны к аккаунту", "Scripts belong to the account",
             "Скрипт видят чаты, где вы вошли под этим же аккаунтом. Общих рабочих пространств для команды пока нет: если скрипт нужен нескольким менеджерам, им нужен общий аккаунт.",
             "Chats where you are signed in under the same account see the script. There are no shared team workspaces yet: if several managers need one script, they need a shared account."),
            ("tip-limits", "Нет файла со скриптом", "There is no script file",
             "Файла со скриптом нет: он хранится на сервере-посреднике, а не на вашем Mac. Копию текста держите у себя, чтобы править его и заново отправлять в чат.",
             "There is no script file: it is stored on the relay, not on your Mac. Keep a copy of the text yourself so you can edit it and send it to the chat again."),
            ("tip-verified", "Что проверено", "What is verified",
             "Лимиты (20 скриптов, 12 000 знаков), сохранение под названием и удаление взяты из кода сервера-посредника. На живом сервере проверен только Claude Code, а как команда своего скрипта выглядит в вашем клиенте, зависит от клиента. Звук не покидает Mac, а текст звонка во время подсказок уходит на сервер-посредник и в чат. Предупредите собеседника о записи.",
             "The limits (20 scripts, 12,000 characters), saving under a title and deleting are taken from the relay code. Only Claude Code is verified on the live server, and how the command for your own script looks in your client depends on the client. Audio never leaves your Mac, but during hints the call text goes to the relay and the chat. Tell the other person about the recording."),
        ])
    ),
}

# ───────────────────────────────────────────── follow-up-email
PAGES["follow-up-email"] = {
    "title_ru": "Письмо клиенту и заметка в CRM через пять минут после звонка",
    "title_en": "A follow-up email and a CRM note five minutes after the call",
    "lede_ru": "Звонок закончился: чат читает его и пишет письмо с договорённостями и сроками и отдельную заметку для CRM. Вам остаётся проверить и отправить.",
    "lede_en": "The call has ended: the chat reads it and writes an email with the agreements and dates, plus a separate note for your CRM. You only check and send.",
    "cat": "sales", "tools": ["chat"], "minutes": 5, "plan": "pro",
    "cover": "follow-up-email-cover", "thumb": "follow-up-email-thumb",
    "related": ["meeting-summary", "proposal-from-call", "sales-copilot"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Записанный в Heardly звонок и любой ИИ-чат. Без Pro расшифровку вставляют в чат сами, это описано в шаге 2.",
             "A call recorded in Heardly and any AI chat. Without Pro you paste the transcript into the chat yourself, as described in step 2.", "req"),
            ("Heardly, подключённый к Claude или ChatGPT: чат сам читает последний звонок. Подключение — <a href=\"../docs/mcp.html\">на странице про чаты</a>.",
             "Heardly connected to Claude or ChatGPT: the chat reads the last call itself. Connecting is <a href=\"../docs/mcp.html\">on the chats page</a>.", "pro"),
            ("Для записи заметки прямо в CRM: коннектор вашей CRM, добавленный в самом чате. У Heardly своей синхронизации с CRM нет.",
             "To save the note straight into your CRM: your CRM’s connector added in the chat itself. Heardly has no CRM sync of its own.", "opt"),
            ("Пара ваших прошлых писем, чтобы чат повторил ваш тон.",
             "A couple of your earlier emails so the chat copies your tone.", "opt"),
        ])

        + h2("get", "1. Остановите запись и дайте чату звонок", "1. Stop the recording and give the chat the call")
        + p("Нажмите «Стоп». Запись сразу сохранится в Историю, в раздел «Звонки и встречи». Чат получит текст двумя способами.",
            "Press Stop. The recording is saved to History under “Calls and meetings” right away. The chat can get the text in two ways.")
        + h3("get-paste", "Вариант А. Вставить расшифровку", "Option A. Paste the transcript")
        + p("Откройте запись в Истории, нажмите «Копировать» и вставьте текст в чат вместе с запросом из шага 2. Работает в любом чате.",
            "Open the recording in History, press Copy and paste the text into a chat together with the prompt from step 2. Works in any chat.")
        + real("history-calls", "История, раздел «Звонки и встречи»: запись звонка с расшифровкой и кнопкой «Копировать»",
               "History, Calls and meetings: a call recording with a transcript and the Copy button")
        + h3("get-mcp", "Вариант Б. Чат читает звонок сам", "Option B. The chat reads the call itself")
        + p("Если Heardly подключён к чату, текст копировать не нужно: напишите <code>@Heardly</code> и запрос. Для чата Heardly хранит три последних звонка.",
            "If Heardly is connected to the chat, there is nothing to copy: type <code>@Heardly</code> and the prompt. Heardly keeps the last three calls for the chat.")

        + h2("ask", "2. Попросите письмо и заметку", "2. Ask for the email and the note")
        + steps([
            ("Отправьте запрос", "Send the prompt",
             p("Чем конкретнее структура, тем меньше правок. Попросите письмо и заметку отдельно: у них разные читатели.",
               "The more specific the structure, the fewer the edits. Ask for the email and the note separately: they have different readers.")
             + prompt(
                 "@Heardly напиши follow-up по последнему звонку.\n\n"
                 "Письмо клиенту: тема, обращение по имени, итоги в трёх пунктах, кто что делает и к какому сроку, один вопрос на следующую встречу. Коротко, без вступлений, на «вы».\n"
                 "Заметка для CRM: потребность, бюджет, срок решения, кто принимает решение, возражения, следующий шаг с датой.\n\n"
                 "Имена, цифры и сроки бери только из звонка. Чего клиент не назвал, пиши «не названо».",
                 "@Heardly write a follow-up for the last call.\n\n"
                 "Email to the client: subject line, greeting by name, three takeaways, who does what by when, one question for the next meeting. Short, no preamble, polite and direct.\n"
                 "CRM note: need, budget, decision date, who decides, objections, next step with a date.\n\n"
                 "Take names, numbers and dates only from the call. Where the client did not say, write “not named”.")
             + fig("follow-up-email-ask", "Запрос на письмо и заметку в чате с Heardly и ответ с двумя блоками: письмо и заметка в CRM",
                   "A request for an email and a note in a chat with Heardly, and a reply with two blocks: the email and the CRM note")),
            ("Добавьте свой тон", "Add your tone",
             p("Если письмо звучит не как вы, вставьте в чат два-три своих прошлых письма. Это текст из вашей почты, и он уйдёт в чат, поэтому берите письма без чужих данных.",
               "If the email does not sound like you, paste two or three of your earlier emails into the chat. That text comes from your mail and goes to the chat, so pick emails without other people’s data.")
             + prompt("Перепиши письмо в моём тоне. Вот три моих прошлых письма:\n\n[вставьте письма]",
                      "Rewrite the email in my tone. Here are three of my earlier emails:\n\n[paste the emails]")),
        ])

        + h2("check", "3. Проверьте сроки и отправьте", "3. Check the dates and send")
        + p("Письмо обещает сроки от вашего имени, поэтому сверьте их со звонком. Попросите чат показать реплику, откуда взят срок: рядом будет время, и по нему запись легко открыть в Истории.",
            "The email promises dates in your name, so check them against the call. Ask the chat to show the line a date came from: it comes with a time, and the time lets you find it in History.")
        + fig("follow-up-email-check", "Чат показывает реплику с таймкодом, откуда взят срок «до среды»",
              "The chat shows the line with a timecode that the “by Wednesday” date came from", size="mid")
        + p("Heardly и чат письмо не отправляют. Скопируйте текст в свою почту, поправьте и отправьте сами. Если в чате подключена ваша почта, можно попросить создать черновик, но и тогда читайте его перед отправкой.",
            "Neither Heardly nor the chat sends the email. Copy the text into your mail, adjust it and send it yourself. If your mail is connected in the chat you can ask for a draft, but still read it before sending.")

        + h2("crm", "4. Положите заметку в CRM", "4. Put the note in your CRM")
        + steps([
            ("Через копирование", "By copying",
             p("Самый простой путь: скопируйте заметку из чата и вставьте в карточку клиента. Он работает с любой CRM и с таблицей.",
               "The simplest way: copy the note from the chat and paste it into the client’s record. It works with any CRM and with a spreadsheet.")),
            ("Через ваш коннектор", "Through your own connector",
             p("Если в Claude или ChatGPT вы сами подключили коннектор своей CRM, чат запишет заметку в карточку. Это работа вашего коннектора, не Heardly: что он умеет и какие права просит, смотрите в его настройках. Чат обычно спрашивает разрешение на запись, и запрос стоит прочитать.",
               "If you have connected your CRM’s connector in Claude or ChatGPT yourself, the chat can write the note to the record. That is your connector’s work, not Heardly’s: what it can do and which permissions it asks for are in its settings. The chat usually asks for permission to write, and the request is worth reading.")
             + prompt("Положи заметку для CRM в карточку компании «Лоскут». Если такой карточки нет, ничего не создавай и скажи мне.",
                      "Put the CRM note on the Loskut company record. If there is no such record, create nothing and tell me.")
             + fig("follow-up-email-crm", "Чат записывает заметку в карточку компании через коннектор CRM и сообщает, что письмо осталось черновиком",
                   "The chat writes the note to the company record through a CRM connector and says the email stayed a draft", size="mid")),
        ])

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример по звонку с интернет-магазином «Лоскут» (вымышленный клиент):",
            "An example from a call with an online store called Loskut (a fictional client):")
        + result(
            "<h4>Письмо</h4><p><b>Тема:</b> Итоги звонка и следующие шаги</p>"
            "<p>Анна, добрый день. Спасибо за разговор. Фиксирую, о чём договорились:</p>"
            "<ul><li>Начинаем с корзины на мобильных: сейчас она не открывается на iPhone <span class=\"tc\">06:41</span></li>"
            "<li>Я пришлю предложение с двумя вариантами до среды <span class=\"tc\">21:07</span></li>"
            "<li>С вашей стороны: выгрузка каталога от бухгалтера, к пятнице <span class=\"tc\">22:31</span></li></ul>"
            "<p>Один вопрос к нашей следующей встрече: кто, кроме вас, подтверждает бюджет?</p>"
            "<h4>Заметка в CRM</h4><ul><li><b>Потребность:</b> корзина не работает на iPhone, теряются заказы</li>"
            "<li><b>Бюджет:</b> не назван</li><li><b>Кто решает:</b> не названо</li>"
            "<li><b>Возражения:</b> нет</li><li><b>Следующий шаг:</b> предложение до среды, выгрузка каталога до пятницы</li></ul>",
            "<h4>Email</h4><p><b>Subject:</b> Call recap and next steps</p>"
            "<p>Hi Anna, thanks for the conversation. Here is what we agreed:</p>"
            "<ul><li>We start with the mobile cart: it does not open on iPhones right now <span class=\"tc\">06:41</span></li>"
            "<li>I will send a proposal with two options by Wednesday <span class=\"tc\">21:07</span></li>"
            "<li>On your side: the catalogue export from your accountant, by Friday <span class=\"tc\">22:31</span></li></ul>"
            "<p>One question for our next meeting: who besides you signs off on the budget?</p>"
            "<h4>CRM note</h4><ul><li><b>Need:</b> cart broken on iPhone, orders are lost</li>"
            "<li><b>Budget:</b> not named</li><li><b>Decision maker:</b> not named</li>"
            "<li><b>Objections:</b> none</li><li><b>Next step:</b> proposal by Wednesday, catalogue export by Friday</li></ul>",
            title_ru="Что ответил чат", title_en="What the chat replied")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-short", "Короче и мягче", "Shorter and softer",
                   "Первый вариант почти всегда можно ужать.",
                   "The first version can almost always be tightened.",
                   "Сократи письмо вдвое, оставь только договорённости и срок. Тон мягче, без «фиксирую».",
                   "Cut the email in half, keep only the agreements and the date. Softer tone, no “Here is what we agreed”.")
        + followup("next-promises", "Что я пообещал", "What I promised",
                   "Перед отправкой проверьте, что в письме не потеряно ни одного вашего обещания.",
                   "Before sending, check that none of your promises got lost from the email.",
                   "Какие обещания дал я на этом звонке? Список с цитатой и временем реплики. Есть ли среди них то, чего нет в письме?",
                   "What promises did I make on this call? A list with a quote and the time of each line. Is anything missing from the email?")
        + followup("next-proposal", "Перейти к предложению", "Move on to a proposal",
                   "Если клиент ждёт цифр, предложение собирается из того же звонка. Об этом — <a href=\"proposal-from-call.html\">отдельный разбор</a>.",
                   "If the client is waiting for numbers, a proposal can be built from the same call. That has <a href=\"proposal-from-call.html\">its own walkthrough</a>.",
                   "Сделай из этого звонка коммерческое предложение. Цены только из price.md.",
                   "Make a commercial proposal from this call. Prices only from price.md.")

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-names", "Heardly не знает имени клиента", "Heardly does not know the client’s name",
             "Heardly подписывает реплики по источнику звука: «Я» — микрофон, «Компьютер» — собеседники. Имена и название компании чат берёт из того, что прозвучало на звонке. Если клиента не назвали по имени, напишите его в запросе: «клиент — Анна, магазин Лоскут».",
             "Heardly labels lines by the source of the sound: “Me” is the microphone, “Computer” is everyone else. The chat takes names and the company from what was said on the call. If the client was never named, put it in the prompt: “the client is Anna, the Loskut store”."),
            ("tip-empty", "Пусть пишет «не названо»", "Let it write “not named”",
             "Если не запретить додумывать, чат может «вспомнить» бюджет или срок, которых не было. Фраза «чего клиент не назвал, пиши „не названо“» из запроса выше защищает от этого, и такие пустые поля становятся вопросами к следующему звонку.",
             "If you do not forbid guessing, a chat may “remember” a budget or a date that never came up. The “where the client did not say, write ‘not named’” line from the prompt above guards against it, and those empty fields become questions for the next call."),
            ("tip-crm", "CRM и почта — не часть Heardly", "CRM and mail are not part of Heardly",
             "Heardly ничего не пишет в CRM и не отправляет писем, не знает ваш календарь и участников. Всё это делают коннекторы, которые вы подключили в чате сами. Без них путь один: копировать и вставлять.",
             "Heardly writes nothing into a CRM, sends no emails and does not know your calendar or participants. All of that is done by connectors you added in the chat yourself. Without them the path is copy and paste."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук не покидает Mac. В варианте А текст звонка уходит туда, куда вы его вставили: к провайдеру чата. В варианте Б его раз в одну-две секунды получает сервер-посредник Heardly и подключённый чат. Подробнее — в разделе <a href="../docs/mcp-copilot.html#privacy">о приватности</a>. Предупредите собеседника, что ведёте запись.',
             'Audio never leaves your Mac. In option A the call text goes where you paste it: to the chat provider. In option B the Heardly relay and the connected chat receive it every second or two. Details are in <a href="../docs/mcp-copilot.html#privacy">the privacy section</a>. Tell the other person you are recording.'),
        ])
    ),
}

# ───────────────────────────────────────────── proposal-from-call
_PRICE_RU = """# Цены студии (пример)

## Пакет «Базовый» — 90 000 ₽, 2 недели
Исправление корзины и оформления заказа, ускорение мобильной версии.

## Пакет «Стандарт» — 180 000 ₽, 4 недели
Всё из «Базового» плюс новая карточка товара.

## Условия
Предоплата 50%. Правки по итогам — один круг входит в цену."""

_PRICE_EN = """# Studio prices (example)

## Basic package — $1,100, 2 weeks
Cart and checkout fixes, a faster mobile version.

## Standard package — $2,200, 4 weeks
Everything in Basic plus a new product page.

## Terms
50% upfront. One round of revisions at the end is included."""

PAGES["proposal-from-call"] = {
    "title_ru": "Коммерческое предложение по звонку: словами клиента, с вашим прайсом",
    "title_en": "A commercial proposal from a call: in the client’s words, with your price list",
    "lede_ru": "После discovery-звонка чат собирает предложение из слов клиента, цен из вашего прайса и подходящего кейса. Чего в звонке не хватает (бюджет, кто решает, сроки), чат выписывает отдельным списком, если попросить об этом в запросе.",
    "lede_en": "After a discovery call the chat builds a proposal from the client’s own words, the prices from your price list and a fitting case. What the call did not cover (the budget, who decides, the dates) the chat writes out in a separate list, if the prompt asks for it.",
    "cat": "sales", "tools": ["chat"], "minutes": 15, "plan": "pro",
    "cover": "proposal-from-call-cover", "thumb": "proposal-from-call-thumb",
    "related": ["follow-up-email", "sales-copilot", "meeting-summary"],
    "body": (
        h2("need", "Что понадобится", "What you need")
        + need([
            ("Записанный в Heardly discovery-звонок с клиентом: где клиент рассказал о задаче, сроках и ограничениях.",
             "A discovery call with the client recorded in Heardly, where the client described the task, the timing and the constraints.", "req"),
            ("Проект в Claude (или в ChatGPT) с файлами: ваш прайс и короткие описания кейсов. Файлы лежат в проекте, их читает чат, а не Heardly.",
             "A project in Claude (or ChatGPT) with files: your price list and short case descriptions. The files live in the project and the chat reads them, not Heardly.", "req"),
            ("Heardly, подключённый к этому чату, и подписка Pro: чат читает последний звонок сам. Подключение — <a href=\"../docs/mcp.html\">на странице про чаты</a>. Без Pro вставьте расшифровку из Истории («Копировать»).",
             "Heardly connected to this chat and a Pro subscription: the chat reads the last call itself. Connecting is <a href=\"../docs/mcp.html\">on the chats page</a>. Without Pro, paste the transcript from History (“Copy”).", "pro"),
        ])

        + h2("prep", "1. Один раз подготовьте проект", "1. Prepare the project once")
        + p("Создайте проект и загрузите в него файлы: прайс (цены и сроки пакетов), по файлу на кейс и, если есть, шаблон предложения. Это делается один раз, дальше каждое предложение собирается одним запросом.",
            "Create a project and upload the files: a price list (package prices and timelines), one file per case and, if you have one, a proposal template. You do this once, after that each proposal is one prompt.")
        + fig("proposal-from-call-files", "Проект в Claude с файлами: price.md, два файла кейсов и шаблон предложения",
              "A Claude project with files: price.md, two case files and a proposal template", size="mid")
        + p("Прайс должен быть простым текстом с цифрами. Вот пример, на котором строится разбор ниже:",
            "The price list should be plain text with numbers. Here is the example this walkthrough uses:")
        + prompt(_PRICE_RU, _PRICE_EN, label_ru="Пример файла price.md", label_en="Example price.md")
        + p("В файлах кейсов хватит по пять-шесть строк: кто клиент, какая была задача, что сделали, что получилось. Только то, что можно показывать другим клиентам.",
            "A case file needs five or six lines: who the client was, what the task was, what you did, what came out of it. Only what you are allowed to show other clients.")

        + h2("call", "2. Проведите звонок и спросите про главное", "2. Run the call and ask about the essentials")
        + p("Запишите звонок, как обычно: «Микрофон» и «Звук приложений», «Режим реального времени». Предупредите клиента о записи. Чем больше клиент скажет своими словами, тем лучше предложение. Четыре вещи стоит выяснить прямо на звонке, иначе они попадут в список «чего не хватает»:",
            "Record the call as usual: “Microphone” and “App Audio”, “Real-time mode”. Tell the client you are recording. The more the client says in their own words, the better the proposal. Four things are worth asking about during the call, otherwise they will land in the “what is missing” list:")
        + ul([
            ("Задача и что для клиента изменится, когда она решена.", "The task and what changes for the client once it is solved."),
            ("Срок и причина срока.", "The deadline and the reason for it."),
            ("Бюджет или хотя бы вилка.", "The budget, or at least a range."),
            ("Кто принимает решение и кто ещё участвует.", "Who decides and who else is involved."),
        ])

        + h2("ask", "3. Попросите предложение", "3. Ask for the proposal")
        + p("Откройте чат внутри проекта сразу после звонка и отправьте запрос. Правила в нём главные: цены только из прайса, слова клиента с таймкодами, а пробелы отдельным списком.",
            "Open a chat inside the project right after the call and send the prompt. The rules in it are the point: prices only from the price list, the client’s words with timecodes, and the gaps in a separate list.")
        + prompt(
            "@Heardly сделай коммерческое предложение по последнему звонку.\n\n"
            "Структура:\n"
            "1. Задача клиента его словами: 2–3 цитаты с таймкодами.\n"
            "2. Что предлагаем: 2 пакета из price.md под названные клиентом задачу и срок.\n"
            "3. Стоимость и сроки: только цифры из price.md.\n"
            "4. Один подходящий кейс из файлов проекта.\n"
            "5. Ответы на возражения, которые прозвучали на звонке.\n"
            "6. Следующий шаг с датой.\n\n"
            "Правила: цен, сроков и результатов кейсов, которых нет в price.md и в файлах кейсов, не придумывай. Имена и цифры клиента бери только из звонка. "
            "Отдельным списком «Чего не хватает для предложения» назови то, что клиент не сказал: бюджет, кто решает, сроки, критерии успеха. Лучше пустое место, чем догадка.",
            "@Heardly make a commercial proposal from the last call.\n\n"
            "Structure:\n"
            "1. The client’s task in their own words: 2–3 quotes with timecodes.\n"
            "2. What we propose: 2 packages from price.md that fit the task and the deadline the client named.\n"
            "3. Price and timing: only the numbers from price.md.\n"
            "4. One fitting case from the project files.\n"
            "5. Answers to the objections that came up on the call.\n"
            "6. The next step with a date.\n\n"
            "Rules: do not invent prices, dates or case results that are not in price.md or the case files. Take the client’s names and numbers only from the call. "
            "In a separate list called “What is missing for the proposal” name what the client did not say: the budget, who decides, the dates, the success criteria. A gap is better than a guess.")
        + fig("proposal-from-call-ask", "Запрос на предложение в чате проекта и ответ со списком источников и пробелов",
              "A proposal request in the project chat and a reply with a list of sources and gaps")

        + h2("check", "4. Проверьте цитаты и цифры", "4. Check the quotes and the numbers")
        + p("Предложение уйдёт клиенту под вашим именем, поэтому проверьте две вещи. Цитаты: попросите показать реплику вокруг таймкода, чтобы цитата не потеряла смысл. Цены: сверьте их с файлом, чат мог взять не тот пакет.",
            "The proposal goes to the client under your name, so check two things. The quotes: ask to see the lines around a timecode so a quote does not lose its meaning. The prices: compare them with the file, the chat may have picked the wrong package.")
        + fig("proposal-from-call-check", "Чат показывает реплику клиента на 06:41 с вопросом до неё и после",
              "The chat shows the client’s line at 06:41 with the question before it and after it", size="mid")
        + p("Затем закройте пробелы. Бюджет и решающего спросите у клиента отдельным письмом или в начале следующего звонка, не в самом предложении.",
            "Then close the gaps. Ask the client about the budget and the decision maker in a separate email or at the start of the next call, not inside the proposal itself.")

        + h2("result", "5. Что получится", "5. What you get")
        + p("Пример по звонку с интернет-магазином «Лоскут» (вымышленный клиент). Цифры взяты из примера price.md выше.",
            "An example from a call with an online store called Loskut (a fictional client). The numbers come from the example price.md above.")
        + result(
            "<h4>Ваша задача вашими словами</h4>"
            "<ul><li>«На айфонах корзина просто не открывается, и люди уходят» <span class=\"tc\">06:41</span></li>"
            "<li>«Хотим успеть до весенней распродажи в марте» <span class=\"tc\">09:12</span></li></ul>"
            "<h4>Что предлагаем</h4>"
            "<ul><li><b>Базовый</b>: исправление корзины и ускорение мобильной версии. 2 недели, 90 000 ₽</li>"
            "<li><b>Стандарт</b>: всё из «Базового» и новая карточка товара. 4 недели, 180 000 ₽</li></ul>"
            "<h4>Похожий кейс</h4><p>Магазин товаров для дома: после правок корзины на мобильных оформление заказа стало проходить без ошибок.</p>"
            "<h4>Следующий шаг</h4><p>Согласовать пакет и срок на созвоне в четверг.</p>"
            "<h4>Чего не хватает для предложения</h4>"
            "<ul><li>Бюджет не назвали: два пакета даны без привязки к сумме</li>"
            "<li>Не ясно, кто принимает решение, кроме Анны</li>"
            "<li>Критерий успеха не обсуждали</li></ul>",
            "<h4>Your task in your own words</h4>"
            "<ul><li>“On iPhones the cart just won’t open, and people leave” <span class=\"tc\">06:41</span></li>"
            "<li>“We want to be ready before the spring sale in March” <span class=\"tc\">09:12</span></li></ul>"
            "<h4>What we propose</h4>"
            "<ul><li><b>Basic</b>: cart fix and a faster mobile version. 2 weeks, $1,100</li>"
            "<li><b>Standard</b>: everything in Basic plus a new product page. 4 weeks, $2,200</li></ul>"
            "<h4>A similar case</h4><p>A home goods store: after the mobile cart fixes, checkout stopped failing.</p>"
            "<h4>Next step</h4><p>Agree on the package and the timing on a call on Thursday.</p>"
            "<h4>What is missing for the proposal</h4>"
            "<ul><li>No budget was named: the two packages are not tied to an amount</li>"
            "<li>It is unclear who else decides besides Anna</li>"
            "<li>Success criteria were not discussed</li></ul>",
            title_ru="Что ответил чат", title_en="What the chat replied")

        + h2("next", "6. Что спросить дальше", "6. Follow-up prompts")
        + followup("next-q", "Письмо с вопросами клиенту", "An email with questions for the client",
                   "Пробелы из списка превращаются в короткое письмо, которое вы отправляете вместе с предложением или до него.",
                   "The gaps from the list turn into a short email that you send with the proposal or before it.",
                   "Напиши клиенту короткое письмо с тремя вопросами из списка «Чего не хватает». Вежливо, без давления, одним абзацем.",
                   "Write the client a short email with three questions from the “What is missing” list. Polite, no pressure, one paragraph.")
        + followup("next-short", "Версия на одну страницу", "A one-page version",
                   "Некоторым клиентам нужен не документ, а сообщение.",
                   "Some clients want a message, not a document.",
                   "Сожми предложение до сообщения в мессенджер: 6–8 строк, цитата клиента в начале, цена пакета, следующий шаг.",
                   "Shrink the proposal into a messenger message: 6–8 lines, the client’s quote first, the package price, the next step.")
        + p('Письмо с итогами звонка — в разборе <a href="follow-up-email.html">«Письмо клиенту и заметка в CRM через пять минут после звонка»</a>.',
            'The email with the call recap is in <a href="follow-up-email.html">“A follow-up email and a CRM note five minutes after the call”</a>.')

        + h2("tips", "Советы и ограничения", "Tips and limits")
        + tips([
            ("tip-files", "Прайс и кейсы читает чат, не Heardly", "The chat reads the price list and cases, not Heardly",
             "Heardly отдаёт чату только текст звонка. Файлы проекта чат берёт из Claude или ChatGPT. Если цена изменилась, поправьте файл в проекте, а не запрос.",
             "Heardly gives the chat only the call text. The chat takes the project files from Claude or ChatGPT. When a price changes, edit the file in the project, not the prompt."),
            ("tip-fill", "Пусть назовёт пробелы", "Let it list the gaps",
             "Чат может «додумать» бюджет или решающего, если не запретить. Строка «лучше пустое место, чем догадка» и отдельный список пробелов — защита от цены, которую клиент не называл. Всё равно прочитайте предложение целиком перед отправкой.",
             "A chat may “fill in” a budget or a decision maker if you do not forbid it. The “a gap is better than a guess” line and a separate gap list guard against a number the client never said. Still read the whole proposal before sending."),
            ("tip-voices", "Несколько человек на одном микрофоне", "Several people on one microphone",
             "Heardly размечает реплики по источнику звука, не по голосу: если рядом с вами говорят двое, обе реплики окажутся под «Я». В звонке по сети клиенты идут под «Компьютер». Кто из них что сказал, чат определит только по обращениям, поэтому на звонке называйте людей по имени.",
             "Heardly labels lines by the source of the sound, not by voice: if two people speak next to you, both lines land under “Me”. In an online call the client’s side comes under “Computer”. The chat can only tell who said what from how people address each other, so use first names on the call."),
            ("tip-privacy", "Что уходит в интернет", "What goes online",
             'Звук не покидает Mac. Текст звонка уходит на сервер-посредник Heardly и в подключённый чат, а файлы проекта — к провайдеру чата. Для клиентов под NDA заранее сверьтесь с договором и условиями вашего чата. Подробнее — в разделе <a href="../docs/mcp-copilot.html#privacy">о приватности</a>.',
             'Audio never leaves your Mac. The call text goes to the Heardly relay and the connected chat, and the project files go to the chat provider. For clients under NDA, check your contract and your chat’s terms beforehand. Details are in <a href="../docs/mcp-copilot.html#privacy">the privacy section</a>.'),
        ])
    ),
}
