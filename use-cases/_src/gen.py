#!/usr/bin/env python3
"""Builds the Use cases section: use-cases/index.html + one page per use case.

    python3 use-cases/_src/gen.py            # all uc_*.py modules in this folder

Content lives in uc_*.py (PAGES dict, see SPEC.md). Shared look: ../docs/docs.css + uc.css,
TOC and download dialog from ../docs/docs.js, copy buttons and filters from uc.js.
"""
import html
import importlib
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
SITE = OUT.parent

CATS = {  # key: (ru, en)
    "meetings": ("Встречи", "Meetings"),
    "sales": ("Продажи", "Sales"),
    "product": ("Продукт и исследования", "Product & research"),
    "hr": ("Найм", "Hiring"),
    "engineering": ("Разработка", "Engineering"),
    "content": ("Контент", "Content"),
    "education": ("Учёба", "Education"),
    "everyday": ("Каждый день", "Everyday"),
    "sensitive": ("Конфиденциально", "Sensitive work"),
}
TOOLS = {  # key: (ru, en) — which part of Heardly the use case runs on
    "chat": ("Claude и ChatGPT", "Claude & ChatGPT"),
    "claude-code": ("Claude Code", "Claude Code"),
    "live": ("Запись звонка", "Call recording"),
    "dictation": ("Диктовка", "Dictation"),
    "files": ("Файлы", "Files"),
    "cli": ("Терминал", "Terminal"),
    "offline": ("Без интернета", "Offline"),
}
# Order on the index page: basics first, then MCP depth.
ORDER = [
    "meeting-summary", "voice-messages", "dictate-prompts", "lecture-notes",
    "catch-up-live", "follow-up-email", "sales-copilot", "own-call-script",
    "foreign-language-call", "meeting-memory", "custdev-interview", "research-synthesis",
    "hiring-interview", "proposal-from-call", "client-revisions", "bug-from-call",
    "brain-dump-to-plan", "youtube-subtitles-chapters", "podcast-to-posts", "private-conversations",
]

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
import seo_ld  # noqa: E402
import seo_meta  # noqa: E402

DL = "https://github.com/kekoborn/heardly-releases/releases/latest/download/Heardly.dmg"

HEAD = """<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<script src="../assets/lang.js"></script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title data-en="{mt_en} — Heardly">{mt} — Heardly</title>
<meta name="description" content="{md}" data-en="{md_en}">
<link rel="canonical" href="https://heardly.pro/use-cases/{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Heardly">
<meta property="og:title" content="{mt} — Heardly" data-en="{mt_en} — Heardly">
<meta property="og:description" content="{md}" data-en="{md_en}">
<meta property="og:url" content="https://heardly.pro/use-cases/{canon}">
<meta property="og:image" content="https://heardly.pro/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ru_RU">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F6F4EF">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="stylesheet" href="../assets/fonts/fonts.css">
<link rel="stylesheet" href="../docs/docs.css">
<link rel="stylesheet" href="uc.css">
{ld}</head>
<body class="uc">

<header class="d-header">
  <div class="d-nav">
    <a class="d-brand" href="../"><img src="../docs/img/logo.png" alt="" width="26" height="26">Heardly<span class="tag"><span lang="ru">Сценарии</span><span lang="en">Use cases</span></span></a>
    <nav class="uc-top">
      <a href="./"{cur_uc}><span lang="ru">Сценарии</span><span lang="en">Use cases</span></a>
      <a href="../docs/"><span lang="ru">Документация</span><span lang="en">Docs</span></a>
    </nav>
    <div class="d-nav-r">
      <a class="btn btn-w" href="{dl}"><span lang="ru">Скачать</span><span lang="en">Download</span></a>
    </div>
  </div>
</header>
"""

FOOT = """
<footer class="d-foot">
  <div class="in">
    <span>© 2026 Heardly</span>
    <a href="../"><span lang="ru">Про Heardly</span><span lang="en">About Heardly</span></a>
    <a href="./"><span lang="ru">Все сценарии</span><span lang="en">All use cases</span></a>
    <a href="../docs/"><span lang="ru">Документация</span><span lang="en">Docs</span></a>
    <a href="../docs/support.html"><span lang="ru">Поддержка</span><span lang="en">Support</span></a>
    <a href="../vs/"><span lang="ru">Сравнения</span><span lang="en">Compare</span></a>
    <a href="../guides/"><span lang="ru">Гайды</span><span lang="en">Guides</span></a>
    <a href="../about/"><span lang="ru">О Heardly</span><span lang="en">About</span></a>
  </div>
</footer>

<script src="../docs/docs.js"></script>
<script src="uc.js"></script>
<script src="../assets/consent.js" defer></script>
</body>
</html>
"""

FIGURE = re.compile(r"<figure([^>]*)>(.*?)</figure>", re.S)
REQUIRED = ["title_ru", "title_en", "lede_ru", "lede_en", "cat", "tools", "minutes", "plan", "cover", "thumb", "body"]


