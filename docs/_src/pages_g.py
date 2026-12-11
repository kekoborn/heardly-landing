# -*- coding: utf-8 -*-
"""Раздел «Звонки и встречи»: расшифровка звонка в конкретном приложении.

Все факты — из уже опубликованных страниц live, permissions, fix-audio, live-window,
history, export, folder, pricing, privacy и из PRODUCT.md. Про сторонние сервисы
сказано только то, что Heardly берёт звук на уровне системы и поэтому не привязан
к приложению; интерфейса Zoom, Meet, Телемоста, Telegram и Teams здесь нет намеренно.
"""

PAGES = {}

# Шаблон тела. Подстановки: %(...)s — то, что отличается по приложению.
BODY = """
    <h2 id="start"><span lang="ru">Как начать</span><span lang="en">Getting started</span></h2>
    <ol class="steps">
      <li>
        <b><span lang="ru">%(step1_ru_t)s</span><span lang="en">%(step1_en_t)s</span></b>
        <div lang="ru"><p>%(step1_ru)s</p></div>
        <div lang="en"><p>%(step1_en)s</p></div>
      </li>
      <li>
        <b><span lang="ru">Откройте попап Heardly</span><span lang="en">Open the Heardly panel</span></b>
        <div lang="ru"><p>Щелчок по значку в строке меню.</p></div>
        <div lang="en"><p>Click the icon in the menu bar.</p></div>
      </li>
      <li>
        <b><span lang="ru">Проверьте источники</span><span lang="en">Check the sources</span></b>
        <div lang="ru"><p>«Микрофон» — ваш голос, «Звук приложений» — всё, что звучит из программ, в том числе собеседники. Нужны оба.</p></div>
        <div lang="en"><p>“Microphone” is your voice, “App Audio” is everything coming out of apps, the other people on the call included. You need both.</p></div>
      </li>
      <li>
        <b><span lang="ru">Нажмите «Режим реального времени»</span><span lang="en">Press “Real-time mode”</span></b>
        <div lang="ru"><p>Откроется окно живой расшифровки, и текст начнёт появляться по ходу разговора.</p></div>
        <div lang="en"><p>The live window opens and text starts appearing as the conversation goes on.</p></div>
      </li>
      <li>
        <b><span lang="ru">В конце нажмите «Стоп»</span><span lang="en">Press “Stop” at the end</span></b>
        <div lang="ru"><p>Запись сохранится в <a href="history.html">Историю</a>, в раздел «Звонки и встречи».</p></div>
        <div lang="en"><p>The recording is saved to <a href="history.html">History</a>, in the “Calls and meetings” section.</p></div>
      </li>
    </ol>
    <div lang="ru"><p>%(app_ru)s</p></div>
    <div lang="en"><p>%(app_en)s</p></div>
%(extra)s
    <h2 id="permissions"><span lang="ru">Какие разрешения нужны</span><span lang="en">Which permissions you need</span></h2>
    <div lang="ru">
      <p>Для звонка нужны два разрешения macOS, и Heardly сам попросит их, когда они понадобятся впервые:</p>
      <ul>
        <li><b>Микрофон</b> — иначе в расшифровке не будет вашего голоса.</li>
        <li><b>Запись экрана и системного звука</b> — иначе не будет собеседников. Так macOS называет доступ к звуку других программ; Heardly берёт оттуда только звук, картинку не читает.</li>
      </ul>
      <p>Если вы отказали или закрыли окно, включите их вручную в «Системных настройках» → «Конфиденциальность и безопасность». Подробности — на странице <a href="permissions.html">Разрешения macOS</a>.</p>
    </div>
    <div lang="en">
      <p>A call needs two macOS permissions, and Heardly asks for them itself the first time they are needed:</p>
      <ul>
        <li><b>Microphone</b> — without it your own voice is missing from the transcript.</li>
        <li><b>Screen &amp; System Audio Recording</b> — without it the other people are missing. That is how macOS names access to other apps’ audio; Heardly takes only the sound from it and never reads the picture.</li>
      </ul>
      <p>If you declined or closed the dialog, switch them on by hand in System Settings → Privacy &amp; Security. More on the <a href="permissions.html">macOS permissions</a> page.</p>
    </div>

    <h2 id="see"><span lang="ru">Что вы увидите</span><span lang="en">What you will see</span></h2>
    <div lang="ru">
      <p>Текст идёт в отдельном окне, строка за строкой, у каждой — время и подпись источника: «Я» — то, что пришло с микрофона, «Компьютер» — то, что звучало из приложения. Это не распознавание людей по голосу: если собеседников несколько, все они будут «Компьютер».</p>
      <p>Heardly ждёт, пока человек договорит фразу, поэтому строка появляется через несколько секунд после слов. Пока идёт звонок, любой источник можно выключить, запись — поставить на паузу, а нужный кусок — скопировать. Все кнопки разобраны на странице <a href="live-window.html">Окно живой расшифровки</a>.</p>
    </div>
    <div lang="en">
      <p>The text arrives in a window of its own, line by line, each line with a time and a source label: “Me” is what came from the microphone, “Computer” is what played out of the app. This is not recognising people by voice: if there are several people on the other side, they will all be “Computer”.</p>
      <p>Heardly waits for a person to finish the sentence, so a line shows up a few seconds after the words. During the call you can switch either source off, pause the recording and copy the piece you need. All the buttons are covered on the <a href="live-window.html">live window</a> page.</p>
    </div>

    <figure>
      <img src="img/live-window.png" alt="Окно живой расшифровки: источники «Микрофон» и «Приложения», кнопки «Пауза» и «Стоп», реплики с временем и подписью источника">
      <figcaption><span lang="ru">Окно живой расшифровки: реплики с временем и подписью источника.</span><span lang="en">The live window: lines with a time and a source label.</span></figcaption>
    </figure>

    <h2 id="save"><span lang="ru">Как сохранить текст</span><span lang="en">How to save the text</span></h2>
    <div lang="ru">
      <p>Отдельно сохранять ничего не нужно: после «Стоп» запись уже лежит в <a href="history.html">Истории</a> и в <a href="folder.html">папке расшифровок</a> как обычный текстовый файл (по умолчанию <code>~/Documents/Heardly</code>). Прямо во время звонка текст можно забрать кнопкой «Копировать».</p>
      <p>Чтобы выгрузить запись в файл, откройте её в Истории и нажмите «Экспорт»: TXT и SRT доступны бесплатно, остальные форматы — в Pro. См. <a href="export.html">Экспорт</a>.</p>
    </div>
    <div lang="en">
      <p>There is nothing to save separately: after “Stop” the recording is already in <a href="history.html">History</a> and in the <a href="folder.html">transcripts folder</a> as a plain text file (<code>~/Documents/Heardly</code> by default). During the call you can grab the text with the Copy button.</p>
      <p>To export a recording to a file, open it in History and press “Export”: TXT and SRT are free, the other formats need Pro. See <a href="export.html">Export</a>.</p>
    </div>

    <h2 id="nosound"><span lang="ru">Если не слышно собеседника</span><span lang="en">If the other side is missing</span></h2>
    <div lang="ru">
      <p>Признак: в расшифровке только «Я», а реплик «Компьютер» нет. Проверьте по порядку:</p>
      <ul>
        <li>разрешение «Запись экрана и системного звука» включено для Heardly;</li>
        <li>переключатель «Звук приложений» включён — и в попапе, и в окне живой расшифровки;</li>
        <li>звук звонка вообще идёт из Mac: если его не слышно ни в наушниках, ни в динамиках, дело не в Heardly;</li>
        <li>вы не переключали вывод звука на Bluetooth-наушники посреди разговора: захват мог сорваться — остановите запись и начните заново.</li>
      </ul>
      <p>Подробнее — <a href="fix-audio.html">Нет звука приложений</a>.</p>
    </div>
    <div lang="en">
      <p>The sign: the transcript has only “Me” and no “Computer” lines. Check in order:</p>
      <ul>
        <li>the Screen &amp; System Audio Recording permission is on for Heardly;</li>
        <li>the “App Audio” switch is on, both in the panel and in the live window;</li>
        <li>the call sound actually plays from the Mac: if there is no sound in headphones or speakers either, it is not about Heardly;</li>
        <li>you did not switch the output to Bluetooth headphones mid-call: the capture can drop — stop the recording and start again.</li>
      </ul>
      <p>More on <a href="fix-audio.html">No app audio</a>.</p>
    </div>

    <h2 id="limits"><span lang="ru">Что важно знать</span><span lang="en">Good to know</span></h2>
    <div class="note warn">
      <b><span lang="ru">Предупредите собеседников</span><span lang="en">Tell the other side</span></b>
      <p><span lang="ru">Heardly не подключается к встрече и не виден остальным участникам: он слышит их так же, как ваши колонки или наушники. Поэтому никто не узнает о записи, если вы сами не скажете. Во многих странах и компаниях запись разговора без предупреждения недопустима — скажите об этом вслух в начале встречи. Какие правила действуют у вас, уточните сами.</span><span lang="en">Heardly does not join the meeting and is invisible to the other participants: it hears them the same way your speakers or headphones do. So nobody learns about the recording unless you say so. In many countries and companies recording a conversation without telling people is not acceptable — say it out loud at the start of the meeting. Which rules apply to you is for you to check.</span></p>
    </div>
    <div lang="ru">
      <ul>
        <li><b>Бота в звонке нет.</b> Heardly ничего не отправляет в сам звонок: ни приглашений, ни сообщений. Он работает только на вашем Mac (macOS 14+, Apple Silicon).</li>
        <li><b>Звук остаётся на компьютере.</b> Распознавание выполняет локальная модель, см. <a href="privacy.html">Что уходит в интернет</a>.</li>
        <li><b>Бесплатный тариф.</b> После установки 14 дней работают все функции без карты. Потом живая расшифровка звонков — 40 минут в месяц. Если минуты кончились посреди разговора, запись не оборвётся: Heardly допишет ещё до 20 минут, а лишнее вычтет из следующего месяца. Новый звонок до обновления лимита не начнётся. В Pro лимитов на звонки нет. Подробнее — <a href="pricing.html">Бесплатно, пробный период и Pro</a>.</li>
      </ul>
    </div>
    <div lang="en">
      <ul>
        <li><b>No bot on the call.</b> Heardly sends nothing into the call itself: no invitations, no messages. It works only on your Mac (macOS 14+, Apple Silicon).</li>
        <li><b>Audio stays on the computer.</b> Recognition is done by a local model; see <a href="privacy.html">What leaves your Mac</a>.</li>
        <li><b>The free plan.</b> After installing, everything works for 14 days with no card. Then live call transcription is 40 minutes a month. If the minutes run out mid-call, the recording does not stop: Heardly keeps going for up to 20 more minutes and takes the overrun from next month. A new call will not start until the limit renews. Pro has no call limits. More on <a href="pricing.html">Free, trial and Pro</a>.</li>
      </ul>
    </div>

    <h2 id="faq"><span lang="ru">Частые вопросы</span><span lang="en">FAQ</span></h2>
    <h3 id="faq1"><span lang="ru">%(q1_ru)s</span><span lang="en">%(q1_en)s</span></h3>
    <div lang="ru"><p>%(a1_ru)s</p></div>
    <div lang="en"><p>%(a1_en)s</p></div>
%(faq_extra)s
    <h3 id="faq2"><span lang="ru">Нужен ли бот или плагин?</span><span lang="en">Do I need a bot or a plugin?</span></h3>
    <div lang="ru"><p>Нет. Heardly слышит звук на уровне системы: ваш голос с микрофона, собеседников — из звука приложения. Ничего подключать к звонку не нужно.</p></div>
    <div lang="en"><p>No. Heardly takes the audio at system level: your voice from the microphone, the other side from the app’s sound. Nothing needs to be attached to the call.</p></div>
    <h3 id="faq3"><span lang="ru">Подписывает ли Heardly, кто именно говорит?</span><span lang="en">Does Heardly label who exactly is speaking?</span></h3>
    <div lang="ru"><p>Только по источнику: «Я» — микрофон, «Компьютер» — звук приложения. По голосам людей Heardly не различает, поэтому несколько собеседников подписаны одинаково.</p></div>
    <div lang="en"><p>Only by source: “Me” is the microphone, “Computer” is the app’s sound. Heardly does not tell people apart by voice, so several people on the other side carry the same label.</p></div>
    <h3 id="faq4"><span lang="ru">Что будет, когда бесплатные 40 минут закончатся?</span><span lang="en">What happens when the free 40 minutes run out?</span></h3>
    <div lang="ru"><p>Идущий звонок не оборвётся: Heardly допишет ещё до 20 минут. Новый звонок начнётся после обновления лимита в следующем месяце или после перехода на Pro. Всё, что уже расшифровано, остаётся в Истории.</p></div>
    <div lang="en"><p>A call in progress will not be cut off: Heardly keeps going for up to 20 more minutes. A new call can start once the limit renews next month, or after switching to Pro. Everything already transcribed stays in History.</p></div>

    <h2 id="more"><span lang="ru">Читайте дальше</span><span lang="en">Read next</span></h2>
    <div class="cards">
      <a href="live.html"><b><span lang="ru">Запись звонка без бота</span><span lang="en">Recording a call, no bot</span></b><span><span lang="ru">Общая инструкция для любого приложения.</span><span lang="en">The general guide for any app.</span></span></a>
      <a href="permissions.html"><b><span lang="ru">Разрешения macOS</span><span lang="en">macOS permissions</span></b><span><span lang="ru">Что просит Heardly и где это включить.</span><span lang="en">What Heardly asks for and where to switch it on.</span></span></a>
      <a href="fix-audio.html"><b><span lang="ru">Нет звука приложений</span><span lang="en">No app audio</span></b><span><span lang="ru">В расшифровке только вы.</span><span lang="en">Only you are in the transcript.</span></span></a>
      <a href="pricing.html"><b><span lang="ru">Бесплатно, пробный период и Pro</span><span lang="en">Free, trial and Pro</span></b><span><span lang="ru">Лимиты и цены.</span><span lang="en">Limits and prices.</span></span></a>
    </div>
"""

