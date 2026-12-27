# -*- coding: utf-8 -*-
"""Раздел «MCP / Чаты»: Heardly в ChatGPT и Claude.

Факты взяты из LiveTranscriber/backend/live-relay/README.md и кода релея (oauth.js, worker.js),
подписи в Настройках и окне доступа — из Localization.swift. Что проверено на живом сервере,
а что собрано по справке клиентов, сказано на страницах прямо.
"""

PAGES = {}

MCP_URL = "https://live.heardly.pro/mcp"

GROUP = {"group_ru": "MCP / Чаты", "group_en": "MCP / Chats"}


def video(slug: str, alt_ru: str, alt_en: str) -> str:
    """Закольцованный ролик без звука. Постер — кадр, где результат уже на экране."""
    one = (
        '<figure class="vid" lang="{lang}">'
        '<video autoplay muted loop playsinline preload="metadata" poster="video/{base}.webp" '
        'aria-label="{alt}" width="1230" height="705">'
        '<source src="video/{base}.mp4" type="video/mp4"></video>'
        '<figcaption>{cap}</figcaption></figure>'
    )
    return (
        one.format(lang="ru", base=slug, alt=alt_ru, cap=alt_ru)
        + "\n    "
        + one.format(lang="en", base=slug + "-en", alt=alt_en, cap=alt_en)
    )


NOT_VERIFIED_RU = (
    "Проверено на живом сервере только подключение Claude Code (вход, чтение звонка, завершение записи, отвязка). "
    "Остальные команды и шаги собраны по справке самих клиентов и у нас не запускались: "
    "названия пунктов меню в вашей версии приложения могут отличаться."
)
NOT_VERIFIED_EN = (
    "On the live server we have verified only the Claude Code connection (sign-in, reading a call, the end of a recording, unlinking). "
    "The other commands and steps follow the clients' own help and have not been run by us: "
    "menu names in your version of the app may differ."
)

