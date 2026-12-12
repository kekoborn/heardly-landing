"""SEO-подписи страниц docs и use-cases: <title>, description, og:title, og:description.

H1 и лид на странице остаются прежними (их читает человек); здесь только то, что видят поисковик и сниппет.
Правила: заголовок без « — Heardly» до 50 знаков (с суффиксом до 60), описание 70–160 знаков, в начале ключевая фраза,
в тексте только то, что сказано на самой странице. Страницы, которых тут нет, берут свои заголовок и лид.
Проверка длины: python3 scripts/seo_meta.py
Формат: slug -> (title_ru, title_en, desc_ru, desc_en); None оставляет значение страницы.
"""

DOCS = {
    "dictation": ("Диктовка на Mac в любое приложение", "Dictation on Mac into any app",
                  "Горячая клавиша, голос, текст в любом приложении на Mac. Распознавание на вашем компьютере, русский и ещё 24 языка, без интернета. Бесплатно без лимита.",
                  "Hotkey, voice, text in any app on your Mac. Recognition on your computer, Russian plus 24 languages, works offline. Free with no limit."),
    "export": ("Экспорт расшифровок: TXT, SRT, DOCX, PDF", "Export transcripts: TXT, SRT, DOCX, PDF", None, None),
    "history": ("История диктовок, звонков и файлов", "History of dictations, calls and files", None, None),
    "stats": ("Статистика диктовки: слова и сэкономленное время", "Dictation stats: words and time saved", None, None),
    "updates": ("Обновления Heardly для Mac", "Heardly updates for Mac", None, None),
    "model": ("Модель распознавания и языки Heardly", None, None, None),
    "replacements": ("Словарь замен для диктовки на Mac", "Replacement list for dictation on Mac", None, None),
    "fix-audio": (None, "No app audio in a call: how to fix", None, None),
    "mcp-claude": (None, "Connect Claude to Heardly (MCP)", None, None),
    "mcp-copilot": ("Помощник на звонке в ChatGPT и Claude", "Call copilot in ChatGPT and Claude", None, None),
    "live-teams": ("Расшифровка звонка в Teams на Mac без бота", None,
                   "Heardly расшифровывает звонок в Microsoft Teams на Mac: голос с микрофона, собеседников из звука приложения. В встречу никто не подключается.",
                   "Heardly transcribes a Microsoft Teams call on Mac: your voice from the mic, others from the app’s audio. Nothing joins the meeting."),
    "live-meet": (None, None,
                  "Heardly расшифровывает встречу в Google Meet на Mac: голос с микрофона, собеседников из звука браузера. В саму встречу никто не подключается.",
                  "Heardly transcribes a Google Meet call on Mac: your voice from the mic, others from the browser’s sound. Nothing joins the meeting."),
    "live-telemost": (None, None,
                      "Heardly расшифровывает звонок в Телемосте на Mac: голос с микрофона, собеседников из звука приложения. В саму встречу никто не подключается.",
                      "Heardly transcribes a Telemost call on Mac: your voice from the mic, others from the app’s audio. Nothing joins the meeting."),
    "live": ("Расшифровка звонка на Mac без бота", "Transcribe a call on Mac with no bot",
             "Heardly слушает микрофон и звук приложения: расшифровка звонка в Zoom, Meet, Телемосте, Telegram и Teams без бота, на вашем Mac, без отправки звука в сеть.",
             "Heardly listens to your mic and app audio: transcribe a call in Zoom, Meet, Telemost, Telegram or Teams with no bot, on your Mac, with no audio sent anywhere."),
    "files": ("Расшифровка аудио и видео в текст на Mac", "Transcribe audio and video to text on Mac",
              "Перетащите аудио или видео в Heardly: текст с таймкодами на вашем Mac, без интернета. Субтитры SRT бесплатно, 40 минут файлов в месяц в бесплатной версии.",
              "Drop audio or video into Heardly: text with timestamps on your Mac, offline. SRT subtitles are free, 40 minutes of files a month in the free version."),
    "folder": (None, None,
               "Каждая расшифровка Heardly — текстовый файл в обычной папке: её можно открыть, перенести в облако или поставить на резервное копирование.",
               "Every Heardly transcript is a text file in an ordinary folder: open it, move it to a cloud drive or put it under backup."),
    "install": (None, None,
                "Heardly ставится как обычное приложение для Mac: скачать образ, перетащить в «Программы», запустить. Первый запуск дольше: готовится модель.",
                "Heardly installs like any Mac app: download the image, drag it to Applications, launch. First launch is slower while the model is prepared."),
    "live-window": (None, None, None,
                    "While recording runs, the text appears in its own window: with timestamps, source labels and buttons to grab a piece mid-conversation."),
    "mcp": (None, None,
            "Подключите Heardly к ChatGPT или Claude один раз: во время звонка чат видит живую расшифровку, отвечает по разговору и подсказывает, что спросить.",
            "Connect Heardly to ChatGPT or Claude once: during a call the chat sees the live transcript, answers about the conversation and suggests what to ask."),
    "muffle": (None, None,
               "Музыка, видео или голос из звонка попадают в микрофон и портят распознавание. Heardly может на время диктовки поставить их на паузу или приглушить.",
               "Music, video or a call voice leaks into the mic and spoils recognition. Heardly can pause, turn down or silence other apps while you dictate."),
    "overview": (None, None,
                 "Heardly живёт в строке меню Mac и превращает речь в текст: диктовка в любое поле, звонки и встречи, аудио и видео. Распознавание идёт на компьютере.",
                 "Heardly lives in the Mac menu bar and turns speech into text: dictation, calls and meetings, audio and video files. Recognition runs on your computer."),
    "permissions": (None, None,
                    "Heardly просит три разрешения: микрофон для диктовки, системный звук для звонков, универсальный доступ, чтобы вставить текст в поле.",
                    "Heardly asks for three permissions: microphone for dictation, system audio for calls, accessibility to insert text into a field."),
    "pricing": (None, None,
                "Первые две недели работают все функции. Дальше бесплатная версия: диктовка без лимита и по 40 минут в месяц на звонки и файлы. Pro снимает лимиты.",
                "All features work for the first two weeks. Then the free version: unlimited dictation and 40 minutes a month each for calls and files. Pro removes limits."),
    "privacy": (None, None,
                "Звук не уходит никогда, текст звонков — только если вы сами подключили Heardly к ChatGPT или Claude. Разбор соединений, которые открывает Heardly.",
                "Audio never leaves your Mac; call text only if you connected Heardly to ChatGPT or Claude. An account of the connections Heardly opens."),
}