GENERIC_APP_RU = ("Heardly не привязан к конкретному сервису: он берёт звук на уровне системы, поэтому ему всё равно, "
                  "в каком приложении идёт звонок — работает с любым приложением, через которое идёт звук.")
GENERIC_APP_EN = ("Heardly is not tied to a particular service: it takes the audio at system level, so it does not matter "
                  "which app the call runs in — it works with any app that plays sound.")


def _src(items):
    links = ", ".join(f'<a href="{u}" rel="noopener" target="_blank">{t}</a>' for u, t in items)
    return (f'    <p class="d-small"><span lang="ru">Источники (официальные страницы, сверено 11.12.2026): {links}. Условия меняются, проверьте у сервиса.</span>'
            f'<span lang="en">Sources (official pages, checked 11 Dec 2026): {links}. Terms change, confirm with the service.</span></p>\n')


def _extra(h_ru, h_en, ru, en, items, hid="builtin"):
    """Блок «что умеет сам сервис»: ru/en — списки пунктов (HTML)."""
    li = lambda xs: "\n".join(f"        <li>{x}</li>" for x in xs)
    return (f'    <h2 id="{hid}"><span lang="ru">{h_ru}</span><span lang="en">{h_en}</span></h2>\n'
            f'    <div lang="ru">\n      <ul>\n{li(ru)}\n      </ul>\n    </div>\n'
            f'    <div lang="en">\n      <ul>\n{li(en)}\n      </ul>\n    </div>\n' + _src(items))


