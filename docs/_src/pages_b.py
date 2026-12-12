# -*- coding: utf-8 -*-
"""Разделы «Диктовка» и «Звонки и встречи»."""

PAGES = {}

PAGES["dictation"] = {
    "group_ru": "Диктовка", "group_en": "Dictation",
    "title_ru": "Как диктовать", "title_en": "How to dictate",
    "lede_ru": "Диктовка работает в любом приложении, где есть текстовое поле. "
               "Heardly вставляет готовый текст туда, где стоит курсор, и не трогает то, что уже написано.",
    "lede_en": "Dictation works in any app with a text field. "
               "Heardly inserts the finished text where your cursor is and leaves what you already wrote alone.",
    "body": """
    <h2 id="key"><span lang="ru">Горячая клавиша</span><span lang="en">The shortcut</span></h2>
    <div lang="ru">
      <p>По умолчанию это правый <kbd>⌘</kbd> — клавиша, которая в большинстве раскладок ничем не занята. Сменить её можно в <a href="settings.html">Настройках → Основные</a>: нажмите на поле с сочетанием и наберите своё.</p>
      <p>Подойдёт как одиночный модификатор (правый <kbd>⌥</kbd>, правый <kbd>⌃</kbd>), так и сочетание вроде <kbd>⌥</kbd> + <kbd>Space</kbd>.</p>
    </div>
    <div lang="en">
      <p>The default is the right <kbd>⌘</kbd> — a key most layouts leave unused. You can change it in <a href="settings.html">Settings → General</a>: click the shortcut field and press the keys you want.</p>
      <p>A lone modifier works (right <kbd>⌥</kbd>, right <kbd>⌃</kbd>), and so does a combination such as <kbd>⌥</kbd> + <kbd>Space</kbd>.</p>
    </div>

    <h3 id="modes"><span lang="ru">Нажатие или удержание</span><span lang="en">Toggle or hold</span></h3>
    <table class="ref">
      <tr>
        <td><span lang="ru">Нажатие</span><span lang="en">Toggle</span></td>
        <td><span lang="ru">Одно нажатие включает запись, второе выключает. Удобно для длинных мыслей: руки свободны.</span><span lang="en">One press starts recording, another stops it. Good for longer thoughts — your hands stay free.</span></td>
      </tr>
      <tr>
        <td><span lang="ru">Удержание</span><span lang="en">Hold</span></td>
        <td><span lang="ru">Запись идёт, пока клавиша зажата. Удобно для коротких реплик: отпустил — и текст уже на месте.</span><span lang="en">Recording runs while the key is held. Good for short remarks — let go and the text is already there.</span></td>
      </tr>
    </table>
    <div lang="ru"><p>Режим переключается в <a href="settings.html">Настройках → Основные</a>, строка «Активация диктовки при».</p></div>
    <div lang="en"><p>You switch modes in <a href="settings.html">Settings → General</a>, the “Activation” row.</p></div>

    <figure>
      <img src="img/settings-general.png" alt="Раздел «Основные» в настройках Heardly: горячая клавиша, активация диктовки, микрофон, язык распознавания">
      <figcaption><span lang="ru">Горячая клавиша и режим активации — в разделе «Основные».</span><span lang="en">The shortcut and the activation mode live in the General section.</span></figcaption>
    </figure>

    <h2 id="insert"><span lang="ru">Куда попадает текст</span><span lang="en">Where the text goes</span></h2>
    <div lang="ru">
      <p>Heardly вставляет текст в активное поле там, где стоит курсор. Чтобы вставка выглядела как продолжение фразы, а не как кусок из другого письма, приложение смотрит на последние символы перед курсором.</p>
      <ul>
        <li>Если перед курсором конец предложения, новая фраза начнётся с заглавной буквы.</li>
        <li>Если вы остановились посреди фразы, текст продолжится со строчной.</li>
        <li>Если в поле что-то выделено, продиктованное заменит выделенное — так удобно переписывать абзац голосом.</li>
      </ul>
      <p>Для вставки используется буфер обмена, но прежнее содержимое буфера Heardly возвращает сразу после вставки — скопированная ссылка или пароль никуда не денутся.</p>
    </div>
    <div lang="en">
      <p>Heardly inserts the text into the active field at the cursor. So the insert reads as a continuation rather than a fragment from somewhere else, the app looks at the characters just before the cursor.</p>
      <ul>
        <li>If a sentence ended right before the cursor, the new one starts with a capital letter.</li>
        <li>If you stopped mid-sentence, the text continues in lower case.</li>
        <li>If something is selected in the field, the dictated text replaces it — a convenient way to rewrite a paragraph by voice.</li>
      </ul>
      <p>The insert goes through the clipboard, but Heardly puts the previous contents straight back — a link or a password you had copied is not lost.</p>
    </div>

    <h2 id="cancel"><span lang="ru">Отмена</span><span lang="en">Cancelling</span></h2>
    <div lang="ru">
      <p><kbd>esc</kbd> прерывает диктовку в любой момент: панель закрывается, в поле ничего не вставляется. Если нажать его, пока вы ещё говорите, запись выбрасывается целиком и в <a href="history.html">Историю</a> не попадает. Если текст уже распознан и Heardly только собирается его вставить, он останется в Истории.</p>
    </div>
    <div lang="en">
      <p><kbd>esc</kbd> stops dictation at any point: the bar closes and nothing is inserted. Pressed while you are still speaking, it throws the recording away and nothing reaches <a href="history.html">History</a>. If the text is already recognised and Heardly is about to insert it, it stays in History.</p>
    </div>

    <h2 id="quality"><span lang="ru">Как получить текст поточнее</span><span lang="en">Getting a cleaner result</span></h2>
    <div lang="ru">
      <ul>
        <li>Говорите обычным темпом. Диктовка по слогам распознаётся хуже, а не лучше.</li>
        <li>Знаки препинания проговаривать не нужно — модель расставляет их сама.</li>
        <li>Имена, названия продуктов и профессиональные сокращения занесите в <a href="replacements.html">словарь замен</a>, иначе они будут всплывать в разных написаниях.</li>
        <li>Если вокруг шумно или играет музыка, выберите, что делать со <a href="muffle.html">звуком других приложений</a> на время диктовки.</li>
      </ul>
    </div>
    <div lang="en">
      <ul>
        <li>Speak at your normal pace. Over-articulating makes recognition worse, not better.</li>
        <li>Don’t say the punctuation out loud — the model places it for you.</li>
        <li>Put names, product names and trade abbreviations into the <a href="replacements.html">replacement list</a>, or they will keep coming back spelled differently.</li>
        <li>If the room is noisy or music is playing, choose what happens to <a href="muffle.html">other apps’ sound</a> while you dictate.</li>
      </ul>
    </div>
    <!-- pillar-start -->
    <h2 id="languages"><span lang="ru">Языки и работа без интернета</span><span lang="en">Languages and working offline</span></h2>
    <div lang="ru">
      <p>Heardly понимает русский и ещё 24 европейских языка. По умолчанию язык определяется сам, а в <a href="settings.html">Настройках → Основные</a> его можно выбрать из списка: русский, английский, украинский, немецкий, французский, испанский, итальянский, португальский, китайский, японский, корейский, арабский, турецкий, польский, нидерландский, шведский, хинди. Выбор языка на точность не влияет, потому что модель сама определяет язык каждой фразы: он только подсказывает, какие слова-паразиты убирать.</p>
      <p>Распознавание целиком идёт на вашем Mac. После того как модель скачана (один раз, около 600 МБ), интернет для диктовки не нужен: она работает в самолёте и в поезде. Подробнее — <a href="model.html">Модель и языки</a>.</p>
    </div>
    <div lang="en">
      <p>Heardly understands Russian and 24 other European languages. The language is detected automatically by default, and in <a href="settings.html">Settings → General</a> you can pick one from the list: Russian, English, Ukrainian, German, French, Spanish, Italian, Portuguese, Chinese, Japanese, Korean, Arabic, Turkish, Polish, Dutch, Swedish, Hindi. The choice does not affect accuracy, because the model detects the language of each phrase itself: it only tells Heardly which filler words to remove.</p>
      <p>Recognition runs entirely on your Mac. Once the model is downloaded (once, about 600 MB), dictation needs no internet: it works on a plane and on a train. More in <a href="model.html">Model and languages</a>.</p>
    </div>

    <h2 id="after"><span lang="ru">Что остаётся после диктовки</span><span lang="en">What is left after you dictate</span></h2>
    <div lang="ru">
      <p>Каждая диктовка сохраняется в <a href="history.html">Истории</a>, в разделе «Диктовки», даже если вставка в поле не сработала. Так текст не теряется. Записи хранятся только на вашем Mac, как обычные текстовые файлы в <a href="folder.html">папке расшифровок</a> (по умолчанию <code>~/Documents/Heardly</code>). Облака и синхронизации у Heardly нет.</p>
      <p>Пока вы говорите, Heardly показывает <a href="dictation-bar.html">панель диктовки</a>: по волне видно, что микрофон слышит голос, а справа идёт таймер.</p>
    </div>
    <div lang="en">
      <p>Every dictation is saved to <a href="history.html">History</a>, in the “Dictations” section, even if inserting into the field did not work. So the text is never lost. Records are stored only on your Mac, as plain text files in the <a href="folder.html">transcripts folder</a> (<code>~/Documents/Heardly</code> by default). Heardly has no cloud and no sync.</p>
      <p>While you speak, Heardly shows the <a href="dictation-bar.html">dictation bar</a>: the wave shows that the microphone hears you, and a timer runs on the right.</p>
    </div>

    <h2 id="price"><span lang="ru">Сколько это стоит</span><span lang="en">What it costs</span></h2>
    <div lang="ru">
      <p>Диктовка в бесплатной версии без лимита: лимит в 40 минут относится только к звонкам и файлам. Первые 14 дней открыты все функции Pro без карты. Цены Pro и условия — <a href="pricing.html">Бесплатно, пробный период и Pro</a>.</p>
    </div>
    <div lang="en">
      <p>Dictation in the free version has no limit: the 40-minute limit applies only to calls and files. All Pro features are open for the first 14 days with no card. Pro prices and terms: <a href="pricing.html">Free, trial and Pro</a>.</p>
    </div>

    <h2 id="troubleshooting"><span lang="ru">Если текст не вставляется</span><span lang="en">If the text does not go in</span></h2>
    <div lang="ru">
      <p>Почти всегда дело в разрешении «Универсальный доступ»: откройте «Системные настройки» → «Конфиденциальность и безопасность» → «Универсальный доступ» и проверьте, что Heardly там включён. После обновления macOS иногда сбрасывает его, тогда переключите тумблер заново. Если панель не появляется совсем, горячую клавишу перехватила другая программа: назначьте другое сочетание. Полный разбор — на странице <a href="fix-dictation.html">Текст не вставляется</a>.</p>
    </div>
    <div lang="en">
      <p>Almost always it is the Accessibility permission: open System Settings → Privacy &amp; Security → Accessibility and check that Heardly is switched on. After an update macOS sometimes resets it, and then you flip the switch again. If the bar does not appear at all, another program has taken the hotkey: assign a different combination. The full walkthrough is on the <a href="fix-dictation.html">Text is not inserted</a> page.</p>
    </div>

    <h2 id="faq"><span lang="ru">Частые вопросы</span><span lang="en">FAQ</span></h2>
    <h3 id="faq1"><span lang="ru">Работает ли диктовка в терминале и в Claude Code?</span><span lang="en">Does dictation work in the terminal and in Claude Code?</span></h3>
    <div lang="ru"><p>Heardly вставляет текст в любое поле, где стоит курсор, в том числе в терминал. Сценарий разобран на странице <a href="../use-cases/dictate-prompts.html">Длинные промпты для Claude Code, Cursor и ChatGPT голосом</a>.</p></div>
    <div lang="en"><p>Heardly inserts text into any field where the cursor is, a terminal included. The scenario is covered on <a href="../use-cases/dictate-prompts.html">Dictate long prompts into Claude Code, Cursor and ChatGPT</a>.</p></div>
    <h3 id="faq2"><span lang="ru">Что с тем, что у меня в буфере обмена?</span><span lang="en">What happens to what is on my clipboard?</span></h3>
    <div lang="ru"><p>Для вставки используется буфер обмена, но прежнее содержимое Heardly возвращает сразу после вставки: скопированная ссылка или пароль никуда не денутся.</p></div>
    <div lang="en"><p>The insert goes through the clipboard, but Heardly puts the previous contents straight back: a link or a password you had copied is not lost.</p></div>
    <h3 id="faq3"><span lang="ru">Нужно ли проговаривать знаки препинания?</span><span lang="en">Do I have to say the punctuation out loud?</span></h3>
    <div lang="ru"><p>Нет, модель расставляет знаки препинания сама. Говорите обычным темпом: диктовка по слогам распознаётся хуже.</p></div>
    <div lang="en"><p>No, the model places the punctuation itself. Speak at your normal pace: over-articulating is recognised worse.</p></div>
    <h3 id="faq4"><span lang="ru">Как сменить горячую клавишу?</span><span lang="en">How do I change the hotkey?</span></h3>
    <div lang="ru"><p>В Настройках → Основные: нажмите на поле с сочетанием и наберите своё. Подойдёт одиночный модификатор (правый ⌥, правый ⌃) или сочетание вроде ⌥ + Space.</p></div>
    <div lang="en"><p>In Settings → General: click the shortcut field and press the keys you want. A lone modifier (right ⌥, right ⌃) or a combination such as ⌥ + Space works.</p></div>
    <h3 id="faq5"><span lang="ru">Чем Heardly отличается от встроенной диктовки macOS?</span><span lang="en">How is Heardly different from the built-in macOS dictation?</span></h3>
    <div lang="ru"><p>Подробное сравнение — в гайде <a href="../guides/dictation-on-mac.html">Диктовка на Mac: встроенная и приложения</a>.</p></div>
    <div lang="en"><p>A detailed comparison is in the guide <a href="../guides/dictation-on-mac.html">Dictation on Mac: built-in vs apps</a>.</p></div>
    <!-- pillar-end -->

""",
}

