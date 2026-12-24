#!/usr/bin/env python3
"""Сборка сайта: из двуязычных исходников делает RU-версию (те же адреса) и EN-версию (/en/…).

Исходники остаются как есть: в каждой странице оба языка рядом (`lang="ru"` / `lang="en"`).
Скрипт кладёт в `_site/`:
  * RU: те же URL, что и сейчас; из HTML вырезано всё с lang="en";
  * EN: те же страницы под /en/, вырезано всё с lang="ru", заголовок и описание из data-en,
    внутренние ссылки ведут в /en/;
  * canonical, hreflang (ru, en, x-default) и sitemap.xml со всеми парами.
Страницы вне списка I18N (activate, admin, gift, invite, 404) копируются без изменений.

Запуск из корня репозитория: python3 scripts/build_site.py [каталог_вывода]
Только стандартная библиотека.
"""
import html as htmllib
import json
import pathlib
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "_site"
BASE = "https://heardly.pro"
TODAY = "2026-12-11"

# Страницы, у которых есть пара RU/EN, собираемая из одного файла.
I18N_DIRS = ["docs", "use-cases", "vs", "guides", "about"]
I18N_FILES = ["index.html"]
# Страницы с готовой отдельной EN-версией (/x/ и /x/en/): на них ведут ссылки с EN-страниц.
LEGAL = {"/legal/": "/legal/en/", "/privacy/": "/privacy/en/", "/consent/": "/consent/en/", "/cookies/": "/cookies/en/"}
EXCLUDE_NAMES = {".git", ".github", "scripts", "counter", "_site", "__pycache__", ".DS_Store", "README.md", "DESIGN.md", "PRODUCT.md", "sitemap.xml"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


# ── вырезание элементов другого языка ────────────────────────────────────────
class Ranges(HTMLParser):
    def __init__(self, src, drop_lang):
        super().__init__(convert_charrefs=False)
        self.src, self.drop = src, drop_lang
        self.starts = [0]
        for m in re.finditer("\n", src):
            self.starts.append(m.end())
        self.stack = []   # (tag, start_abs, drop)
        self.ranges = []

    def abs(self):
        ln, off = self.getpos()
        return self.starts[ln - 1] + off

    def handle_starttag(self, tag, attrs):
        if tag == "html":
            return
        a = self.abs()
        d = dict(attrs).get("lang") == self.drop
        if tag in VOID:
            if d:
                self.ranges.append((a, a + len(self.get_starttag_text())))
            return
        self.stack.append((tag, a, d))

    def handle_startendtag(self, tag, attrs):
        if tag == "html":
            return
        a = self.abs()
        if dict(attrs).get("lang") == self.drop:
            self.ranges.append((a, a + len(self.get_starttag_text())))

    def handle_endtag(self, tag):
        if tag == "html" or tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                t, a, d = self.stack[i]
                del self.stack[i:]
                if d:
                    e = self.src.index(">", self.abs()) + 1
                    self.ranges.append((a, e))
                return


def strip_lang(src, drop):
    p = Ranges(src, drop)
    p.feed(src)
    p.close()
    rs = sorted(p.ranges)
    merged = []
    for s, e in rs:
        if merged and s < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    out, pos = [], 0
    for s, e in merged:
        out.append(src[pos:s])
        pos = e
    out.append(src[pos:])
    return "".join(out)


# ── адреса ────────────────────────────────────────────────────────────────────
def url_of(rel):
    """index.html → /, docs/index.html → /docs/, docs/x.html → /docs/x.html"""
    p = "/" + rel.replace("\\", "/")
    return p[: -len("index.html")] if p.endswith("/index.html") or p == "/index.html" else p


def en_of(url):
    return "/en" + url


def i18n_pages():
    out = []
    for f in I18N_FILES:
        if (ROOT / f).exists():
            out.append(f)
    for d in I18N_DIRS:
        for p in sorted((ROOT / d).rglob("*.html")) if (ROOT / d).exists() else []:
            rel = p.relative_to(ROOT).as_posix()
            if "/_src/" in "/" + rel:
                continue
            out.append(rel)
    return out


# ── EN: ссылки и ресурсы ───────────────────────────────────────────────────────
def rewrite_ref(value, page_url, pages_urls):
    v = value.strip()
    if not v or v.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return value
    sp = urlsplit(v)
    if sp.scheme in ("http", "https") and sp.netloc not in ("heardly.pro", "www.heardly.pro"):
        return value
    absu = urljoin(BASE + page_url, v)
    path = urlsplit(absu).path
    tail = ""
    if sp.query:
        tail += "?" + sp.query
    if sp.fragment:
        tail += "#" + sp.fragment
    norm = path
    if norm.endswith("/index.html"):
        norm = norm[: -len("index.html")]
    if norm in pages_urls:
        return en_of(norm) + tail
    if norm in LEGAL:
        return LEGAL[norm] + tail
    return path + tail   # ресурсы (assets, img, css, js, dmg-ссылки на свой домен): абсолютный путь от корня


ATTR_RE = re.compile(r'(\b(?:href|src|action|poster)\s*=\s*)("([^"]*)"|\'([^\']*)\')', re.I)


def rewrite_attrs(s, page_url, pages_urls):
    def sub(m):
        q = m.group(2)[0]
        val = m.group(3) if m.group(3) is not None else m.group(4)
        return m.group(1) + q + rewrite_ref(val, page_url, pages_urls) + q
    return ATTR_RE.sub(sub, s)


CSS_URL_RE = re.compile(r'url\(\s*(["\']?)([^)"\']+)\1\s*\)')


def rewrite_css_urls(s, page_url):
    def sub(m):
        u = m.group(2)
        if u.startswith(("data:", "http:", "https:", "#", "/")):
            return m.group(0)
        return "url(" + m.group(1) + urlsplit(urljoin(BASE + page_url, u)).path + m.group(1) + ")"
    return CSS_URL_RE.sub(sub, s)


def apply_data_en(head):
    """title / meta с data-en: подставить английский текст и убрать атрибут."""
    def title(m):
        return "<title>" + htmllib.escape(htmllib.unescape(m.group(2)), quote=False) + "</title>"
    def tag(m):
        t = m.group(0)
        en = re.search(r'\sdata-en="([^"]*)"', t)
        if not en:
            return t
        t = re.sub(r'\sdata-en="[^"]*"', "", t)
        return re.sub(r'(\bcontent\s*=\s*)"[^"]*"', lambda c: c.group(1) + '"' + en.group(1) + '"', t, count=1)
    ten = re.search(r"<title([^>]*)>(.*?)</title>", head, re.S)
    if ten:
        e = re.search(r'data-en="([^"]*)"', ten.group(1))
        if e:
            head = head.replace(ten.group(0), "<title>" + e.group(1) + "</title>", 1)
    head = re.sub(r"<meta\b[^>]*\sdata-en=\"[^\"]*\"[^>]*>", tag, head)
    return head


def seo_links(head, ru_url, lang):
    """canonical, og:url, og:locale и hreflang для пары."""
    own = BASE + (ru_url if lang == "ru" else en_of(ru_url))
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + own + m.group(2), head, count=1)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + own + m.group(2), head, count=1)
    if lang == "en":
        head = head.replace('<meta property="og:locale" content="ru_RU">', '<meta property="og:locale" content="en_US">')
        head = head.replace('<meta property="og:locale:alternate" content="en_US">', '<meta property="og:locale:alternate" content="ru_RU">')
    alt = (f'<link rel="alternate" hreflang="ru" href="{BASE}{ru_url}">\n'
           f'<link rel="alternate" hreflang="en" href="{BASE}{en_of(ru_url)}">\n'
           f'<link rel="alternate" hreflang="x-default" href="{BASE}{ru_url}">\n')
    m = re.search(r'<link rel="canonical"[^>]*>\n?', head)
    if m:
        head = head[: m.end()] + alt + head[m.end():]
    return head