def _faq(n, q_ru, q_en, a_ru, a_en):
    return (f'    <h3 id="faqx{n}"><span lang="ru">{q_ru}</span><span lang="en">{q_en}</span></h3>\n'
            f'    <div lang="ru"><p>{a_ru}</p></div>\n    <div lang="en"><p>{a_en}</p></div>')


EXTRA = {}
FAQX = {}

APPS = {
    "live-zoom": dict(
        t_ru="Расшифровка звонка в Zoom на Mac без бота",
        t_en="Transcribe a Zoom call on Mac, no bot",
        lede_ru="Heardly расшифровывает встречу в Zoom на вашем Mac: ваш голос берёт с микрофона, собеседников — из звука Zoom. В саму встречу никто не подключается.",
        lede_en="Heardly transcribes a Zoom meeting on your Mac: your voice from the microphone, the other people from Zoom’s audio. Nothing joins the meeting itself.",
        step1_ru_t="Начните встречу в Zoom", step1_en_t="Start your Zoom meeting",
        step1_ru="Подключитесь к встрече или создайте её как обычно. Heardly ничего не меняет в Zoom.",
        step1_en="Join or create the meeting as usual. Heardly changes nothing in Zoom.",
        app_ru="Zoom назван в описании живой записи среди приложений, звук которых Heardly берёт на уровне системы: звук собеседников он получает из звука приложения, а не из самой встречи.",
        app_en="Zoom is named in the live-recording guide among the apps whose audio Heardly takes at system level: Heardly gets the other people’s voices from the app’s audio, not from the meeting itself.",
        q1_ru="Увидят ли участники Zoom, что идёт расшифровка?",
        q1_en="Will Zoom participants see that a transcription is running?",
        a1_ru="Heardly не подключается к встрече и не виден собеседникам: он слышит их так же, как ваши колонки или наушники. Поэтому предупредите участников сами — в начале встречи.",
        a1_en="Heardly does not join the meeting and is invisible to the other participants: it hears them the same way your speakers or headphones do. So tell the participants yourself, at the start of the meeting.",
    ),
    "live-meet": dict(
        t_ru="Расшифровка звонка в Google Meet на Mac без бота",
        t_en="Transcribe a Google Meet call on Mac, no bot",
        lede_ru="Heardly расшифровывает встречу в Google Meet на вашем Mac: ваш голос берёт с микрофона, собеседников — из звука, который играет в браузере. В саму встречу никто не подключается.",
        lede_en="Heardly transcribes a Google Meet call on your Mac: your voice from the microphone, the other people from the sound the browser plays. Nothing joins the meeting itself.",
        step1_ru_t="Начните встречу в Google Meet", step1_en_t="Start your Google Meet call",
        step1_ru="Откройте встречу в браузере, как обычно. Heardly ничего не меняет ни в Meet, ни в браузере.",
        step1_en="Open the call in your browser as usual. Heardly changes nothing in Meet or in the browser.",
        app_ru="Heardly берёт звук на уровне системы, поэтому ему всё равно, идёт ли звонок в отдельной программе или во вкладке браузера, — Google Meet назван в описании живой записи.",
        app_en="Heardly takes the audio at system level, so it does not matter whether the call runs in a separate app or in a browser tab — Google Meet is named in the live-recording guide.",
        q1_ru="Работает ли, если Meet открыт во вкладке браузера?",
        q1_en="Does it work when Meet is open in a browser tab?",
        a1_ru="Да. Heardly слышит звук, который воспроизводит система, а не конкретное приложение, поэтому вкладка браузера для него ничем не отличается от отдельной программы.",
        a1_en="Yes. Heardly hears what the system plays rather than a particular app, so a browser tab is no different from a separate program.",
    ),
    "live-telemost": dict(
        t_ru="Расшифровка звонка в Телемосте на Mac без бота",
        t_en="Transcribe a Telemost call on Mac, no bot",
        lede_ru="Heardly расшифровывает звонок в Телемосте на вашем Mac: ваш голос берёт с микрофона, собеседников — из звука приложения, в котором идёт разговор. В саму встречу никто не подключается.",
        lede_en="Heardly transcribes a Telemost call on your Mac: your voice from the microphone, the other people from the audio of the app the call runs in. Nothing joins the meeting itself.",
        step1_ru_t="Начните звонок в Телемосте", step1_en_t="Start your Telemost call",
        step1_ru="Подключитесь к звонку как обычно. Heardly ничего не меняет в Телемосте.",
        step1_en="Join the call as usual. Heardly changes nothing in Telemost.",
        app_ru=GENERIC_APP_RU,
        app_en=GENERIC_APP_EN,
        q1_ru="Работает ли Heardly с Телемостом?",
        q1_en="Does Heardly work with Telemost?",
        a1_ru="Heardly работает с любым приложением, через которое идёт звук: он слушает систему, а не конкретный сервис. Если звонок слышно в наушниках или колонках Mac, Heardly его расшифрует.",
        a1_en="Heardly works with any app that plays sound: it listens to the system, not to a particular service. If you can hear the call through your Mac’s headphones or speakers, Heardly can transcribe it.",
    ),
    "live-telegram": dict(
        t_ru="Расшифровка звонка в Telegram на Mac без бота",
        t_en="Transcribe a Telegram call on Mac, no bot",
        lede_ru="Heardly расшифровывает звонок в Telegram на вашем Mac: ваш голос берёт с микрофона, собеседника — из звука Telegram. В сам звонок никто не подключается.",
        lede_en="Heardly transcribes a Telegram call on your Mac: your voice from the microphone, the other person from Telegram’s audio. Nothing joins the call itself.",
        step1_ru_t="Начните звонок в Telegram", step1_en_t="Start your Telegram call",
        step1_ru="Позвоните или ответьте на звонок как обычно. Heardly ничего не меняет в Telegram.",
        step1_en="Place or answer the call as usual. Heardly changes nothing in Telegram.",
        app_ru="Telegram назван в описании живой записи среди приложений, звук которых Heardly берёт на уровне системы. По той же причине он расшифрует и голосовое сообщение, которое играет на Mac.",
        app_en="Telegram is named in the live-recording guide among the apps whose audio Heardly takes at system level. For the same reason it will transcribe a voice message playing on your Mac.",
        q1_ru="Можно ли расшифровать голосовое сообщение из Telegram?",
        q1_en="Can I transcribe a voice message from Telegram?",
        a1_ru="Heardly расшифровывает всё, что звучит из приложений, включая голосовое сообщение: включите «Звук приложений», запустите запись и проиграйте сообщение. Звук при этом никуда не уходит с компьютера.",
        a1_en="Heardly transcribes whatever plays out of apps, a voice message included: switch “App Audio” on, start the recording and play the message. The audio does not leave the computer.",
    ),
    "live-teams": dict(
        t_ru="Расшифровка звонка в Microsoft Teams на Mac без бота",
        t_en="Transcribe a Microsoft Teams call on Mac, no bot",
        lede_ru="Heardly расшифровывает звонок в Microsoft Teams на вашем Mac: ваш голос берёт с микрофона, собеседников — из звука приложения, в котором идёт разговор. В саму встречу никто не подключается.",
        lede_en="Heardly transcribes a Microsoft Teams call on your Mac: your voice from the microphone, the other people from the audio of the app the call runs in. Nothing joins the meeting itself.",
        step1_ru_t="Начните звонок в Teams", step1_en_t="Start your Teams call",
        step1_ru="Подключитесь к встрече как обычно. Heardly ничего не меняет в Teams.",
        step1_en="Join the meeting as usual. Heardly changes nothing in Teams.",
        app_ru=GENERIC_APP_RU,
        app_en=GENERIC_APP_EN,
        q1_ru="Работает ли Heardly с Microsoft Teams?",
        q1_en="Does Heardly work with Microsoft Teams?",
        a1_ru="Heardly работает с любым приложением, через которое идёт звук: он слушает систему, а не конкретный сервис. Если звонок слышно в наушниках или колонках Mac, Heardly его расшифрует.",
        a1_en="Heardly works with any app that plays sound: it listens to the system, not to a particular service. If you can hear the call through your Mac’s headphones or speakers, Heardly can transcribe it.",
    ),
}