PAGES["dictation-bar"] = {
    "group_ru": "Диктовка", "group_en": "Dictation",
    "title_ru": "Панель диктовки", "title_en": "The dictation bar",
    "lede_ru": "Пока вы говорите, Heardly показывает небольшую панель: по ней видно, что микрофон слышит голос, "
               "сколько идёт запись и какими клавишами остановить или отменить.",
    "lede_en": "While you speak, Heardly shows a small bar: it tells you the microphone hears you, "
               "how long the recording has been running, and which keys stop or cancel it.",
    "body": """
    <h2 id="large"><span lang="ru">Большая панель</span><span lang="en">The large bar</span></h2>
    <figure>
      <img src="img/dictation-bar-large.png" alt="Большая панель диктовки: волна голоса, таймер, подсказки «Стоп» и «Отмена»">
      <figcaption><span lang="ru">Большая панель появляется внизу экрана. Подсказки показывают текущее сочетание клавиш — на снимке выбрано своё, по умолчанию стоит правый ⌘.</span><span lang="en">The large bar appears at the bottom of the screen. The hints show the current shortcut — a custom one in this shot; the default is the right ⌘.</span></figcaption>
    </figure>
    <div lang="ru">
      <p>Волна показывает уровень звука: если она не двигается, пока вы говорите, Heardly вас не слышит — смотрите <a href="fix-mic.html">Микрофон и Bluetooth</a>. Справа идёт таймер записи.</p>
    </div>
    <div lang="en">
      <p>The waveform shows the input level. If it stays flat while you speak, Heardly cannot hear you — see <a href="fix-mic.html">Microphone and Bluetooth</a>. The recording timer runs on the right.</p>
    </div>

    <h2 id="mini"><span lang="ru">Мини-панель</span><span lang="en">The mini bar</span></h2>
    <figure>
      <img src="img/dictation-bar-mini.png" alt="Мини-панель диктовки — небольшая капсула с волной голоса">
      <figcaption><span lang="ru">Мини-панель занимает минимум места и не перекрывает текст, с которым вы работаете.</span><span lang="en">The mini bar takes up almost no space and never covers the text you are working on.</span></figcaption>
    </figure>
    <div lang="ru">
      <p>Мини-панель показывает только волну. Ей можно выбрать место: внизу экрана или прямо под значком Heardly в строке меню — тогда она совсем не мешает.</p>
    </div>
    <div lang="en">
      <p>The mini bar shows only the waveform. You can place it either at the bottom of the screen or right under the Heardly icon in the menu bar, where it is out of the way entirely.</p>
    </div>

    <h2 id="choose"><span lang="ru">Где переключить</span><span lang="en">Where to switch</span></h2>
    <figure>
      <img src="img/settings-dictation.png" alt="Раздел «Диктовка» в настройках: вид диктовки, положение мини-панели, словарь замен и строка «Звук других приложений»">
      <figcaption><span lang="ru">Настройки → Диктовка: вид панели и, для мини-варианта, её положение на экране.</span><span lang="en">Settings → Dictation: the bar style and, for the mini one, where it sits on screen.</span></figcaption>
    </figure>

    <h2 id="keys"><span lang="ru">Клавиши во время записи</span><span lang="en">Keys while recording</span></h2>
    <table class="ref">
      <tr><td><span lang="ru">Горячая клавиша</span><span lang="en">The shortcut</span></td><td><span lang="ru">Останавливает запись и вставляет текст.</span><span lang="en">Stops recording and inserts the text.</span></td></tr>
      <tr><td><kbd>esc</kbd></td><td><span lang="ru">Отменяет: в поле ничего не попадёт, а запись выбросится.</span><span lang="en">Cancels: nothing reaches the field and the recording is discarded.</span></td></tr>
    </table>
""",
}