def bi(ru, en, tag="span"):
    return f'<{tag} lang="ru">{ru}</{tag}><{tag} lang="en">{en}</{tag}>'


def img_file(src: str) -> pathlib.Path:
    return (OUT / src).resolve()


def bilingual_figures(body: str, slug: str) -> str:
    """Each <figure> becomes a RU/EN pair: <name>.png and <name>-en.png, alt from data-alt-en."""
    def pair(m):
        attrs, inner = m.group(1), m.group(2)
        if 'lang="' in attrs:
            return m.group(0)
        src = re.search(r'src="([^"]+)\.png"', inner)
        if not src:
            raise SystemExit(f"{slug}: <figure> without a .png")
        base = src.group(1)
        for b in (base, base + "-en"):
            if not img_file(b + ".png").exists():
                raise SystemExit(f"{slug}: missing image {b}.png")
        alt_en = re.search(r'data-alt-en="([^"]*)"', inner)
        if not alt_en:
            raise SystemExit(f"{slug}: figure {base} has no data-alt-en")
        ru_inner = re.sub(r'\s*data-alt-en="[^"]*"', "", inner)
        en_inner = ru_inner.replace(f'src="{base}.png"', f'src="{base}-en.png"')
        en_inner = re.sub(r'alt="[^"]*"', lambda _: f'alt="{alt_en.group(1)}"', en_inner, count=1)
        return f'<figure{attrs} lang="ru">{ru_inner}</figure>\n    <figure{attrs} lang="en">{en_inner}</figure>'
    return FIGURE.sub(pair, body)


def plan_label(plan):
    return {"free": ("Бесплатно", "Free"), "pro": ("Pro", "Pro"),
            "mixed": ("Бесплатно или Pro", "Free or Pro")}[plan]


def chips(p):
    out = []
    for t in p["tools"]:
        out.append(f'<span class="uc-chip">{bi(*TOOLS[t])}</span>')
    return "".join(out)


def meta_for(slug, title, title_en, desc, desc_en):
    tr, te, dr, de = seo_meta.lookup("use-cases", slug)
    return dict(mt=html.escape(tr) if tr else title, mt_en=html.escape(te) if te else title_en,
                md=html.escape(dr, quote=True) if dr else desc, md_en=html.escape(de, quote=True) if de else desc_en)


def card(slug, p):
    c = CATS[p["cat"]]
    data_tools = " ".join(p["tools"])
    return (
        f'<a class="uc-card" href="{slug}.html" data-cat="{p["cat"]}" data-tools="{data_tools}">'
        f'<span class="uc-thumb"><img lang="ru" src="img/{p["thumb"]}.png" alt="Превью сценария: {html.escape(p["title_ru"], quote=True)}" loading="lazy">'
        f'<img lang="en" src="img/{p["thumb"]}-en.png" alt="Use case preview: {html.escape(p["title_en"], quote=True)}" loading="lazy"></span>'
        f'<span class="uc-card-b"><b>{bi(p["title_ru"], p["title_en"])}</b>'
        f'<span class="uc-meta">{bi(*c)} · {bi(str(p["minutes"]) + " мин", str(p["minutes"]) + " min")}</span>'
        f'<span class="uc-card-chips">{chips(p)}</span></span></a>'
    )


def page(slug, p, pages):
    for k in REQUIRED:
        if k not in p:
            raise SystemExit(f"{slug}: missing field {k}")
    if p["cat"] not in CATS:
        raise SystemExit(f"{slug}: unknown cat {p['cat']}")
    for t in p["tools"]:
        if t not in TOOLS:
            raise SystemExit(f"{slug}: unknown tool {t}")
    for b in (p["thumb"], p["thumb"] + "-en"):
        if not (OUT / "img" / f"{b}.png").exists():
            raise SystemExit(f"{slug}: missing thumb img/{b}.png")
    body = bilingual_figures(p["body"], slug)
    cover = bilingual_figures(
        f'<figure class="uc-cover"><img src="img/{p["cover"]}.png" alt="{html.escape(p["title_ru"], quote=True)}" '
        f'data-alt-en="{html.escape(p["title_en"], quote=True)}"></figure>', slug)
    related = [r for r in p.get("related", []) if r in pages][:3]
    rel = ""
    if related:
        rel = ('\n    <h2 id="more">' + bi("Ещё сценарии", "More use cases") + '</h2>\n    <div class="uc-grid uc-grid-s">'
               + "".join(card(r, pages[r]) for r in related) + "</div>")
    c = CATS[p["cat"]]
    head = HEAD.format(title=html.escape(p["title_ru"]), desc=html.escape(p["lede_ru"], quote=True), title_en=html.escape(p["title_en"]), desc_en=html.escape(p["lede_en"], quote=True), canon=slug + ".html", dl=DL, cur_uc="", **meta_for(slug, html.escape(p["title_ru"]), html.escape(p["title_en"]), html.escape(p["lede_ru"], quote=True), html.escape(p["lede_en"], quote=True)), ld=seo_ld.block(seo_ld.breadcrumbs([("Главная","Home","/"),("Сценарии","Use cases","/use-cases/"),(p["title_ru"],p["title_en"],"/use-cases/"+slug+".html")]), seo_ld.article("/use-cases/"+slug+".html", p["title_ru"], p["title_en"], p["lede_ru"], p["lede_en"])))
    main = f"""
<div class="uc-shell">
  <main class="d-main uc-main">
    <a class="uc-back" href="./">{bi("← Все сценарии", "← All use cases")}</a>
    <div class="uc-eyebrow"><span class="uc-cat">{bi(*c)}</span><span>{bi(str(p["minutes"]) + " мин", str(p["minutes"]) + " min")}</span><span class="uc-plan">{bi(*plan_label(p["plan"]))}</span>{chips(p)}</div>
    <h1>{bi(p["title_ru"], p["title_en"])}</h1>
    <p class="d-lede">{bi(p["lede_ru"], p["lede_en"])}</p>
    {cover}
{body.rstrip()}
{rel}
  </main>
  <aside class="d-toc"></aside>
</div>
"""
    (OUT / f"{slug}.html").write_text(head + main + FOOT, encoding="utf-8")
    print("wrote", f"use-cases/{slug}.html")


