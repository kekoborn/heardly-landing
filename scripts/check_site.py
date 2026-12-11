#!/usr/bin/env python3
"""Проверка собранного сайта (_site): битые внутренние ссылки и ресурсы, остатки чужого языка,
canonical и hreflang у каждой страницы. Завершается с кодом 1, если нашлось что-то из первых трёх.

    python3 scripts/check_site.py [_site]
"""
import html as htmllib
import pathlib
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()
BASE = "https://heardly.pro"
ATTR = re.compile(r'\b(?:href|src|action|poster)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', re.I)


def exists(path):
    p = SITE / unquote(path.lstrip("/"))
    return p.is_file() or (p.is_dir() and (p / "index.html").is_file())


def visible_text(s):
    s = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return htmllib.unescape(s)


errors, warns = [], []
pages = sorted(SITE.rglob("*.html"))
for f in pages:
    rel = "/" + f.relative_to(SITE).as_posix()
    if rel.startswith("/docs/_src") or rel.startswith("/use-cases/_src"):
        continue
    s = f.read_text(encoding="utf-8")
    url = rel[: -len("index.html")] if rel.endswith("/index.html") else rel
    # ссылки и ресурсы
    body = re.sub(r"<script\b[^>]*>.*?</script>", lambda m: re.sub(r"\bsrc=", "src=", m.group(0)[: m.group(0).find(">") + 1]), s, flags=re.S)
    for m in ATTR.finditer(body):
        v = (m.group(1) or m.group(2) or "").strip()
        if not v or v.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
            continue
        sp = urlsplit(v)
        if sp.scheme in ("http", "https") and sp.netloc not in ("heardly.pro", "www.heardly.pro"):
            continue
        path = urlsplit(urljoin(BASE + url, v)).path
        if not exists(path):
            errors.append(f"битая ссылка {v} на {url}")
    # язык
    m = re.search(r'<html[^>]*data-fixed-lang="(ru|en)"', s)
    if m:
        lang = m.group(1)
        other = "en" if lang == "ru" else "ru"
        left = len(re.findall(rf'<(?!html)[a-z0-9]+\b[^>]*\slang="{other}"', s))
        if left:
            errors.append(f"остались элементы lang={other} на {url}: {left}")
        txt = visible_text(s)
        if lang == "en":
            cyr = len(re.findall(r"[А-Яа-яЁё]", txt))
            if cyr > 40:
                warns.append(f"кириллица в EN ({cyr} симв.) на {url}")
        if len(re.findall(r'rel="canonical"', s)) != 1:
            errors.append(f"canonical != 1 на {url}")
        if len(re.findall(r'rel="alternate" hreflang=', s)) != 3:
            errors.append(f"hreflang != 3 на {url}")

print(f"страниц проверено: {len(pages)}")
for w in warns[:30]:
    print("WARN", w)
for e in errors[:60]:
    print("ERR ", e)
print(f"ошибок: {len(errors)}, предупреждений: {len(warns)}")
sys.exit(1 if errors else 0)