def jsonld_dates(s, date):
    """Article/TechArticle: dateModified из git (как lastmod в sitemap) и общее превью."""
    def sub(m):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        if isinstance(d, dict) and d.get("@type") in ("Article", "TechArticle"):
            d.setdefault("dateModified", date)
            d.setdefault("image", BASE + "/assets/og.png")
        return m.group(1) + json.dumps(d, ensure_ascii=False, indent=1) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', sub, s, flags=re.S)


def jsonld_lang(s, lang):
    def sub(m):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        def walk(x):
            if isinstance(x, dict):
                for k, v in list(x.items()):
                    if isinstance(v, str) and "|||" in v:
                        en, ru = [t.strip() for t in v.split("|||", 1)]
                        x[k] = en if lang == "en" else ru
                    elif isinstance(v, str) and v.startswith("loc:"):
                        path = v[4:]
                        x[k] = BASE + (en_of(path) if lang == "en" else path)
                    elif k == "inLanguage" and isinstance(v, list):
                        x[k] = lang
                    else:
                        walk(v)
            elif isinstance(x, list):
                for i in x:
                    walk(i)
        walk(d)
        return m.group(1) + json.dumps(d, ensure_ascii=False, indent=1) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', sub, s, flags=re.S)


SWITCH = {
    "ru": '<p class="langsw" data-nosnippet style="margin:0;padding:18px 16px 26px;text-align:center;font:14px/1.4 -apple-system,BlinkMacSystemFont,sans-serif;color:#686A74"><a href="{u}" hreflang="en" style="color:inherit">English version</a></p>\n',
    "en": '<p class="langsw" data-nosnippet style="margin:0;padding:18px 16px 26px;text-align:center;font:14px/1.4 -apple-system,BlinkMacSystemFont,sans-serif;color:#686A74"><a href="{u}" hreflang="ru" style="color:inherit">Версия на русском</a></p>\n',
}


