#!/usr/bin/env python3
"""Обновляет список страниц для подсказок в 404.html (между /*PAGES*/ и /*END*/).
Берёт путь, русский и английский заголовок из самих .html. Запуск из корня репозитория:
    python3 scripts/update-404-pages.py
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"admin", "activate", "invite", "gift", "consent", "cookies", "privacy"}

def titles(f):
    s = f.read_text(encoding="utf-8")
    m = re.search(r"<title([^>]*)>(.*?)</title>", s, re.S)
    if not m:
        return None
    ru = html.unescape(m.group(2)).strip()
    e = re.search(r'data-en="([^"]*)"', m.group(1))
    en = html.unescape(e.group(1)).strip() if e else ""
    strip = lambda t: re.sub(r"\s*[—-]\s*Heardly$", "", t)
    return strip(ru), strip(en)

pages = []
for f in sorted(ROOT.rglob("index.html")) + sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT)
    if rel.parts[0] in SKIP or "_src" in rel.parts or rel.name == "404.html" or "en" in rel.parts:
        continue
    url = "/" + ("" if rel.name == "index.html" and len(rel.parts) == 1 else
                 "/".join(rel.parts[:-1]) + "/" if rel.name == "index.html" else "/".join(rel.parts))
    if any(p["p"] == url for p in pages):
        continue
    t = titles(f)
    if t:
        pages.append({"p": url, "r": t[0] or t[1], "e": t[1]})
js = json.dumps(pages, ensure_ascii=False, separators=(",", ":"))
f = ROOT / "404.html"
s = f.read_text(encoding="utf-8")
s = re.sub(r"/\*PAGES\*/.*?/\*END\*/", lambda m: "/*PAGES*/var PAGES = " + js + ";/*END*/", s, count=1, flags=re.S)
f.write_text(s, encoding="utf-8")
print(len(pages), "pages")
