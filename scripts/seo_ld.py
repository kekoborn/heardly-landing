"""JSON-LD для генераторов docs / use-cases / vs: хлебные крошки и статья.

Двуязычные строки пишем как «EN|||RU» (так же, как description на главной);
scripts/build_site.py оставляет нужную половину. Пути пишем как «loc:/docs/x.html»:
в EN-сборке build_site превратит их в /en/docs/x.html.
Разметка описывает только то, что видно на странице (заголовок, цепочка ссылок). Дат нет: настоящих у нас нет.
"""
import json

BASE = "https://heardly.pro"
ORG = {"@type": "Organization", "name": "Heardly", "url": BASE + "/"}


def _b(ru, en):
    return f"{en}|||{ru}"


def breadcrumbs(items):
    """items: [(ru, en, path)], последний элемент — сама страница."""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": _b(ru, en), "item": "loc:" + path}
            for i, (ru, en, path) in enumerate(items, 1)
        ],
    }


def article(path, title_ru, title_en, desc_ru, desc_en, kind="TechArticle"):
    return {
        "@context": "https://schema.org",
        "@type": kind,
        "headline": _b(title_ru, title_en),
        "description": _b(desc_ru, desc_en),
        "mainEntityOfPage": "loc:" + path,
        "inLanguage": ["ru", "en"],
        "author": ORG,
        "publisher": ORG,
    }


def block(*objs):
    return "".join(
        '<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False, indent=1) + "\n</script>\n"
        for o in objs
    )