# ───────────────────────────────────────────────────────────── overview
PAGES["mcp"] = {
    **GROUP,
    "title_ru": "Heardly в ChatGPT и Claude", "title_en": "Heardly in ChatGPT and Claude",
    "lede_ru": "Подключите Heardly к ChatGPT или Claude один раз — и во время звонка чат видит живую расшифровку, "
               "отвечает на вопросы по разговору и подсказывает, что спросить дальше.",
    "lede_en": "Connect Heardly to ChatGPT or Claude once, and during a call the chat sees the live transcript, "
               "answers questions about the conversation and suggests what to ask next.",
    "body": f"""
    <div class="note pro">
      <b><span lang="ru">Функция Pro</span><span lang="en">A Pro feature</span></b>
      <p><span lang="ru">Работает при активной подписке <a href="pricing.html">Pro</a>. Переключатель «Живой звонок в чатах» есть в Настройки → Система в версии 1.9.16 и новее.</span><span lang="en">Works with an active <a href="pricing.html">Pro</a> subscription. The “Live call in chats” switch is in Settings → System in version 1.9.16 and newer.</span></p>
    </div>

    <h2 id="what"><span lang="ru">Что вы получаете</span><span lang="en">What you get</span></h2>
    <div lang="ru">
      <ul>
        <li><b>Карточка живого звонка.</b> Напишите в чате <code>@Heardly</code> — появится карточка с расшифровкой: кто что сказал, статус записи, блок подсказок.</li>
        <li><b>Вопросы по звонку.</b> Спрашивайте обычным сообщением: «о чём договорились?», «какие возражения были?», «составь письмо по итогам». Чат отвечает по тексту текущего или недавнего звонка.</li>
        <li><b>Помощник на звонке.</b> Готовые помощники (продажи, custdev, интервью) слушают разговор и подсказывают вопросы и следующие шаги по скрипту. Можно сохранить свой скрипт: «сохрани мой скрипт продаж».</li>
      </ul>
      <p>Резюме и список задач делает сам чат по тексту звонка. Встроенного резюме в приложении Heardly нет.</p>
    </div>
    <div lang="en">
      <ul>
        <li><b>A live call card.</b> Type <code>@Heardly</code> in the chat and a card appears with the transcript: who said what, the recording status, a hints block.</li>
        <li><b>Questions about the call.</b> Ask in an ordinary message: “what did we agree?”, “which objections came up?”, “draft a follow-up email”. The chat answers from the text of the current or a recent call.</li>
        <li><b>A call copilot.</b> Ready-made assistants (sales, custdev, interview) listen to the conversation and suggest questions and next steps from a script. You can save your own script: “save my sales script”.</li>
      </ul>
      <p>The summary and the task list are made by the chat itself from the call text. The Heardly app has no built-in summary.</p>
    </div>

    <h2 id="how"><span lang="ru">Как это устроено</span><span lang="en">How it works</span></h2>
    <div lang="ru">
      <p>Распознавание, как и раньше, идёт на вашем Mac. Пока включена функция и идёт запись, Heardly раз в одну-две секунды отправляет на наш сервер-посредник <b>текст</b> звонка, не звук. Чат подключается к этому серверу по протоколу MCP и читает текст. Звонок остаётся доступным для вопросов и после остановки записи — последние три звонка.</p>
      <p>Вход без почты и пароля: клиент показывает короткий код, а Heardly на Mac спрашивает, разрешить ли доступ. Подробности и приватность — на странице <a href="mcp-copilot.html#privacy">«Помощник на звонке»</a> и в разделе <a href="privacy.html">Что уходит в интернет</a>.</p>
    </div>
    <div lang="en">
      <p>Recognition still happens on your Mac. While the feature is on and a call is recording, Heardly sends the call’s <b>text</b>, not audio, to our relay server once every second or two. The chat connects to that server over MCP and reads the text. A call stays available for questions after the recording stops — the last three calls.</p>
      <p>Signing in needs no email or password: the client shows a short code and Heardly on the Mac asks whether to allow access. Details and privacy are on the <a href="mcp-copilot.html#privacy">Call copilot</a> page and in <a href="privacy.html">What leaves your Mac</a>.</p>
    </div>

    <h2 id="url"><span lang="ru">Адрес и команды</span><span lang="en">The address and commands</span></h2>
    <div lang="ru">
      <p>Адрес сервера для любого клиента: <code>{MCP_URL}</code>. Подключение делается один раз на приложение, не на чат: дальше коннектор работает во всех чатах этого приложения. Заново входить нужно только после «Отвязать чаты» в настройках Heardly или когда закончится подписка.</p>
    </div>
    <div lang="en">
      <p>The server address for any client: <code>{MCP_URL}</code>. You connect once per app, not per chat: after that the connector works in every chat of that app. You only sign in again after “Unlink chats” in Heardly settings or when your subscription ends.</p>
    </div>
    <table class="ref">
      <tr>
        <th><span lang="ru">Клиент</span><span lang="en">Client</span></th>
        <th><span lang="ru">Что сделать</span><span lang="en">What to do</span></th>
      </tr>
      <tr><td>Claude Code</td><td><code>claude mcp add --scope user --transport http heardly {MCP_URL}</code><p><span lang="ru">Затем <code>/mcp</code> → heardly → Authenticate. Без <code>--scope user</code> сервер появится только в текущей папке проекта. <a href="mcp-claude.html#code">Подробнее</a>.</span><span lang="en">Then <code>/mcp</code> → heardly → Authenticate. Without <code>--scope user</code> the server shows up only in the current project folder. <a href="mcp-claude.html#code">More</a>.</span></p></td></tr>
      <tr><td>claude.ai, Claude Desktop</td><td><span lang="ru">Настройки → Коннекторы → добавить свой, вставить адрес; или <code>claude mcp add --web heardly {MCP_URL}</code> (платный план). <a href="mcp-claude.html#web">Подробнее</a>.</span><span lang="en">Settings → Connectors → add custom, paste the address; or <code>claude mcp add --web heardly {MCP_URL}</code> (paid plan). <a href="mcp-claude.html#web">More</a>.</span></td></tr>
      <tr><td>ChatGPT</td><td><span lang="ru">Настройки → Приложения → добавить свой коннектор по адресу (до публикации в каталоге). <a href="mcp-chatgpt.html">Подробнее</a>.</span><span lang="en">Settings → Apps → add a custom connector by address (until it is published in the catalog). <a href="mcp-chatgpt.html">More</a>.</span></td></tr>
      <tr><td>Codex</td><td><code>codex mcp add heardly --url {MCP_URL} &amp;&amp; codex mcp login heardly</code></td></tr>
      <tr><td>Hermes</td><td><code>hermes mcp add heardly --url {MCP_URL} --auth oauth</code></td></tr>
      <tr><td>VS Code</td><td><code>code --add-mcp '{{"name":"heardly","type":"http","url":"{MCP_URL}"}}'</code></td></tr>
    </table>

    <div class="note warn">
      <b><span lang="ru">Что проверено, а что нет</span><span lang="en">What is verified and what is not</span></b>
      <p><span lang="ru">{NOT_VERIFIED_RU} В Claude Desktop (чат) и Codex подключение не проверялось вовсе.</span><span lang="en">{NOT_VERIFIED_EN} In Claude Desktop (chat) and Codex the connection has not been tested at all.</span></p>
    </div>

    <h2 id="next"><span lang="ru">Дальше</span><span lang="en">Next</span></h2>
    <div class="cards">
      <a href="mcp-claude.html"><b><span lang="ru">Подключить Claude</span><span lang="en">Connect Claude</span></b><span><span lang="ru">claude.ai, Claude Desktop и Claude Code.</span><span lang="en">claude.ai, Claude Desktop and Claude Code.</span></span></a>
      <a href="mcp-chatgpt.html"><b><span lang="ru">Подключить ChatGPT</span><span lang="en">Connect ChatGPT</span></b><span><span lang="ru">Свой коннектор по адресу.</span><span lang="en">A custom connector by address.</span></span></a>
      <a href="mcp-copilot.html"><b><span lang="ru">Помощник на звонке</span><span lang="en">Call copilot</span></b><span><span lang="ru">Подсказки по скрипту и приватность.</span><span lang="en">Script-driven hints and privacy.</span></span></a>
    </div>
""",
}