def index(pages):
    order = [s for s in ORDER if s in pages] + sorted(s for s in pages if s not in ORDER)
    used_cats = [k for k in CATS if any(pages[s]["cat"] == k for s in order)]
    used_tools = [k for k in TOOLS if any(k in pages[s]["tools"] for s in order)]
    fcat = "".join(f'<button type="button" data-f="cat" data-v="{k}">{bi(*CATS[k])}</button>' for k in used_cats)
    ftool = "".join(f'<button type="button" data-f="tools" data-v="{k}">{bi(*TOOLS[k])}</button>' for k in used_tools)
    head = HEAD.format(title="Сценарии", desc="Как люди используют Heardly: от заметок после встречи до подсказок в Claude и ChatGPT во время звонка. Пошагово, с примерами запросов.",
                       title_en="Use cases", desc_en="How people use Heardly: from notes after a meeting to hints in Claude and ChatGPT during the call itself. Step by step, with example prompts.", canon="",
                       dl=DL, cur_uc=' aria-current="page"', **meta_for("index", "Сценарии", "Use cases", "Как люди используют Heardly: от заметок после встречи до подсказок в Claude и ChatGPT во время звонка. Пошагово, с примерами запросов.", "How people use Heardly: from notes after a meeting to hints in Claude and ChatGPT during the call itself. Step by step, with example prompts."), ld=seo_ld.block(seo_ld.breadcrumbs([("Главная","Home","/"),("Сценарии","Use cases","/use-cases/")])))
    main = f"""
<main class="uc-hub">
  <div class="d-eyebrow">{bi("Сценарии", "Use cases")}</div>
  <h1>{bi("Что можно сделать с Heardly", "What you can do with Heardly")}</h1>
  <p class="d-lede">{bi(
      "Пошаговые сценарии: от заметок после встречи и диктовки писем до подсказок в Claude и ChatGPT прямо во время звонка. В каждом — что понадобится, готовые запросы и пример результата.",
      "Step-by-step use cases, from notes after a meeting and dictated emails to hints in Claude and ChatGPT during the call itself. Each one lists what you need, ready-to-copy prompts and an example of the result.")}</p>
  <div class="uc-filters">
    <div class="uc-frow"><span class="uc-flabel">{bi("Задача", "Area")}</span><button type="button" class="on" data-f="cat" data-v="">{bi("Все", "All")}</button>{fcat}</div>
    <div class="uc-frow"><span class="uc-flabel">{bi("Чем", "With")}</span><button type="button" class="on" data-f="tools" data-v="">{bi("Всё", "Anything")}</button>{ftool}</div>
  </div>
  <div class="uc-grid">{"".join(card(s, pages[s]) for s in order)}</div>
  <p class="uc-empty" hidden>{bi("Под такой фильтр сценариев нет.", "No use cases match this filter.")}</p>
</main>
"""
    (OUT / "index.html").write_text(head + main + FOOT, encoding="utf-8")
    print("wrote use-cases/index.html")


if __name__ == "__main__":
    sys.path.insert(0, str(SRC))
    mods = sys.argv[1:] or sorted(f.stem for f in SRC.glob("uc_*.py"))
    pages = {}
    for m in mods:
        part = importlib.import_module(m).PAGES
        dup = set(part) & set(pages)
        if dup:
            raise SystemExit(f"duplicate slugs: {dup}")
        pages.update(part)
    for slug, p in pages.items():
        page(slug, p, pages)
    index(pages)