EXTRA["live-zoom"] = _extra(
    "Что умеет сам Zoom — и чем это отличается", "What Zoom itself can do — and how this differs",
    ["<b>Локальная запись</b> есть на бесплатном и платных тарифах, но только в приложении для компьютера; включает хост или участник, которому хост дал право. Расшифровки у такой записи нет.",
     "<b>Расшифровка записи</b> (audio transcript) у Zoom делается только для <i>облачных</i> записей на тарифах Pro, Business, Education и Enterprise.",
     "<b>Живые субтитры</b> может включить любой участник, если хост не ограничил это; русский язык в списке есть. С 18 мая 2026 Zoom не даёт сохранить сами субтитры: вместо них есть «Meeting transcript», который запускает хост, а участники могут запросить.",
     "<b>Уведомление.</b> О встроенной записи Zoom всегда предупреждает участников. Heardly в встрече не участвует, поэтому предупредите собеседников сами."],
    ["<b>Local recording</b> is available on the free and paid plans, but only in the desktop app; the host starts it or lets a participant. That recording has no transcript.",
     "<b>Recording transcript</b> (audio transcript) is made by Zoom only for <i>cloud</i> recordings on Pro, Business, Education and Enterprise plans.",
     "<b>Live captions</b> can be turned on by any participant unless the host restricts it; Russian is in the language list. Since 18 May 2026 Zoom no longer lets you save the captions themselves: there is “Meeting transcript” instead, which the host starts and participants can request.",
     "<b>Notification.</b> Zoom always tells participants about its built-in recording. Heardly does not take part in the meeting, so tell the other people yourself."],
    [("https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0076922", "Local recording"),
     ("https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0065911", "Audio transcript"),
     ("https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0063899", "Captions saving"),
     ("https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0068228", "Recording notification")])