PAGES["replacements"] = {
    "group_ru": "Диктовка", "group_en": "Dictation",
    "title_ru": "Словарь замен", "title_en": "Replacement list",
    "lede_ru": "Имена коллег, названия продуктов и профессиональные сокращения модель слышит так, как они звучат. "
               "Словарь замен приводит их к тому виду, в котором вы их пишете.",
    "lede_en": "Colleagues’ names, product names and trade abbreviations come out the way they sound. "
               "The replacement list turns them into the spelling you actually use.",
    "body": """
    <figure>
      <img src="img/replacements.png" alt="Окно «Словарь замен»: правила вида «как слышится → как должно быть», внизу счётчик правил">
      <figcaption><span lang="ru">Одно правило на строку. Счётчик внизу показывает, сколько правил сейчас работает.</span><span lang="en">One rule per line. The counter at the bottom shows how many rules are active.</span></figcaption>
    </figure>

    <h2 id="rules"><span lang="ru">Как писать правила</span><span lang="en">Writing the rules</span></h2>
    <div lang="ru">
      <p>Каждая строка — одно правило: слева то, как слово слышится, справа то, как оно должно выглядеть. Разделитель — стрелка.</p>
      <pre><code>хартли → Heardly
пэ энд эл → P&amp;L
кей пи ай → KPI
джира → Jira</code></pre>
      <p>Замена срабатывает только на целые слова, регистр при поиске не важен. Правила применяются и к диктовке, и к расшифровке звонков, и к файлам.</p>
    </div>
    <div lang="en">
      <p>Each line is one rule: on the left what the word sounds like, on the right how it should look. The separator is an arrow.</p>
      <pre><code>pee and el → P&amp;L
kay pee eye → KPI
jeera → Jira
slack → Slack</code></pre>
      <p>A replacement matches whole words only, and the search ignores case. The rules apply to dictation, to call transcripts and to files alike.</p>
    </div>

    <h2 id="open"><span lang="ru">Где открыть</span><span lang="en">Where to open it</span></h2>
    <div lang="ru"><p><a href="settings.html">Настройки → Диктовка</a>, строка «Словарь замен», кнопка «Изменить». Список сохраняется сам, отдельной кнопки сохранения нет.</p></div>
    <div lang="en"><p><a href="settings.html">Settings → Dictation</a>, the “Replacement list” row, the Edit button. The list saves itself; there is no save button.</p></div>

    <div class="note tip">
      <b><span lang="ru">Начните с десяти слов</span><span lang="en">Start with ten words</span></b>
      <p><span lang="ru">Не пытайтесь описать весь рабочий словарь сразу. Выпишите то, что модель путает чаще всего: фамилии, названия систем, аббревиатуры. Этого обычно хватает.</span><span lang="en">Don’t try to describe your whole working vocabulary at once. Write down what the model gets wrong most often: surnames, system names, abbreviations. That is usually enough.</span></p>
    </div>
""",
}