USE_CASES = {
    "index": ("Сценарии: звонки, диктовка, файлы на Mac", "Use cases: calls, dictation and files on Mac", None, None),
    "brain-dump-to-plan": ("Из потока мыслей в план голосом", "From a brain dump to a plan by voice", None,
                           "Talk for three minutes with no structure, straight into a chat. The chat sorts it into tasks by deadline and shows what is still unclear."),
    "bug-from-call": ("Баг со звонка: задача с шагами и цитатой", "A bug from a call: an issue with steps and a quote",
                      "Клиент описывает баг на звонке. Claude Code читает расшифровку из Heardly, пишет задачу с шагами и цитатой и ищет подозрительное место в коде.",
                      "A client describes a bug on a call. Claude Code reads the Heardly transcript, writes an issue with repro steps and a quote, and looks for the spot in the code."),
    "client-revisions": (None, "A client’s revisions as one list",
                         "После созвона по макету или презентации чат собирает правки в один список: слайд, что сделать, цитата с временем, кто делает.",
                         "After a review call, a chat gathers every revision into one list: slide, what to do, a quote with the time, who does it."),
    "custdev-interview": ("Подсказки на кастдев-интервью и разбор", "Hints during a customer interview and a debrief",
                          "Пока вы говорите с респондентом, помощник custdev подсказывает следующий вопрос. После звонка чат собирает боли с цитатами и статус гипотез.",
                          "While you talk to a respondent, the custdev assistant suggests the next question. After the call a chat collects pains with quotes and hypothesis status."),
    "dictate-prompts": ("Длинные промпты голосом для Claude Code", "Dictate long prompts into Claude Code and Cursor",
                        "Heardly вставляет надиктованный текст в любое поле, в том числе в терминал. Описываете задачу вслух, а словарь замен пишет React и Jira как надо.",
                        "Heardly inserts what you say into any field, a terminal included. Describe the task aloud; a replacement list keeps React and Jira spelled your way."),
    "follow-up-email": ("Письмо клиенту и заметка в CRM после звонка", "A follow-up email and CRM note after the call", None, None),
    "foreign-language-call": ("Звонок на иностранном языке: понять и ответить", "A call in another language: follow and reply", None, None),
    "hiring-interview": ("Собеседование: скоркарта с цитатами", "A job interview: a scorecard with quotes",
                         "Во время собеседования помощник interview показывает, что ещё не выяснено. После звонка чат собирает скоркарту по вашим критериям с цитатами.",
                         "During the interview the assistant shows what is still unclear. After the call a chat builds a scorecard on your criteria, with quotes and times."),
    "lecture-notes": ("Конспект и вопросы для самопроверки по лекции", "Lecture notes, flashcards and self-test questions", None, "Play a lecture or webinar on your Mac: Heardly records the app audio without a microphone, and a chat turns the transcript into notes, flashcards and questions."),
    "meeting-memory": (None, None,
                       "Найдите решение по старой встрече поиском в Истории Heardly. Для вывода по десяткам встреч попросите агента прочитать папку с расшифровками.",
                       "Find a decision from an old meeting with History search. For an answer across dozens of meetings, let an agent read the transcripts folder."),
    "own-call-script": ("Свой скрипт звонка с подсказками на звонке", "Your own call script with live hints",
                        "Сохраните скрипт онбординга, консультации или поддержки одной фразой в чате. На звонке помощник подсказывает вопросы по вашим этапам.",
                        "Save a script for onboarding, a consultation or support with one phrase in a chat. On the call the assistant suggests questions from your stages."),
    "podcast-to-posts": (None, None, None,
                         "Heardly transcribes the episode with timecodes and a chat finds five clip-worthy moments: start and end, a hook and a draft post with a quote."),
    "private-conversations": ("Закрытая консультация: запись без выхода в сеть", "Record a confidential session, keep it on your Mac",
                              "Для юриста, психолога, врача или NDA-проекта: звук и распознавание остаются на Mac, расшифровки лежат обычными файлами, интернет не нужен.",
                              "For a lawyer, therapist, doctor or NDA project: audio and recognition stay on your Mac, transcripts are plain files, no internet needed."),
    "proposal-from-call": ("Коммерческое предложение по звонку", "A commercial proposal from a sales call",
                           "После discovery-звонка чат собирает предложение из слов клиента, цен вашего прайса и подходящего кейса, а чего не хватило — выписывает списком.",
                           "After a discovery call a chat builds a proposal from the client’s words, your price list and a fitting case, and lists what the call did not cover."),
    "research-synthesis": ("Сводка по интервью: боли по частоте и цитаты", "A synthesis of interviews: pains and quotes",
                           "Расшифруйте папку записей одной командой в терминале, отдайте тексты Claude Code и получите таблицу болей с цитатами и таймкодами.",
                           "Transcribe a folder of recordings with one terminal command, hand the texts to Claude Code and get a table of pains with quotes and timecodes."),
    "sales-copilot": (None, None,
                      "Встроенный помощник «Продажи» слушает звонок через Heardly и показывает, какой вопрос задать следующим: про боль, бюджет, того, кто решает.",
                      "The built-in “Sales” assistant listens through Heardly and shows which question to ask next: the pain, the budget, who decides."),
    "voice-messages": ("Письма и сообщения голосом: почта, Slack", "Emails and messages by voice: mail, Slack",
                       "Зажмите клавишу, скажите ответ, отпустите: текст окажется в поле с курсором. Чаты, письма, переписанный абзац. Распознавание локальное, без интернета.",
                       "Hold a key, say your reply, let go: the text lands in the field with the cursor. Chats, emails, a rewritten paragraph. Recognition is local, works offline."),
    "youtube-subtitles-chapters": (None, "Subtitles, chapters and a description for YouTube", None, None),
}


def lookup(section, slug):
    return {"docs": DOCS, "use-cases": USE_CASES}[section].get(slug, (None, None, None, None))


if __name__ == "__main__":
    bad = 0
    for sec, d in (("docs", DOCS), ("use-cases", USE_CASES)):
        for slug, (tr, te, dr, de) in d.items():
            for name, v, lo, hi in (("title ru", tr, 8, 50), ("title en", te, 8, 50), ("desc ru", dr, 70, 160), ("desc en", de, 70, 160)):
                if v and not lo <= len(v) <= hi:
                    bad += 1
                    print(f"{sec}/{slug} {name}: {len(v)}  {v}")
    print("вне пределов:", bad)