FAQX["live-zoom"] = _faq(1, "Нужно ли разрешение хоста Zoom, чтобы расшифровывать?", "Do I need the Zoom host’s permission to transcribe?",
    "Право записи в Zoom относится к встроенной записи Zoom. Heardly работает на вашем Mac и берёт звук вашего компьютера, поэтому этими настройками не управляется. Но согласие участников может требоваться по закону или правилам вашей компании, так что лучше спросить заранее.",
    "Recording rights in Zoom apply to Zoom’s built-in recording. Heardly runs on your Mac and takes your computer’s audio, so those settings do not control it. But participants’ consent can be required by law or by your company’s rules, so it is better to ask in advance.")

EXTRA["live-meet"] = _extra(
    "Что умеет сам Google Meet — и чем это отличается", "What Google Meet itself can do — and how this differs",
    ["<b>Запись</b> в Meet есть на компьютере и в Android и доступна на платных тарифах Workspace (Business Standard и Plus, Essentials, Enterprise, Education Plus, Workspace Individual) и у подписчиков Google One от 2 ТБ. Бесплатный личный аккаунт в этом списке не указан. Запись должен разрешить администратор.",
     "<b>Расшифровка (transcript)</b> тоже привязана к платным тарифам, и русского в списке её языков нет. Живые субтитры на русском есть, но они показываются только вам.",
     "<b>Уведомление.</b> Участники получают сообщение, когда запись начинается или заканчивается; о включённой расшифровке они видят значок. Heardly в встрече не участвует, поэтому предупредите собеседников сами.",
     "<b>Mac.</b> Meet работает в Chrome, Firefox, Edge и Safari; отдельного приложения для Mac на справочных страницах Google нет, есть установка как веб-приложение из Chrome. Для Heardly это просто звук браузера."],
    ["<b>Recording</b> in Meet is on computer and Android and is available on paid Workspace plans (Business Standard and Plus, Essentials, Enterprise, Education Plus, Workspace Individual) and for Google One subscribers from 2 TB. A free personal account is not in that list. An administrator has to allow it.",
     "<b>Transcript</b> is also tied to paid plans, and Russian is not in the transcript’s language list. Live captions in Russian exist, but only you see them.",
     "<b>Notification.</b> Participants get a message when recording starts or stops; they see an icon when a transcript is on. Heardly does not take part in the meeting, so tell the other people yourself.",
     "<b>Mac.</b> Meet runs in Chrome, Firefox, Edge and Safari; Google’s help pages list no separate Mac app, only installing it as a web app from Chrome. To Heardly it is just the browser’s sound."],
    [("https://support.google.com/meet/answer/9308681", "Recording"), ("https://support.google.com/meet/answer/12849897", "Transcript"),
     ("https://support.google.com/meet/answer/15077804", "Captions"), ("https://support.google.com/meet/answer/7317473", "Browsers")])