PAGES["muffle"] = {
    "group_ru": "Диктовка", "group_en": "Dictation",
    "title_ru": "Звук других приложений", "title_en": "Other apps’ sound",
    "lede_ru": "Музыка, видео или голос из звонка попадают в микрофон вместе с вашей речью и портят распознавание. "
               "Heardly может на время диктовки поставить их на паузу, сделать тише или выключить.",
    "lede_en": "Music, video or a voice from a call reaches the microphone together with your own speech and spoils recognition. "
               "Heardly can pause, turn down or silence other apps while you dictate.",
    "body": """
    <h2 id="how"><span lang="ru">Четыре варианта</span><span lang="en">Four options</span></h2>
    <p><span lang="ru"><a href="settings.html">Настройки → Диктовка</a>, строка «Звук других приложений»:</span><span lang="en"><a href="settings.html">Settings → Dictation</a>, the “Other apps’ sound” row:</span></p>
    <table class="ref">
      <tr><td><span lang="ru">Не трогать</span><span lang="en">Leave alone</span></td>
          <td><span lang="ru">Во время диктовки ничего не меняется.</span><span lang="en">Nothing changes while you dictate.</span></td></tr>
      <tr><td><span lang="ru">Ставить на паузу</span><span lang="en">Pause</span></td>
          <td><span lang="ru">Музыка или видео встают на паузу и продолжают с того же места.</span><span lang="en">Music or video pauses and picks up from the same spot.</span></td></tr>
      <tr><td><span lang="ru">Делать тише</span><span lang="en">Turn down</span></td>
          <td><span lang="ru">Громкость снижается на время диктовки и возвращается.</span><span lang="en">Volume drops while you dictate, then comes back.</span></td></tr>
      <tr><td><span lang="ru">Выключать звук</span><span lang="en">Silence</span></td>
          <td><span lang="ru">Во время диктовки другие приложения замолкают. Этот вариант стоит по умолчанию.</span><span lang="en">Other apps go silent while you dictate. This is the default.</span></td></tr>
    </table>
    <p><span lang="ru">Звук возвращается, когда запись диктовки заканчивается. Если микрофон — это Bluetooth-гарнитура, в которой вы же и слушаете звук (например, AirPods), Heardly вместо полного выключения делает звук тише.</span><span lang="en">Sound comes back when the dictation recording ends. If your microphone is a Bluetooth headset you also listen through (AirPods, for example), Heardly turns other apps down instead of silencing them.</span></p>

    <div class="note warn">
      <b><span lang="ru">Это про диктовку, а не про звонки</span><span lang="en">This is about dictation, not calls</span></b>
      <p><span lang="ru">Во время <a href="live.html">записи звонка</a> звук других приложений не приглушается — иначе Heardly не услышал бы собеседников, ведь именно оттуда идёт их речь.</span><span lang="en">While <a href="live.html">recording a call</a>, other apps are not quieted — that audio is exactly where the other side’s speech comes from.</span></p>
    </div>
""",
}