# ───────────────────────────────────────────────────────────── Claude
PAGES["mcp-claude"] = {
    **GROUP,
    "title_ru": "Подключить Claude", "title_en": "Connect Claude",
    "lede_ru": "Добавьте адрес Heardly в claude.ai, Claude Desktop или Claude Code, сверьте короткий код в окне на Mac — и можно писать @Heardly.",
    "lede_en": "Add the Heardly address to claude.ai, Claude Desktop or Claude Code, compare the short code in the window on your Mac, and you can type @Heardly.",
    "body": f"""
    {video("mcp-claude", "Подключение Claude: добавить коннектор, вставить адрес, сверить код, разрешить в Heardly, написать @Heardly.", "Connecting Claude: add a connector, paste the address, compare the code, allow in Heardly, type @Heardly.")}

    <div class="note pro">
      <b><span lang="ru">Перед началом</span><span lang="en">Before you start</span></b>
      <p><span lang="ru">Нужны Heardly 1.9.16 или новее с активной подпиской <a href="pricing.html">Pro</a> и включённый переключатель «Живой звонок в чатах» (<a href="mcp-copilot.html#toggle">где он</a>). Адрес сервера: <code>{MCP_URL}</code>.</span><span lang="en">You need Heardly 1.9.16 or newer with an active <a href="pricing.html">Pro</a> subscription and the “Live call in chats” switch on (<a href="mcp-copilot.html#toggle">where it is</a>). The server address: <code>{MCP_URL}</code>.</span></p>
    </div>

    <h2 id="web"><span lang="ru">claude.ai и Claude Desktop</span><span lang="en">claude.ai and Claude Desktop</span></h2>
    <ol class="steps">
      <li>
        <b><span lang="ru">Откройте настройки коннекторов</span><span lang="en">Open the connector settings</span></b>
        <div lang="ru"><p>Настройки → Коннекторы → «Добавить свой коннектор».</p></div>
        <div lang="en"><p>Settings → Connectors → “Add custom connector”.</p></div>
      </li>
      <li>
        <b><span lang="ru">Вставьте адрес</span><span lang="en">Paste the address</span></b>
        <div lang="ru"><p>В поле «Название» напишите Heardly, в поле адреса вставьте <code>{MCP_URL}</code> и подтвердите.</p></div>
        <div lang="en"><p>Type Heardly in the Name field, paste <code>{MCP_URL}</code> into the address field and confirm.</p></div>
      </li>
    </ol>
    <figure>
      <img src="img/mcp-claude-connector.png" alt="Окно «Добавить свой коннектор» в настройках Claude: название Heardly и вставленный адрес сервера">
      <figcaption><span lang="ru">Окно добавления своего коннектора: название и адрес.</span><span lang="en">The custom connector dialog: a name and the address.</span></figcaption>
    </figure>
    <div lang="ru">
      <p>То же из терминала: <code>claude mcp add --web heardly {MCP_URL}</code> (нужен платный план Claude).</p>
    </div>
    <div lang="en">
      <p>The same from a terminal: <code>claude mcp add --web heardly {MCP_URL}</code> (needs a paid Claude plan).</p>
    </div>

    <h2 id="code"><span lang="ru">Claude Code</span><span lang="en">Claude Code</span></h2>
    <ol class="steps">
      <li>
        <b><span lang="ru">Добавьте сервер</span><span lang="en">Add the server</span></b>
        <pre><code>claude mcp add --scope user --transport http heardly {MCP_URL}</code></pre>
        <div lang="ru"><p>Без <code>--scope user</code> сервер появится только в папке текущего проекта.</p></div>
        <div lang="en"><p>Without <code>--scope user</code> the server shows up only in the current project folder.</p></div>
      </li>
      <li>
        <b><span lang="ru">Войдите</span><span lang="en">Sign in</span></b>
        <div lang="ru"><p>В Claude Code выполните <code>/mcp</code>, выберите heardly и нажмите Authenticate.</p></div>
        <div lang="en"><p>In Claude Code run <code>/mcp</code>, pick heardly and choose Authenticate.</p></div>
      </li>
    </ol>
    <figure>
      <img src="img/mcp-claude-code.png" alt="Терминал: команда claude mcp add, затем /mcp и пункт Authenticate для heardly">
      <figcaption><span lang="ru">Команда добавления и вход через /mcp.</span><span lang="en">The add command and signing in through /mcp.</span></figcaption>
    </figure>
    <div class="note tip">
      <b><span lang="ru">Другие клиенты</span><span lang="en">Other clients</span></b>
      <p><span lang="ru">Команды для Codex, Hermes и VS Code собраны на странице <a href="mcp.html#url">Heardly в ChatGPT и Claude</a>.</span><span lang="en">Commands for Codex, Hermes and VS Code are on the <a href="mcp.html#url">Heardly in ChatGPT and Claude</a> page.</span></p>
    </div>

    <h2 id="login"><span lang="ru">Вход: код и окно на Mac</span><span lang="en">Sign-in: the code and the window on your Mac</span></h2>
    <div lang="ru">
      <p>Почты и пароля нет. После добавления адреса (или после Authenticate) откроется браузер.</p>
    </div>
    <div lang="en">
      <p>There is no email or password. After you add the address (or choose Authenticate) a browser opens.</p>
    </div>
    <ol class="steps">
      <li>
        <b><span lang="ru">Найдите код на странице</span><span lang="en">Find the code on the page</span></b>
        <div lang="ru"><p>Страница «Подтвердите в Heardly» показывает короткий код, например <code>7K4-M9X</code>. Страница сейчас только на русском.</p></div>
        <div lang="en"><p>The “Подтвердите в Heardly” (Confirm in Heardly) page shows a short code, for example <code>7K4-M9X</code>. The page is currently in Russian only.</p></div>
      </li>
      <li>
        <b><span lang="ru">Сверьте код в Heardly</span><span lang="en">Compare the code in Heardly</span></b>
        <div lang="ru"><p>На Mac появится окно «Claude просит доступ к живым звонкам» с тем же кодом. Если код совпал, нажмите «Разрешить». Если нет или вы ничего не подключали, нажмите «Отклонить» и закройте страницу.</p></div>
        <div lang="en"><p>A window on your Mac says “Claude asks for access to live calls” and shows a code. If it matches, press Allow. If it does not, or you did not connect anything, press Deny and close the page.</p></div>
      </li>
      <li>
        <b><span lang="ru">Вернитесь в чат</span><span lang="en">Return to the chat</span></b>
        <div lang="ru"><p>Страница в браузере перейдёт дальше сама. Напишите <code>@Heardly</code> во время звонка.</p></div>
        <div lang="en"><p>The browser page moves on by itself. Type <code>@Heardly</code> during a call.</p></div>
      </li>
    </ol>
    <figure>
      <img src="img/mcp-browser-code.png" alt="Страница «Подтвердите в Heardly» в браузере с крупным кодом 7K4-M9X">
      <figcaption><span lang="ru">Страница в браузере: код для сверки.</span><span lang="en">The browser page: the code to compare.</span></figcaption>
    </figure>
    <figure>
      <img src="img/mcp-allow.png" alt="Окно Heardly на Mac: Claude просит доступ к живым звонкам, код 7K4-M9X, кнопки «Отклонить» и «Разрешить»">
      <figcaption><span lang="ru">Окно Heardly на Mac. Разрешайте, только если код совпадает.</span><span lang="en">The Heardly window on the Mac. Allow only if the code matches.</span></figcaption>
    </figure>
    <figure>
      <img src="img/mcp-live-card.png" alt="Чат: сообщение @Heardly и карточка Heardly Live со статусом записи, репликами и блоком подсказок">
      <figcaption><span lang="ru">Результат: карточка живого звонка прямо в чате.</span><span lang="en">The result: the live call card right in the chat.</span></figcaption>
    </figure>
    <p lang="ru" class="d-small">Снимки нарисованы для документации: интерфейс упрощён, реплики вымышлены.</p>
    <p lang="en" class="d-small">The images are drawn for the docs: the interface is simplified and the lines are made up.</p>

    <div class="note warn">
      <b><span lang="ru">Что проверено, а что нет</span><span lang="en">What is verified and what is not</span></b>
      <p><span lang="ru">{NOT_VERIFIED_RU}</span><span lang="en">{NOT_VERIFIED_EN}</span></p>
    </div>

    <h2 id="fix"><span lang="ru">Если не получается</span><span lang="en">If it does not work</span></h2>
    <ul lang="ru">
      <li><b>«Not authenticated» или просит войти.</b> Выполните <code>/mcp</code> → heardly → Authenticate ещё раз. Если вы нажимали «Отвязать чаты» или кончилась подписка, вход нужен заново.</li>
      <li><b>Окно на Mac не появилось.</b> Heardly должен быть запущен, а переключатель «Живой звонок в чатах» включён. Нажмите «Открыть Heardly» на странице в браузере.</li>
      <li><b>Карточка пишет, что записи нет или обновлений нет.</b> Heardly не запущен, Mac спит или запись не идёт. Начните запись в Heardly; остановленный звонок остаётся доступным для вопросов.</li>
    </ul>
    <ul lang="en">
      <li><b>“Not authenticated”, or it asks to sign in.</b> Run <code>/mcp</code> → heardly → Authenticate again. If you pressed “Unlink chats” or your subscription ended, you need to sign in anew.</li>
      <li><b>No window on the Mac.</b> Heardly must be running with the “Live call in chats” switch on. Press “Открыть Heardly” (Open Heardly) on the browser page.</li>
      <li><b>The card says there is no recording or no updates.</b> Heardly is not running, the Mac is asleep or nothing is recording. Start a recording in Heardly; a stopped call stays available for questions.</li>
    </ul>
""",
}

