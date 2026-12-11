# Heardly Use cases — spec for writers

Section `use-cases/` of heardly.pro: 20 step-by-step use cases, RU + EN on the same page
(paired `lang="ru"` / `lang="en"` elements; the site shows one language). Reference format:
https://academy.claude.com/use-cases (each page: describe the task → give context/setup →
what it creates → follow-up prompts → tips/troubleshooting).

**Gold example, read it first:** `uc_a.py` → `meeting-summary`, its shots `shots/meeting-summary.html`,
rendered page `use-cases/meeting-summary.html`. Match its depth, tone and structure.

## Files and build

| What | Where |
|---|---|
| Your content module | `use-cases/_src/uc_<letter>.py` with `PAGES = {slug: {...}}` (`from ucparts import *`) |
| Helpers (read the docstrings) | `use-cases/_src/ucparts.py`: `h2 h3 p ul prompt fig real need steps result note followup tips bi` |
| Your shots (HTML) | `use-cases/_src/shots/<slug>.html`, one file per article, every image name starts with `<slug>-` |
| Faux-UI kit (read it) | `use-cases/_src/shots/kit.css`, examples in `shots/_example.html` and `shots/meeting-summary.html` |
| Render shots | `python3 use-cases/_src/shots/render.py use-cases/_src/shots/<slug>.html` → `use-cases/img/<name>.png` at 2x |
| Build only your pages | `python3 use-cases/_src/gen.py uc_<letter>` (fails loudly on a missing image / EN twin / alt) |
| Real Heardly screenshots you may reuse | `docs/img/*.png` (+ `-en`), via `real("name", …)`; list below |

Do **not** edit `gen.py`, `ucparts.py`, `kit.css`, `uc.css`, `uc.js`, anything in `docs/`, or another writer's
module. Need an extra component? Put a `<style>` block inside your own shots HTML. Do not commit or push:
the lead commits. Run all commands from the repo root `~/Documents/Projects/heardly-landing-git`.

## Page fields

```python
PAGES["slug"] = {
  "title_ru", "title_en",          # task-shaped title: verb + result ("Резюме и задачи после любой встречи")
  "lede_ru", "lede_en",            # 1–2 sentences: what you get and how
  "cat": "meetings|sales|product|hr|engineering|content|education|everyday|sensitive",
  "tools": [...],                  # any of: chat, claude-code, live, dictation, files, cli, offline
  "minutes": 5..15,                # honest time to go through it
  "plan": "free|pro|mixed",
  "cover": "<slug>-cover",         # the result, big, at the top of the page (820px-wide shot)
  "thumb": "<slug>-thumb",         # card tile, `.shot.thumb t-<cat>` 640×400, ONE readable focal element
  "related": ["slug", "slug", "slug"],  # 3 slugs from the list below
  "body": h2(...) + need([...]) + ...
}
```

## Article structure (all sections, this order)

1. `h2("need", "Что понадобится", "What you need")` + `need([...])` — mark Pro items as `"pro"`.
2. Numbered work sections `h2("…", "1. …", "1. …")`, `2. …`: setup and doing the task, with `steps([...])`
   where it is a sequence. **Every step that involves a screen gets a screenshot.** Prompts via `prompt()`.
3. `h2("result", "N. Что получится", "N. What you get")` + one `result()` block: a realistic, concrete example
   output (fictional people/companies, plausible numbers, times as `<span class="tc">14:12</span>`).
4. `h2("next", "N. Что спросить дальше", "N. Follow-up prompts")` + 2–3 `followup()`.
5. `h2("tips", "Советы и ограничения", "Tips and limits")` + 2–4 `tips()`: practical advice **and honest limits**
   (what Heardly does not do, what goes online). 
6. Related cards are added by the generator from `related`.

Minimum per article: cover + thumb + ≥3 step screenshots (`fig` or `real`), ≥2 prompts, 1 result, both languages
complete (EN is a real translation written for an English reader, not a word-for-word copy).

## Screenshots

- Faux UI in HTML with `kit.css`: chat windows (neutral, titled "Claude"/"ChatGPT"/"Claude Code"), Heardly Live card
  (`.hcard`), terminal (`.win.dark` + `.term`), documents (`.doc`), email (`.mail`), tracker (`.board` / `.ticket`),
  Finder list (`.files`), transcript panel (`.tx`), dictation bar (`.dbar`). Each RU shot needs an EN twin `<name>-en`
  with translated content.