PAGES["live"] = {
    "group_ru": "Звонки и встречи", "group_en": "Calls and meetings",
    "title_ru": "Запись звонка без бота", "title_en": "Recording a call, no bot",
    "lede_ru": "Heardly слышит и вас, и собеседников: ваш голос берёт с микрофона, их — из звука приложения, "
               "в котором идёт разговор. В саму встречу никто не подключается.",
    "lede_en": "Heardly hears both sides: your voice from the microphone, theirs from the audio of whichever app "
               "the conversation runs in. Nothing joins the meeting itself.",
    "body": """
    <h2 id="start"><span lang="ru">Как начать</span><span lang="en">Getting started</span></h2>
    <ol class="steps">
      <li>
        <b><span lang="ru">Откройте попап Heardly</span><span lang="en">Open the Heardly panel</span></b>
        <div lang="ru"><p>Щелчок по значку в строке меню.</p></div>
        <div lang="en"><p>Click the icon in the menu bar.</p></div>
      </li>
      <li>
        <b><span lang="ru">Проверьте источники</span><span lang="en">Check the sources</span></b>
        <div lang="ru"><p>«Микрофон» — ваш голос, «Звук приложений» — всё, что звучит из программ. Для встречи нужны оба.</p></div>
        <div lang="en"><p>“Microphone” is your voice, “App Audio” is everything coming out of apps. A meeting needs both.</p></div>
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

    <figure>
      <img src="img/menubar-popup.png" alt="Попап Heardly с кнопкой «Режим реального времени» и переключателями источников звука">
      <figcaption><span lang="ru">Оба переключателя включены — значит, в расшифровке будут и ваши реплики, и реплики собеседников.</span><span lang="en">With both switches on, the transcript will carry your lines and the other side’s alike.</span></figcaption>
    </figure>

    <h2 id="sources"><span lang="ru">Кто есть кто в расшифровке</span><span lang="en">Who is who in the transcript</span></h2>
    <div lang="ru">
      <p>Heardly различает два источника и подписывает реплики: «Я» — то, что пришло с микрофона, «Компьютер» — то, что звучало из приложений. Это не распознавание говорящих по голосу: если в переговорной за одним микрофоном сидят трое, все трое будут подписаны как «Я».</p>
    </div>
    <div lang="en">
      <p>Heardly tells the two sources apart and labels the lines: “Me” for what came from the microphone, “Computer” for what played out of apps. This is not speaker recognition by voice: if three people share one microphone in a meeting room, all three are labelled “Me”.</p>
    </div>

    <h2 id="apps"><span lang="ru">С какими приложениями работает</span><span lang="en">Which apps it works with</span></h2>
    <div lang="ru">
      <p>С любыми. Heardly берёт звук на уровне системы, поэтому ему всё равно, идёт звонок в Zoom, Google Meet, Telegram, Discord или в браузере. По той же причине он расшифрует и видео на YouTube, и голосовое сообщение.</p>
    </div>
    <div lang="en">
      <p>All of them. Heardly takes the audio at system level, so it does not care whether the call runs in Zoom, Google Meet, Telegram, Discord or a browser tab. For the same reason it will transcribe a YouTube video or a voice message just as happily.</p>
    </div>
    <p><span lang="ru">Пошагово по приложениям: <a href="live-zoom.html">Zoom</a>, <a href="live-meet.html">Google Meet</a>, <a href="live-telemost.html">Телемост</a>, <a href="live-telegram.html">Telegram</a>, <a href="live-teams.html">Teams</a>.</span><span lang="en">Step by step per app: <a href="live-zoom.html">Zoom</a>, <a href="live-meet.html">Google Meet</a>, <a href="live-telemost.html">Telemost</a>, <a href="live-telegram.html">Telegram</a>, <a href="live-teams.html">Teams</a>.</span></p>

    <!-- pillar-start -->
    <h2 id="vs-bot"><span lang="ru">Чем это отличается от бота в звонке</span><span lang="en">How this differs from a meeting bot</span></h2>
    <div lang="ru">
      <p>Сервис с ботом заходит во встречу отдельным участником: его видно в списке, и он «сидит» в звонке. Heardly устроен иначе: он слушает звук самого Mac, то есть ваш микрофон и всё, что играют приложения. Поэтому нечего приглашать и подключать: ни в Zoom, ни в Meet, ни в Teams ничего настраивать не нужно, а в списке участников Heardly не появляется.</p>
      <p>Заодно он не привязан к одному сервису. Звонок может идти в приложении или во вкладке браузера, Heardly слышит одно и то же: звук, который воспроизводит система.</p>
    </div>
    <div lang="en">
      <p>A meeting bot joins the call as a participant of its own: it shows in the list and sits in the call. Heardly works differently: it listens to the sound of the Mac itself, that is your microphone and whatever the apps play. So there is nothing to invite or connect: you configure nothing in Zoom, Meet or Teams, and Heardly never appears in the participant list.</p>
      <p>It is also not tied to one service. The call can run in an app or in a browser tab, and Heardly hears the same thing: the sound the system plays.</p>
    </div>

    <h2 id="how-it-works"><span lang="ru">Как это устроено</span><span lang="en">How it works</span></h2>
    <div lang="ru">
      <p>Heardly берёт два потока звука. Первый — микрофон: ваш голос. Второй — звук приложений: всё, что играет из программ на Mac, то есть голоса собеседников. Для второго macOS просит разрешение «Запись экрана и системного звука». Это формулировка системы: Heardly записывает только звук, изображение экрана не читается и никуда не передаётся. Подробности — на странице <a href="permissions.html">Разрешения macOS</a>.</p>
      <p>Распознаванием занимается модель Parakeet. Она целиком лежит на вашем компьютере и считается на Neural Engine, поэтому звук никуда не уходит. Модель скачивается один раз (около 600 МБ), после этого интернет для распознавания не нужен. Она понимает русский и ещё 24 европейских языка и сама определяет язык каждой фразы, см. <a href="model.html">Модель и языки</a>.</p>
    </div>
    <div lang="en">
      <p>Heardly takes two audio streams. The first is the microphone: your voice. The second is app audio: everything the programs on the Mac play, which means the other people’s voices. For the second one macOS asks for the “Screen &amp; System Audio Recording” permission. That is the system’s wording: Heardly records only the sound, the picture of the screen is not read or sent anywhere. Details on the <a href="permissions.html">macOS permissions</a> page.</p>
      <p>Recognition is done by the Parakeet model. It sits entirely on your computer and runs on the Neural Engine, so the audio goes nowhere. The model is downloaded once (about 600 MB), after which recognition needs no internet. It understands Russian and 24 other European languages and detects the language of each phrase itself; see <a href="model.html">Model and languages</a>.</p>
    </div>

    <h2 id="result"><span lang="ru">Что вы получите</span><span lang="en">What you get</span></h2>
    <div lang="ru">
      <p>Текст идёт в отдельном окне по ходу разговора. У каждой реплики есть время и подпись источника, «Я» или «Компьютер». Heardly ждёт, пока человек договорит фразу, поэтому строка появляется через несколько секунд после слов. Все кнопки окна разобраны на странице <a href="live-window.html">Окно живой расшифровки</a>.</p>
      <p>После «Стоп» запись лежит в <a href="history.html">Истории</a> и в <a href="folder.html">папке расшифровок</a> как обычный текстовый файл (по умолчанию <code>~/Documents/Heardly</code>). Выгрузить её можно в восемь форматов: TXT и SRT бесплатно, VTT, CSV, Markdown, HTML, PDF и DOCX в Pro, см. <a href="export.html">Экспорт</a>.</p>
    </div>
    <div lang="en">
      <p>The text arrives in a window of its own as the conversation goes. Each line has a time and a source label, “Me” or “Computer”. Heardly waits for a person to finish the sentence, so a line shows up a few seconds after the words. Every button of the window is covered on the <a href="live-window.html">live window</a> page.</p>
      <p>After “Stop” the recording sits in <a href="history.html">History</a> and in the <a href="folder.html">transcripts folder</a> as a plain text file (<code>~/Documents/Heardly</code> by default). You can export it to eight formats: TXT and SRT are free, VTT, CSV, Markdown, HTML, PDF and DOCX need Pro; see <a href="export.html">Export</a>.</p>
    </div>

    <h2 id="limits"><span lang="ru">Сколько это стоит</span><span lang="en">What it costs</span></h2>
    <div lang="ru">
      <p>Первые 14 дней открыты все функции, карта не нужна. Дальше остаётся бесплатная версия: 40 минут живой расшифровки звонков в месяц (отдельно от 40 минут файлов). Если минуты кончились посреди звонка, запись не оборвётся: Heardly допишет ещё до 20 минут, а лишнее вычтет из следующего месяца. Новый звонок до обновления лимита не начнётся.</p>
      <p>Pro снимает лимит на звонки и файлы: 499 ₽ в месяц или 3 990 ₽ в год в России, $9.99 или $79.99 в других странах. Подробности — <a href="pricing.html">Бесплатно, пробный период и Pro</a>.</p>
    </div>
    <div lang="en">
      <p>The first 14 days have every feature open, no card needed. After that you keep the free version: 40 minutes of live call transcription a month (separate from 40 minutes of files). If the minutes run out mid-call, the recording does not stop: Heardly keeps going for up to 20 more minutes and takes the overrun from next month. A new call will not start until the limit renews.</p>
      <p>Pro removes the limit on calls and files: 499 ₽ a month or 3,990 ₽ a year in Russia, $9.99 or $79.99 elsewhere. More in <a href="pricing.html">Free, trial and Pro</a>.</p>
    </div>

    <h2 id="not"><span lang="ru">Чего Heardly в звонке не делает</span><span lang="en">What Heardly does not do on a call</span></h2>
    <div lang="ru">
      <ul>
        <li>Не различает людей по голосу: все собеседники подписаны «Компьютер».</li>
        <li>Не подключается к встрече и не оставляет в ней следов.</li>
        <li>Не записывает видео и не читает экран.</li>
        <li>Не отправляет звук в сеть. Текст звонка уходит только если вы сами подключили Heardly к ChatGPT или Claude (Pro, по умолчанию выключено), см. <a href="privacy.html">Что уходит в интернет</a>.</li>
        <li>Работает только на Mac с Apple Silicon (M1 и новее) и macOS 14 или новее.</li>
      </ul>
    </div>
    <div lang="en">
      <ul>
        <li>It does not tell people apart by voice: everyone on the other side is labeled “Computer”.</li>
        <li>It does not join the meeting and leaves no trace in it.</li>
        <li>It does not record video or read the screen.</li>
        <li>It does not send audio to the network. Call text leaves the Mac only if you connected Heardly to ChatGPT or Claude yourself (Pro, off by default); see <a href="privacy.html">What leaves your Mac</a>.</li>
        <li>It runs only on a Mac with Apple Silicon (M1 or later) and macOS 14 or newer.</li>
      </ul>
    </div>

    <h2 id="faq"><span lang="ru">Частые вопросы</span><span lang="en">FAQ</span></h2>
    <h3 id="faq1"><span lang="ru">Нужен ли интернет во время звонка?</span><span lang="en">Do I need internet during a call?</span></h3>
    <div lang="ru"><p>Для самого звонка нужен, а для Heardly нет: после загрузки модели распознавание работает без сети.</p></div>
    <div lang="en"><p>The call itself needs it, Heardly does not: once the model is downloaded, recognition works with no network.</p></div>
    <h3 id="faq2"><span lang="ru">Работает ли с Bluetooth-наушниками?</span><span lang="en">Does it work with Bluetooth headphones?</span></h3>
    <div lang="ru"><p>Да. Одно правило: не переключайте вывод звука на Bluetooth-наушники посреди разговора. Захват может сорваться, тогда остановите запись и начните заново, см. <a href="fix-audio.html">Нет звука приложений</a>.</p></div>
    <div lang="en"><p>Yes. One rule: do not switch the output to Bluetooth headphones mid-call. The capture can drop, and then you stop the recording and start again; see <a href="fix-audio.html">No app audio</a>.</p></div>
    <h3 id="faq3"><span lang="ru">Можно ли расшифровать звонок, который уже записан?</span><span lang="en">Can I transcribe a call that is already recorded?</span></h3>
    <div lang="ru"><p>Да, отдайте запись Heardly файлом: <a href="files.html">Расшифровка аудио и видео</a>.</p></div>
    <div lang="en"><p>Yes, hand the recording to Heardly as a file: <a href="files.html">Transcribing audio and video</a>.</p></div>
    <h3 id="faq4"><span lang="ru">Увидят ли участники, что идёт расшифровка?</span><span lang="en">Will participants see that it is running?</span></h3>
    <div lang="ru"><p>Heardly не подключается к встрече и не виден в списке участников: он слышит звук так же, как ваши колонки или наушники. Поэтому предупредите собеседников сами, см. <a href="../guides/can-you-record-a-call.html">Можно ли записывать и расшифровывать звонок</a>.</p></div>
    <div lang="en"><p>Heardly does not join the meeting and is not in the participant list: it hears the sound the same way your speakers or headphones do. So tell the other people yourself; see <a href="../guides/can-you-record-a-call.html">Can you record and transcribe a call</a>.</p></div>
    <h3 id="faq5"><span lang="ru">Что будет, когда бесплатные 40 минут закончатся?</span><span lang="en">What happens when the free 40 minutes run out?</span></h3>
    <div lang="ru"><p>Идущий звонок не оборвётся: Heardly допишет ещё до 20 минут. Новый звонок начнётся после обновления лимита в следующем месяце или после перехода на Pro. Всё, что уже расшифровано, остаётся в Истории.</p></div>
    <div lang="en"><p>A call in progress is not cut off: Heardly keeps going for up to 20 more minutes. A new call starts after the limit renews next month, or after switching to Pro. Everything already transcribed stays in History.</p></div>
    <!-- pillar-end -->

    <div class="note warn">
      <b><span lang="ru">Предупредите собеседников</span><span lang="en">Tell the other side</span></b>
      <p><span lang="ru">Бота в звонке не видно, а значит, никто не узнает о записи сам. Во многих странах и компаниях запись разговора без предупреждения недопустима — скажите об этом вслух в начале встречи.</span><span lang="en">There is no bot to see, so nobody learns about the recording on their own. In many countries and companies recording a conversation without telling people is not acceptable — say it out loud at the start of the meeting.</span></p>
    </div>
""",
}