FAQX["live-meet"] = _faq(1, "Что, если в моём аккаунте Google нет записи и расшифровки?", "What if my Google account has no recording or transcript?",
    "Heardly от тарифа Google не зависит: он слышит звук вашего Mac, а не работает внутри Meet. Так что на бесплатном личном аккаунте расшифровка тоже получится. Предупредить участников о записи при этом нужно самому.",
    "Heardly does not depend on your Google plan: it hears your Mac’s audio rather than working inside Meet. So a transcript works on a free personal account too. You still have to tell participants about the recording yourself.")

EXTRA["live-telemost"] = _extra(
    "Что умеет сам Телемост — и чем это отличается", "What Telemost itself can do — and how this differs",
    ["<b>Запись видео</b> есть на любом аккаунте, в том числе бесплатном: файл сохраняется на компьютер. Записывать можно в Яндекс Браузере, Chrome и приложении для компьютера (Firefox не поддерживается); в Chrome запись ограничена 30 минутами.",
     "<b>Расшифровка</b> у Телемоста появляется только как часть ИИ-конспекта и доступна организациям на тарифах «Минимальный», «Основной», «Чаты и звонки» и «Корпоративный», если звонок создан с аккаунта организации. Гости из других организаций расшифровку не получают, готовится она до 24 часов. Для личных аккаунтов в справке расшифровка не описана. Язык расшифровки справка не называет.",
     "<b>Уведомление.</b> Участники получают сообщение о начале записи и о том, что звонок конспектируется. Heardly в встрече не участвует, поэтому предупредите собеседников сами.",
     "<b>Mac.</b> Есть приложение для macOS 12 и новее и версия в браузере. В бесплатном Телемосте до 40 участников, без ограничения времени; по ссылке можно войти без регистрации."],
    ["<b>Video recording</b> exists on any account, the free one included: the file is saved to your computer. You can record in Yandex Browser, Chrome and the desktop app (Firefox is not supported); in Chrome recording is capped at 30 minutes.",
     "<b>A transcript</b> appears in Telemost only as part of the AI summary and is available to organisations on the Minimal, Basic, Chats and Calls and Corporate plans, when the call is created from an organisation account. Guests from other organisations never get it, and it takes up to 24 hours. The help does not describe a transcript for personal accounts. It does not name the transcript’s languages.",
     "<b>Notification.</b> Participants get a message when recording starts and when the call is being summarised. Heardly does not take part in the meeting, so tell the other people yourself.",
     "<b>Mac.</b> There is an app for macOS 12 and later and a browser version. Free Telemost allows up to 40 participants with no time limit; you can join by link without signing up."],
    [("https://yandex.ru/support/yandex-360/customers/telemost/desktop/ru/call/record", "Запись"),
     ("https://yandex.ru/support/yandex-360/business/telemost/web/ru/call/summary", "ИИ-конспект и расшифровка"),
     ("https://yandex.ru/support/yandex-360/customers/telemost/desktop/ru/start/requirements", "Требования к macOS"),
     ("https://360.yandex.ru/telemost/", "Телемост")])