- Highlight what to click/look at with `.ringed` on the element or an inline `.mk.in` number. Avoid absolute
  `.ring` boxes — they miss.
- **Open every PNG you render and look at it** (vision tool). Fix overflow, clipped text, wrong highlights, empty space.
  Windows should not have big empty areas: size the chat `min-height` to the content.
- Real Heardly UI: reuse the real screenshots below (`real("name", alt_ru, alt_en, size="narrow")` for portrait shots).
  Do **not** drive the real Heardly app, and **never** open the owner's real Claude / ChatGPT / Telegram / mail apps or
  screenshot them (personal data). Faux UI only for third-party apps.
- The CLI is real and installed (`heardly --help`). You may generate demo audio with
  `say -v Milena -o /tmp/x.aiff "…"` (RU) or `say -v Daniel` (EN) in a scratch dir under `~/.hermes/cache/scratch/uc-<you>/`
  and run `heardly` on it to get real terminal output. Never use whisper or any other transcriber.
- Thumbs: `.shot.thumb.t-<cat>` — one big focal element (user bubble + short answer, `.hcard` with 2 rows, a terminal
  line, a ticket list). Font ≥ 18px. Never a whole window shrunk.

Real screenshots in `docs/img/` (each has `-en`): `menubar-popup` (portrait, narrow), `live-window`, `history-calls`,
`history-dictations`, `history-files`, `export-panel`, `dictation-bar-large`, `dictation-bar-mini` (narrow),
`replacements`, `settings-general`, `settings-dictation`, `settings-recordings`, `settings-system`,
`settings-statistics`, `settings-subscription`, `language-sheet`, `onboarding-permissions`, `mcp-settings`
(Settings → System with “Live call in chats”), `mcp-live-card` (chat with @Heardly and the Live card),
`mcp-copilot` (assistant started, card with a hint), `mcp-claude-connector`, `mcp-chatgpt-apps`, `mcp-claude-code`,
`mcp-allow` (approve-code window on the Mac), `mcp-browser-code`. Look at an image before using it.

## Facts sheet (only these; if you need a fact that is not here, check the docs pages in `docs/*.html` or leave it out)

**Product.** Heardly is a macOS menu-bar app (macOS 14+, Apple Silicon). Three modes: dictation into any text field,
live recording of calls/meetings **without a bot** (mic + app audio, any app: Zoom, Meet, Telegram, Discord, browser,
YouTube), and audio/video file transcription. Recognition runs locally (Parakeet model, ~600 MB, Neural Engine, works
offline after download). 17 languages in the picker (ru, en, uk, de, fr, es, it, pt, zh, ja, ko, ar, tr, pl, nl, sv, hi)
plus auto-detect; for mixed RU+EN speech choosing the language explicitly is more reliable. Never name the model in
marketing copy except "local model".

**Live recording.** Popup → keep «Микрофон» and «Звук приложений» on (EN: “Microphone”, “App Audio”) → «Режим
реального времени» (“Real-time mode”) → live window → «Стоп». Lines carry a time and a source label: «Я» = microphone,
«Компьютер» = app audio (EN “Me” / “Computer”). **No speaker identification by voice in the app**: three people at one
mic are all «Я». Text appears when a person finishes the phrase, a few seconds of delay. Live window buttons:
source toggles, Пауза, Стоп, Копировать, Последние (copy only the latest lines), С подписями, Очистить. Nobody is
notified of the recording — always advise telling participants.

**History & folder.** History has three sections: «Диктовки», «Звонки и встречи», «Файлы»; full-text search over
transcripts; grouped by day. Every entry is also a `.txt` in `~/Documents/Heardly` (changeable in Settings →
Recordings). Line format: `[00:04] [Я] Коллеги, собрались…` / `[00:12] [Компьютер] …` (EN `[Me]`, `[Computer]`).
Any agent that can read files (Claude Code, Codex, Cowork-type desktop agents) can work over this folder — this is how
"memory across all meetings" works; the MCP relay only keeps the last 3 calls.