# ───────────────────────────────────────────────────────────── ChatGPT
PAGES["mcp-chatgpt"] = {
    **GROUP,
    "title_ru": "Подключить ChatGPT", "title_en": "Connect ChatGPT",
    "lede_ru": "ChatGPT подключается к Heardly по адресу, как свой коннектор: пока Heardly не опубликован в каталоге ChatGPT, добавляйте его вручную.",
    "lede_en": "ChatGPT connects to Heardly by address as a custom connector: until Heardly is published in the ChatGPT catalog, you add it by hand.",
    "body": f"""
    {video("mcp-chatgpt", "Подключение ChatGPT: свой коннектор, адрес, код, разрешить в Heardly, @Heardly.", "Connecting ChatGPT: a custom connector, the address, the code, allow in Heardly, @Heardly.")}

    <div class="note warn">
      <b><span lang="ru">Доступность зависит от вашего тарифа</span><span lang="en">Availability depends on your plan</span></b>
      <p><span lang="ru">По справке OpenAI (проверено 8 декабря 2026), подключение своих MCP-серверов в ChatGPT доступно на тарифах Business и Enterprise/Edu; на Pro можно подключать свои MCP-серверы с правами только на чтение. Режим разработчика в актуальной версии включать не нужно: при добавлении вы подтверждаете предупреждение о рисках. Условия OpenAI меняются, поэтому сверяйтесь с их <a href="https://help.openai.com/en/articles/12584461-developer-mode-and-custom-mcp-connectors-for-chatgpt">справкой</a>. Мы подключение ChatGPT не проверяли.</span><span lang="en">According to OpenAI’s help (checked 8 December 2026), connecting your own MCP servers in ChatGPT is available on Business and Enterprise/Edu plans; on Pro you can connect custom MCP servers with read-only permissions. In the current version you do not need to turn Developer mode on: you acknowledge a risk warning when you add a server. OpenAI’s terms change, so check their <a href="https://help.openai.com/en/articles/12584461-developer-mode-and-custom-mcp-connectors-for-chatgpt">help article</a>. We have not tested the ChatGPT connection ourselves.</span></p>
    </div>

    <h2 id="add"><span lang="ru">Добавить коннектор</span><span lang="en">Add the connector</span></h2>
    <ol class="steps">
      <li>
        <b><span lang="ru">Откройте раздел приложений</span><span lang="en">Open the apps section</span></b>
        <div lang="ru"><p>Настройки → Приложения. В новых версиях ChatGPT этот раздел может называться «Плагины» — ищите добавление своего коннектора.</p></div>
        <div lang="en"><p>Settings → Apps. In newer ChatGPT versions this section may be called “Plugins” — look for the option to add a custom connector.</p></div>
      </li>
      <li>
        <b><span lang="ru">Вставьте адрес</span><span lang="en">Paste the address</span></b>
        <div lang="ru"><p>Название — Heardly, адрес — <code>{MCP_URL}</code>, авторизация — OAuth. Подтвердите предупреждение о рисках и создайте коннектор.</p></div>
        <div lang="en"><p>Name it Heardly, use <code>{MCP_URL}</code> as the address and OAuth for authentication. Acknowledge the risk warning and create the connector.</p></div>
      </li>
      <li>
        <b><span lang="ru">Сверьте код</span><span lang="en">Compare the code</span></b>
        <div lang="ru"><p>Вход тот же, что в Claude: в браузере откроется страница с кодом, на Mac появится окно Heardly, сверьте код и нажмите «Разрешить». Шаги и снимки — на странице <a href="mcp-claude.html#login">Подключить Claude</a>; в окне вместо «Claude» будет «ChatGPT».</p></div>
        <div lang="en"><p>Signing in is the same as with Claude: a browser page with a code opens, a Heardly window appears on the Mac, compare the code and press Allow. Steps and images are on <a href="mcp-claude.html#login">Connect Claude</a>; the window will say “ChatGPT” instead of “Claude”.</p></div>
      </li>
    </ol>
    <figure>
      <img src="img/mcp-chatgpt-apps.png" alt="Окно нового коннектора в настройках ChatGPT: название Heardly, адрес сервера, авторизация OAuth">
      <figcaption><span lang="ru">Окно нового коннектора. Подписи полей в вашей версии могут отличаться.</span><span lang="en">The new connector dialog. Field labels in your version may differ.</span></figcaption>
    </figure>

    <h2 id="use"><span lang="ru">Как пользоваться</span><span lang="en">Using it</span></h2>
    <div lang="ru">
      <p>Во время звонка напишите в чате <code>@Heardly</code> — откроется карточка с расшифровкой. Вопросы по звонку задавайте обычным сообщением. Помощника на звонке запускают фразой «запусти помощника на звонке, продажи»: подробности на странице <a href="mcp-copilot.html">Помощник на звонке</a>.</p>
    </div>
    <div lang="en">
      <p>During a call type <code>@Heardly</code> in the chat and the transcript card opens. Ask about the call in an ordinary message. The call assistant starts with the phrase “start the call assistant, sales”: see the <a href="mcp-copilot.html">Call copilot</a> page.</p>
    </div>

    <h2 id="fix"><span lang="ru">Если не получается</span><span lang="en">If it does not work</span></h2>
    <ul lang="ru">
      <li><b>Нет пункта для своего коннектора.</b> Скорее всего, он недоступен на вашем тарифе или отключён администратором рабочего пространства (в Enterprise/Edu приложения по умолчанию выключены).</li>
      <li><b>Окно на Mac не появилось или код не совпал.</b> Heardly должен быть запущен с включённым «Живой звонок в чатах»; если код не совпал, нажмите «Отклонить».</li>
      <li><b>Карточка не обновляется.</b> Проверьте, что запись в Heardly идёт и Mac не спит.</li>
    </ul>
    <ul lang="en">
      <li><b>No option for a custom connector.</b> Most likely it is not available on your plan or has been turned off by a workspace admin (in Enterprise/Edu, apps are off by default).</li>
      <li><b>No window on the Mac, or the code did not match.</b> Heardly must be running with “Live call in chats” on; if the code does not match, press Deny.</li>
      <li><b>The card does not update.</b> Check that a recording is running in Heardly and the Mac is awake.</li>
    </ul>
    <div class="note warn">
      <b><span lang="ru">Что проверено, а что нет</span><span lang="en">What is verified and what is not</span></b>
      <p><span lang="ru">Подключение ChatGPT у нас не проверялось: шаги собраны по справке OpenAI и могут отличаться в вашей версии интерфейса. {NOT_VERIFIED_RU}</span><span lang="en">We have not tested the ChatGPT connection: the steps follow OpenAI’s help and may differ in your version of the interface. {NOT_VERIFIED_EN}</span></p>
    </div>
""",
}