FAQX["live-telemost"] = _faq(1, "Телемост сам расшифровывает звонок?", "Does Telemost transcribe the call itself?",
    "Только в составе ИИ-конспекта на платных тарифах организации, и готовый текст приходит не сразу (до 24 часов). Heardly показывает текст прямо во время разговора и не требует аккаунта организации: он слушает звук приложения на вашем Mac.",
    "Only as part of the AI summary on an organisation’s paid plans, and the text arrives later (up to 24 hours). Heardly shows text during the conversation and needs no organisation account: it listens to the app’s audio on your Mac.")

EXTRA["live-telegram"] = _extra(
    "Что умеет сам Telegram — и чем это отличается", "What Telegram itself can do — and how this differs",
    ["<b>Запись звонков.</b> В официальном FAQ и блоге о звонках встроенной записи и расшифровки обычных звонков не описано. Запись есть только в голосовых чатах групп и каналов, и включают её администраторы; в чате при этом горит красный индикатор.",
     "<b>Голосовые сообщения в текст</b> — функция Telegram Premium (позже добавлена и для видеосообщений). Без Premium есть пробная недельная квота; сколько именно, документация не указывает. Список языков, в том числе русский, на официальных страницах не назван.",
     "<b>Шифрование.</b> Голосовые, видеозвонки и групповые звонки заявлены со сквозным шифрованием. Оно защищает разговор в пути; на вашем Mac вы слышите его обычным звуком, и Heardly берёт именно этот звук.",
     "<b>Mac.</b> Есть приложение для macOS; функции Premium в нём поддерживаются."],
    ["<b>Call recording.</b> The official FAQ and the blog on calls describe no built-in recording or transcript for ordinary calls. Recording exists only in voice chats of groups and channels, started by admins; a red indicator shows in the chat.",
     "<b>Voice messages to text</b> is a Telegram Premium feature (later added for video messages too). Without Premium there is a trial weekly quota; the documentation does not say how large. The language list, Russian included, is not named on the official pages.",
     "<b>Encryption.</b> Voice, video and group calls are stated to be end-to-end encrypted. That protects the call in transit; on your Mac you hear it as ordinary sound, and that sound is what Heardly takes.",
     "<b>Mac.</b> There is a macOS app; Premium features are supported in it."],
    [("https://telegram.org/faq", "FAQ"), ("https://telegram.org/faq_premium", "Premium"),
     ("https://telegram.org/blog/voice-chats-on-steroids", "Голосовые чаты"), ("https://core.telegram.org/api/transcribe", "Voice to text API")])