# Счётчик заходов и экран для телефонов: один файл на все страницы (assets/visits.js).
VISITS = '<script src="/assets/visits.js" defer></script>\n'


def build_page(src, rel, lang, pages_urls):
    ru_url = url_of(rel)
    s = strip_lang(src, "en" if lang == "ru" else "ru")
    s = re.sub(r"<html\b[^>]*>", f'<html lang="{lang}" data-lang="{lang}" data-fixed-lang="{lang}">', s, count=1)
    if lang == "en":
        # относительные ссылки вычисляются от исходного адреса страницы, а не от /en/…
        s = rewrite_attrs(s, ru_url, pages_urls)
        s = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + rewrite_css_urls(m.group(2), ru_url) + m.group(3), s, flags=re.S)
        s = re.sub(r'(style\s*=\s*")([^"]*)(")', lambda m: m.group(1) + rewrite_css_urls(m.group(2), ru_url) + m.group(3), s)
    head, sep, body = s.partition("</head>")
    if lang == "en":
        head = apply_data_en(head)
    else:
        head = re.sub(r'\sdata-en="[^"]*"', "", head)
    head = seo_links(head, ru_url, lang)
    head = jsonld_lang(head, lang)
    head = jsonld_dates(head, lastmod(rel))
    s = head + sep + body
    body = re.sub(r"<!--\s*THESIS:.*?-->\s*", "", body, count=1, flags=re.S)
    s = head + sep + body
    target = BASE + (en_of(ru_url) if lang == "ru" else ru_url)
    sw = SWITCH[lang].format(u=en_of(ru_url) if lang == "ru" else ru_url)
    s = s.replace("</body>", sw + VISITS + "</body>", 1)
    s = jsonld_lang(s, lang)
    return s


def lastmod(rel):
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return r or TODAY
    except Exception:
        return TODAY


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    def ignore(d, names):
        return [n for n in names if n in EXCLUDE_NAMES or n == "_src"]
    shutil.copytree(ROOT, OUT, ignore=ignore)
    pages = i18n_pages()
    pages_urls = {url_of(p) for p in pages}
    entries = []
    for rel in pages:
        src = (ROOT / rel).read_text(encoding="utf-8")
        ru = build_page(src, rel, "ru", pages_urls)
        en = build_page(src, rel, "en", pages_urls)
        (OUT / rel).write_text(ru, encoding="utf-8")
        en_path = OUT / "en" / rel
        en_path.parent.mkdir(parents=True, exist_ok=True)
        en_path.write_text(en, encoding="utf-8")
        entries.append((url_of(rel), lastmod(rel), rel))
    # sitemap: пары со ссылками hreflang
    x = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    def pair(ru_u, en_u, lm, pr):
        alts = (f'<xhtml:link rel="alternate" hreflang="ru" href="{BASE}{ru_u}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{BASE}{en_u}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{ru_u}"/>')
        for u in (ru_u, en_u):
            x.append(f"  <url><loc>{BASE}{u}</loc>{alts}<lastmod>{lm}</lastmod></url>")
    for u, lm, rel in entries:
        pr = "1.0" if u == "/" else "0.8" if u in ("/docs/", "/use-cases/", "/vs/", "/guides/") else "0.7" if rel.startswith(("use-cases", "vs", "guides")) else "0.6"
        pair(u, en_of(u), lm, pr)
    for ru_u, en_u in LEGAL.items():
        if ru_u == "/consent/":
            continue
        pair(ru_u, en_u, lastmod(ru_u.strip("/") + "/index.html"), "0.2")
    x.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(x) + "\n", encoding="utf-8")
    print(f"built {len(pages)} pages x2 → {OUT}")


if __name__ == "__main__":
    main()