**Export.** History → open entry → «Экспорт»: TXT and SRT free; VTT, CSV, Markdown, HTML, PDF, DOCX are Pro. Switches
«С таймкодами», source labels. «Копировать» copies the text.

**Files.** Drop a file into the popup zone or «или выберите файл»; several queue up; result in History → «Файлы» with
timecodes, no source labels. Any audio/video macOS opens (m4a, mp3, wav, aac, mp4, mov…).

**CLI (Pro or trial).** Install: Settings → System → «Команда в терминале» → «Установить». `heardly <file> [-s] [-t]
[-f txt|srt|json] [-o path]`. `-s` = speaker separation by voice (terminal only), `-t` timecodes. Loops over folders work.
The transcript goes to stdout, so it pipes into other tools / agents.

**Dictation.** Default hotkey: right ⌘ (Settings → General), press-to-toggle or hold. Text is inserted where the cursor
is, in any app (incl. terminals and chat inputs); a selection gets replaced; `esc` cancels (text still saved in History).
No need to say punctuation. Replacement list (Settings → Dictation → «Словарь замен»): one rule per line
`хартли → Heardly`, whole words, applies to dictation, calls and files. «Выключать звук других приложений» mutes other
apps during dictation. Dictations are saved in History → «Диктовки».

**Plans.** 14-day trial with everything, no card. Free after that: unlimited dictation, 40 min/month live calls,
40 min/month files (separate counters), export TXT/SRT. Pro: no limits, all export formats, CLI with speaker separation,
chats over MCP. RU 499 ₽/month, 3 990 ₽/year; elsewhere $9.99 / $79.99. **There is no built-in AI summary in the app**
(the old local AI panel is hidden; the pricing page still mentions it — do not repeat that). Summaries come from a chat.

**MCP / chats (Pro, Heardly 1.9.16+).** Turn on Settings → System → «Живой звонок в чатах» (“Live call in chats”).
Connect once per client to `https://live.heardly.pro/mcp`:
Claude Code `claude mcp add --scope user --transport http heardly https://live.heardly.pro/mcp`, then `/mcp` → heardly →
Authenticate; claude.ai / Claude Desktop: Settings → Connectors → add custom connector; ChatGPT: Settings → Apps → add
connector by address; Codex `codex mcp add heardly --url https://live.heardly.pro/mcp && codex mcp login heardly`.
Sign-in: the client shows a short code, Heardly on the Mac asks «Разрешить?». Details: `docs/mcp*.html`.
Use: type `@Heardly` in ChatGPT/Claude → a Heardly Live card (live transcript, status, hints). Then ask questions in
the same chat in plain words: “what did we agree?”, “draft a follow-up”. Works during the call and after it; the relay
keeps the **last 3 calls** (up to 400 000 chars). Tools: `open_live_window`, `listen_to_call` (waits up to 25 s for new
lines, returns only new ones), `get_recording_transcript`, `start_call_assistant`, `show_hint`, `save_call_script`,
`delete_call_script`. **Call assistants** suggest questions from a script during the call: built-in modes `sales`,
`custdev`, `interview`; start: Claude Code `/mcp__heardly__sales` (also `custdev`, `interview`); claude.ai/Desktop:
«+» menu → Heardly → pick the assistant; ChatGPT/others: write “start the call assistant, sales”. Own script: “save my
sales script” + paste text → stored on the relay under the account (up to 20 scripts, 12 000 chars each), shows up in
the list; delete: “delete my … script”. A long assistant turn may be cut off by the client — start it again.
Heardly does **not** know participants' names, has no calendar and no CRM sync; other tools (Linear, Jira, Notion,
Gmail, HubSpot…) come from the user's own connectors in the chat client. **Verified on the live server: Claude Code
only**; for other clients say steps follow the client's help and menus may differ.

**Privacy (say it exactly like this).** Audio never leaves the Mac. Transcripts are plain files on the Mac. With the chat
connection on, the call **text** (not audio) goes to the Heardly relay every 1–2 s and to the connected chat; turn the
switch off for sensitive calls. When you paste a transcript into a chat, that text goes to that chat's provider.
Never write "nothing leaves your Mac" in an MCP article.

## Style