FAQX["live-telegram"] = _faq(1, "Нужен ли Telegram Premium, чтобы расшифровать звонок?", "Do I need Telegram Premium to transcribe a call?",
    "Нет. Premium нужен для встроенного перевода голосовых в текст. Heardly не зависит от подписки Telegram: он слышит звук звонка на вашем Mac, и подписка не нужна.",
    "No. Premium is for Telegram’s built-in voice-to-text. Heardly does not depend on a Telegram subscription: it hears the call’s audio on your Mac, and no subscription is needed.")

EXTRA["live-teams"] = _extra(
    "Что умеет сам Teams — и чем это отличается", "What Teams itself can do — and how this differs",
    ["<b>Запись и расшифровка</b> в Teams есть: расшифровка идёт в реальном времени с именем говорящего и временем, при записи включается автоматически. Её запускает и останавливает организатор, соорганизаторы и докладчики; участник из другой организации запустить не может, но видит её.",
     "<b>Условия.</b> Расшифровку должна разрешить политика администратора; в звонках запись и расшифровку тоже разрешает ИТ-администратор. Выбрать, кому разрешено записывать, можно с Teams Premium или Copilot. Перевод расшифровки требует Teams Premium.",
     "<b>Русский</b> есть в списке языков расшифровки и субтитров; перед запуском нужно указать один язык встречи.",
     "<b>Уведомление.</b> Все участники получают сообщение, когда запись начинается; в некоторых регионах нужно согласие, а администратор может включить обязательное согласие и голосовое объявление. Heardly в встрече не участвует, поэтому предупредите собеседников сами.",
     "<b>Mac.</b> Есть приложение для macOS и веб-версия (Edge, Chrome, Firefox, Safari)."],
    ["<b>Recording and transcription</b> exist in Teams: the transcript runs in real time with the speaker’s name and time and turns on automatically with a recording. The organizer, co-organizers and presenters start and stop it; a participant from another organisation cannot start it but sees it.",
     "<b>Conditions.</b> A policy set by an admin must allow transcription; in calls the IT admin also allows recording and transcription. Choosing who may record needs Teams Premium or Copilot. Translating the transcript needs Teams Premium.",
     "<b>Russian</b> is in the language list for transcripts and captions; you must confirm one meeting language before starting.",
     "<b>Notification.</b> All participants get a message when recording starts; some regions require consent, and an admin can turn on mandatory consent and a spoken announcement. Heardly does not take part in the meeting, so tell the other people yourself.",
     "<b>Mac.</b> There is a macOS app and a web version (Edge, Chrome, Firefox, Safari)."],
    [("https://support.microsoft.com/en-us/teams/meetings/start-stop-and-download-live-transcripts-in-microsoft-teams-meetings", "Live transcripts"),
     ("https://support.microsoft.com/en-us/teams/meetings/start-stop-and-find-meeting-recordings-in-microsoft-teams", "Recordings"),
     ("https://learn.microsoft.com/en-us/microsoftteams/meeting-transcription-captions", "Transcription and captions"),
     ("https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements", "System requirements")])
FAQX["live-teams"] = _faq(1, "Что делать, если администратор запретил запись в Teams?", "What if my admin has banned recording in Teams?",
    "Политика администратора управляет встроенной записью и расшифровкой Teams. Heardly работает на вашем Mac и ей не управляется, но в компании могут быть свои правила записи разговоров. Если не уверены, спросите ИТ-отдел или руководителя до начала встречи.",
    "An admin policy controls Teams’ built-in recording and transcription. Heardly runs on your Mac and is not controlled by it, but your company may have its own rules on recording conversations. If unsure, ask IT or your manager before the meeting.")

for _slug, _a in APPS.items():
    PAGES[_slug] = {
        "group_ru": "Звонки и встречи", "group_en": "Calls and meetings",
        "title_ru": _a["t_ru"], "title_en": _a["t_en"],
        "lede_ru": _a["lede_ru"], "lede_en": _a["lede_en"],
        "body": BODY % dict(_a, extra=EXTRA[_slug], faq_extra=FAQX[_slug]),
    }