# ───────────────────────────────────────────────────────────── copilot
PAGES["mcp-copilot"] = {
    **GROUP,
    "title_ru": "Помощник на звонке", "title_en": "Call copilot",
    "lede_ru": "Во время разговора чат подсказывает вопросы и следующие шаги по скрипту: готовому (продажи, custdev, интервью) или вашему.",
    "lede_en": "During a conversation the chat suggests questions and next steps from a script: a ready-made one (sales, custdev, interview) or your own.",
    "body": f"""
    <h2 id="toggle"><span lang="ru">Включите в Heardly</span><span lang="en">Turn it on in Heardly</span></h2>
    <div lang="ru">
      <p>Откройте Настройки → Система и включите «Живой звонок в чатах». Приложение само привяжет ваш Mac по лицензии, отдельный вход в Heardly не нужен. Выключатель — это пауза: привязка остаётся, чаты просто перестают видеть звонок.</p>
      <p>Строка с переключателем есть в Heardly 1.9.16 и новее.</p>
    </div>
    <div lang="en">
      <p>Open Settings → System and turn on “Live call in chats”. The app links your Mac itself through your licence; no separate sign-in in Heardly is needed. The switch is a pause: the link stays, the chats just stop seeing the call.</p>
      <p>The switch is in Heardly 1.9.16 and newer.</p>
    </div>
    <figure>
      <img src="img/mcp-settings.png" alt="Настройки Heardly, раздел «Система»: переключатель «Живой звонок в чатах» и строка «Отвязать чаты»">
      <figcaption><span lang="ru">Настройки → Система: переключатель и кнопка «Отвязать».</span><span lang="en">Settings → System: the switch and the Unlink button.</span></figcaption>
    </figure>
    <div class="note tip">
      <b><span lang="ru">Сначала подключите чат</span><span lang="en">Connect a chat first</span></b>
      <p><span lang="ru">Один раз добавьте Heardly в <a href="mcp-claude.html">Claude</a> или <a href="mcp-chatgpt.html">ChatGPT</a>: после этого всё ниже работает в любом чате этого приложения.</span><span lang="en">Add Heardly once in <a href="mcp-claude.html">Claude</a> or <a href="mcp-chatgpt.html">ChatGPT</a>: after that everything below works in any chat of that app.</span></p>
    </div>

    <h2 id="start"><span lang="ru">Запустите помощника</span><span lang="en">Start an assistant</span></h2>
    <ol class="steps">
      <li>
        <b><span lang="ru">Начните звонок</span><span lang="en">Start a call</span></b>
        <div lang="ru"><p>Запустите запись в Heardly, как обычно: <a href="live.html">запись звонка</a>.</p></div>
        <div lang="en"><p>Start a recording in Heardly as usual: <a href="live.html">recording a call</a>.</p></div>
      </li>
      <li>
        <b><span lang="ru">Позовите Heardly в чате</span><span lang="en">Call Heardly in the chat</span></b>
        <div lang="ru"><p>Напишите <code>@Heardly</code> в ChatGPT или Claude — откроется карточка с расшифровкой.</p></div>
        <div lang="en"><p>Type <code>@Heardly</code> in ChatGPT or Claude and the transcript card opens.</p></div>
      </li>
      <li>
        <b><span lang="ru">Выберите помощника</span><span lang="en">Pick an assistant</span></b>
        <div lang="ru"><p>Помощник слушает звонок и подсказывает вопросы по скрипту. Как его запустить в вашем клиенте — в таблице ниже.</p></div>
        <div lang="en"><p>The assistant listens to the call and suggests questions from the script. How to start it in your client is in the table below.</p></div>
      </li>
    </ol>
    <figure>
      <img src="img/mcp-copilot.png" alt="Чат: просьба запустить помощника на звонке для продаж и карточка Heardly Live с подсказкой">
      <figcaption><span lang="ru">Помощник запущен: карточка показывает расшифровку и подсказку.</span><span lang="en">The assistant is running: the card shows the transcript and a hint.</span></figcaption>
    </figure>
    <table class="ref">
      <tr>
        <th><span lang="ru">Клиент</span><span lang="en">Client</span></th>
        <th><span lang="ru">Как запустить</span><span lang="en">How to start</span></th>
      </tr>
      <tr><td>Claude Code</td><td><span lang="ru">Команда <code>/mcp__heardly__sales</code> (также <code>custdev</code>, <code>interview</code>).</span><span lang="en">The command <code>/mcp__heardly__sales</code> (also <code>custdev</code>, <code>interview</code>).</span></td></tr>
      <tr><td>claude.ai, Claude Desktop</td><td><span lang="ru">Меню «+» → Heardly → выбрать помощника.</span><span lang="en">The “+” menu → Heardly → pick an assistant.</span></td></tr>
      <tr><td>ChatGPT</td><td><span lang="ru">Напишите: «запусти помощника на звонке, продажи».</span><span lang="en">Write: “start the call assistant, sales”.</span></td></tr>
    </table>
    <div class="note warn">
      <b><span lang="ru">Что проверено, а что нет</span><span lang="en">What is verified and what is not</span></b>
      <p><span lang="ru">Из таблицы на живом сервере проверен только Claude Code. Остальные способы собраны по описанию клиентов и могут выглядеть иначе в вашей версии; Claude Desktop и Codex у нас не проверялись.</span><span lang="en">From this table only Claude Code was verified on the live server. The other ways follow the clients’ descriptions and may look different in your version; Claude Desktop and Codex have not been tested by us.</span></p>
    </div>

    <h2 id="loop"><span lang="ru">Как помощник слушает</span><span lang="en">How the assistant listens</span></h2>
    <div lang="ru">
      <p>Помощник работает циклом: вызывает инструмент <code>listen_to_call</code>, тот ждёт до 25 секунд новых реплик и возвращает только новые, а чат отвечает подсказкой и слушает дальше. Предел длины одного хода у каждого клиента свой, поэтому долгий ход может оборваться. Если так вышло, запустите помощника снова.</p>
    </div>
    <div lang="en">
      <p>The assistant works in a loop: it calls the <code>listen_to_call</code> tool, which waits up to 25 seconds for new lines and returns only the new ones, and the chat answers with a hint and keeps listening. Each client has its own limit on how long one turn may run, so a long turn can be cut off. If that happens, just start the assistant again.</p>
    </div>

    <h2 id="script"><span lang="ru">Свой скрипт</span><span lang="en">Your own script</span></h2>
    <div lang="ru">
      <p>Напишите в чате «сохрани мой скрипт продаж» и вставьте текст. Скрипт сохранится на сервере за вашим аккаунтом (до 20 скриптов, до 12 000 знаков каждый), появится в списке помощников и сразу пригодится на следующем звонке. Менеджеры получают его, когда входят под тем же аккаунтом; общих рабочих пространств для команды пока нет. Удалить скрипт: «удали мой скрипт продаж» (инструмент <code>delete_call_script</code>).</p>
    </div>
    <div lang="en">
      <p>Write “save my sales script” in the chat and paste the text. The script is stored on the server under your account (up to 20 scripts, 12,000 characters each), appears in the assistant list and is ready for the next call. Managers get it when they sign in under the same account; there are no shared team workspaces yet. To delete a script: “delete my sales script” (the <code>delete_call_script</code> tool).</p>
    </div>

    <h2 id="privacy"><span lang="ru">Приватность</span><span lang="en">Privacy</span></h2>
    <div lang="ru">
      <ul>
        <li>На сервер уходит только <b>текст</b> звонка; звук остаётся на Mac, распознавание локальное.</li>
        <li>Текст хранится в отдельном хранилище на вашего владельца: последние три звонка, до 400 000 знаков. Больше ничего не хранится; чужие записи оттуда прочитать нельзя.</li>
        <li>Текст, который чат прочитал, обрабатывается самим ChatGPT или Claude по правилам их провайдера.</li>
        <li>«Отвязать чаты» в настройках Heardly сразу отзывает доступ всех подключённых чатов и стирает копию последних звонков с сервера. Чтобы подключить снова, добавьте Heardly в чате заново.</li>
      </ul>
      <p>Предупредите собеседников о записи так же, как и при обычной <a href="live.html">записи звонка</a>.</p>
    </div>
    <div lang="en">
      <ul>
        <li>Only the call’s <b>text</b> goes to the server; audio stays on your Mac and recognition is local.</li>
        <li>The text lives in a separate store for you as the owner: the last three calls, up to 400,000 characters. Nothing else is stored, and other people’s records cannot be read from it.</li>
        <li>Text that a chat reads is processed by ChatGPT or Claude under their provider’s rules.</li>
        <li>“Unlink chats” in Heardly settings immediately revokes the access of every connected chat and erases the copy of the last calls from the server. To connect again, add Heardly in the chat once more.</li>
      </ul>
      <p>Tell the other side about the recording, just as with an ordinary <a href="live.html">call recording</a>.</p>
    </div>

    <h2 id="fix"><span lang="ru">Если не получается</span><span lang="en">If it does not work</span></h2>
    <ul lang="ru">
      <li><b>Чат пишет «not authenticated» или просит войти.</b> Пройдите вход заново: <a href="mcp-claude.html#login">код и окно на Mac</a>. Нужен он после «Отвязать чаты» и когда кончилась подписка.</li>
      <li><b>Звонка не видно.</b> Heardly запущен, запись идёт, переключатель «Живой звонок в чатах» включён? Если Mac спит или приложение закрыто, карточка не обновляется; через полторы минуты тишины запись считается оконченной.</li>
      <li><b>Помощник замолчал посреди звонка.</b> Ход оборвался по лимиту клиента — запустите помощника снова.</li>
    </ul>
    <ul lang="en">
      <li><b>The chat says “not authenticated” or asks to sign in.</b> Sign in again: <a href="mcp-claude.html#login">the code and the window on your Mac</a>. You need it after “Unlink chats” and when your subscription ends.</li>
      <li><b>The call is not visible.</b> Is Heardly running, a recording going and “Live call in chats” on? If the Mac is asleep or the app is closed, the card does not update; after a minute and a half of silence the recording counts as ended.</li>
      <li><b>The assistant went quiet in the middle of a call.</b> The turn was cut off by the client’s limit — start the assistant again.</li>
    </ul>
""",
}