- Readers: 20–35, managers, founders, sales, PMs, developers, creators, students. Everyday language. Banned words:
  «стенограмма», «протокол» (say «расшифровка», «заметки», «итоги»), «инновационный», «революционный», «в современном
  мире», «не просто X, а Y», «давайте разберёмся», «идеально», «легко и просто». No exclamation marks.
- RU addresses the reader as «вы» (lowercase), short sentences, concrete. EN: plain, direct, second person.
- Use real UI labels in «ёлочках» (RU) and “quotes” (EN), exactly as in the facts sheet / docs.
- No invented statistics, testimonials, customers, time-saved numbers or speed claims. Examples are illustrative:
  fictional names (Марина, Олег, Анна; Marina, Oleg, Anna), plausible content.
- Live hints are for *your* side of the conversation: never "hints for the candidate in a job interview" or
  "AI talks for you". Position live help as "catch up / don't miss / keep the thread".
- Links to docs: `../docs/<page>.html`. Links to other use cases: `<slug>.html`.
- Before finishing, reread both languages for typos, untranslated bits, and facts not in this sheet.

## The 20 use cases

| # | slug | writer | cat | tools | angle |
|---|---|---|---|---|---|
| 1 | meeting-summary | A (done) | meetings | live, chat | basic: notes + tasks after a meeting, free (paste) or Pro (@Heardly) |
| 2 | catch-up-live | A | meetings | live, chat | "what did I miss" mid-call: got distracted / joined late; ask the chat, answer without re-asking |
| 3 | foreign-language-call | A | meetings | live, chat | call in English/another language: pick the language, ask the chat to translate the last minutes, explain jargon, draft your reply |
| 4 | meeting-memory | A | meetings | claude-code, offline | "what did we decide about X a month ago": History search + an agent over `~/Documents/Heardly`; prep brief before a repeat call |
| 5 | sales-copilot | B | sales | live, chat | built-in `sales` assistant during a sales call; hints on screen, not in the ear |
| 6 | own-call-script | B | sales | chat | save your own script (onboarding call, support, consultation) → assistant follows it; edit/delete |
| 7 | follow-up-email | B | sales | chat | follow-up email + CRM note within minutes after the call (CRM via the user's own connector, or copy) |
| 8 | proposal-from-call | B | sales | chat | commercial proposal from a discovery call in the client's words; price list file in a Claude project; list of what's missing |
| 9 | custdev-interview | C | product | live, chat | `custdev` assistant during a customer interview + quick debrief after |
| 10 | research-synthesis | C | product | files, cli, claude-code | 10 interview recordings → `heardly -s -t` loop → Claude Code synthesis: pains by frequency with quotes |
| 11 | hiring-interview | C | hr | live, chat | interviewer side: `interview` assistant tracks what's not asked yet; scorecard with quotes after |
| 12 | client-revisions | C | product | live, chat | agency/designer: review call with a client → one list of revisions tied to screens/slides, with quotes and owners |
| 13 | dictate-prompts | D | engineering | dictation | dictate long prompts into Claude Code / Cursor / ChatGPT; replacement list for tech terms; mixed RU/EN |
| 14 | brain-dump-to-plan | D | everyday | dictation | ramble for 3 minutes → a chat turns it into a plan/spec; dictation History as a source |
| 15 | bug-from-call | D | engineering | live, chat, claude-code | client/QA describes a bug on a call → Claude Code reads the call, writes the issue (GitHub/Linear connector) and finds the code |
| 16 | voice-messages | D | everyday | dictation, offline | emails, Slack, Telegram by voice: hold-to-talk, replace selection, mute other apps, replacement list |
| 17 | youtube-subtitles-chapters | E | content | files, cli | video → SRT subtitles (free) + chapters/timecodes + description via a chat |
| 18 | podcast-to-posts | E | content | files, chat | podcast/stream/expert call → posts and short-clip moments with timecodes |
| 19 | lecture-notes | E | education | live, offline | lecture/webinar/YouTube course via app audio → notes, flashcards, questions; free 40 min |
| 20 | private-conversations | E | sensitive | offline, live, files | lawyer / therapist / doctor / NDA: fully offline workflow, chat switch off, anonymise names before any AI, local export |

Related slugs must come from this table.