PAGES["live-window"] = {
    "group_ru": "Звонки и встречи", "group_en": "Calls and meetings",
    "title_ru": "Окно живой расшифровки", "title_en": "The live window",
    "lede_ru": "Пока идёт запись, текст появляется в отдельном окне: с временем, подписями источников "
               "и кнопками, чтобы забрать нужный кусок прямо посреди разговора.",
    "lede_en": "While recording runs, the text appears in a window of its own: with timestamps, source labels "
               "and buttons that let you grab a piece of it in the middle of the conversation.",
    "body": """
    <figure>
      <img src="img/live-window.png" alt="Окно живой расшифровки: источники «Микрофон» и «Приложения», кнопки «Пауза» и «Стоп», реплики с временем и подписью источника">
      <figcaption><span lang="ru">Реплики появляются по мере того, как люди договаривают фразы.</span><span lang="en">Lines appear as people finish their sentences.</span></figcaption>
    </figure>

    <h2 id="controls"><span lang="ru">Что где</span><span lang="en">What is where</span></h2>
    <table class="ref">
      <tr><td><span lang="ru">Микрофон · Приложения</span><span lang="en">Microphone · Apps</span></td>
          <td><span lang="ru">Источники звука. Любой можно выключить прямо во время записи — например, отключить микрофон, пока говорит другая сторона.</span><span lang="en">The audio sources. Either can be switched off mid-recording — say, mute your microphone while the other side talks.</span></td></tr>
      <tr><td><span lang="ru">Пауза</span><span lang="en">Pause</span></td>
          <td><span lang="ru">Останавливает запись, не закрывая сессию. Удобно на перерыве или когда разговор уходит в личное.</span><span lang="en">Stops recording without ending the session. Handy during a break, or when the conversation turns personal.</span></td></tr>
      <tr><td><span lang="ru">Стоп</span><span lang="en">Stop</span></td>
          <td><span lang="ru">Завершает запись и сохраняет её в Историю.</span><span lang="en">Ends the recording and saves it to History.</span></td></tr>
      <tr><td><span lang="ru">Копировать</span><span lang="en">Copy</span></td>
          <td><span lang="ru">Кладёт в буфер весь текст.</span><span lang="en">Puts the whole text on the clipboard.</span></td></tr>
      <tr><td><span lang="ru">Последние</span><span lang="en">Last</span></td>
          <td><span lang="ru">Копирует только последние реплики — когда нужна одна мысль, а не вся встреча.</span><span lang="en">Copies just the last few lines — when you need one thought, not the whole meeting.</span></td></tr>
      <tr><td><span lang="ru">С подписями</span><span lang="en">With labels</span></td>
          <td><span lang="ru">Добавляет к копируемому тексту подписи источников.</span><span lang="en">Adds the source labels to the copied text.</span></td></tr>
      <tr><td><span lang="ru">Очистить</span><span lang="en">Clear</span></td>
          <td><span lang="ru">Стирает текст на экране и начинает ленту заново.</span><span lang="en">Wipes the text on screen and starts the feed over.</span></td></tr>
    </table>

    <h2 id="delay"><span lang="ru">Почему текст появляется не мгновенно</span><span lang="en">Why the text is not instant</span></h2>
    <div lang="ru">
      <p>Heardly ждёт, пока человек договорит фразу, и только потом отдаёт её целиком. Из-за этого между словом и строчкой на экране проходит несколько секунд, зато в расшифровке не остаётся обрывков, которые пришлось бы переписывать.</p>
    </div>
    <div lang="en">
      <p>Heardly waits for a person to finish the sentence and only then hands it over whole. That puts a few seconds between the spoken word and the line on screen, but it keeps the transcript free of fragments you would have to rewrite afterwards.</p>
    </div>
""",
}
