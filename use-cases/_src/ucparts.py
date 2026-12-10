# -*- coding: utf-8 -*-
"""Building blocks for use-case bodies. Every helper returns bilingual HTML
(paired lang="ru" / lang="en" elements; html[data-lang] hides the other one).

Import in uc_*.py:  from ucparts import *
"""
import html as _html

__all__ = ["h2", "h3", "p", "ul", "prompt", "fig", "real", "need", "steps", "result",
           "note", "followup", "tips", "bi"]


def bi(ru: str, en: str, tag: str = "span") -> str:
    """Inline pair. Both strings may contain HTML."""
    return f'<{tag} lang="ru">{ru}</{tag}><{tag} lang="en">{en}</{tag}>'


def h2(id_: str, ru: str, en: str) -> str:
    return f'\n    <h2 id="{id_}">{bi(ru, en)}</h2>'


def h3(id_: str, ru: str, en: str) -> str:
    return f'\n    <h3 id="{id_}">{bi(ru, en)}</h3>'


def p(ru: str, en: str) -> str:
    return f'\n    <p>{bi(ru, en)}</p>'


def ul(items) -> str:
    """items: list of (ru, en)."""
    lis = "".join(f"<li>{bi(r, e)}</li>" for r, e in items)
    return f"\n    <ul>{lis}</ul>"


def prompt(ru: str, en: str, label_ru: str = "Запрос", label_en: str = "Prompt") -> str:
    """A copyable prompt the reader sends to the chat / agent. Plain text, newlines kept."""
    return (
        '\n    <div class="uc-prompt">'
        f'<div class="uc-prompt-h">{bi(label_ru, label_en)}'
        '<button class="uc-copy" type="button">' + bi("Копировать", "Copy") + '</button></div>'
        f'<pre lang="ru">{_html.escape(ru.strip())}</pre><pre lang="en">{_html.escape(en.strip())}</pre></div>'
    )


def fig(name: str, alt_ru: str, alt_en: str, cap_ru: str = "", cap_en: str = "", size: str = "") -> str:
    """A screenshot rendered into use-cases/img/<name>.png (+ <name>-en.png). gen.py pairs RU/EN.
    size: "" (full column, ≤820px) | "mid" (≤620px) | "narrow" (≤400px, for tall/portrait shots)."""
    cap = f"<figcaption>{bi(cap_ru, cap_en)}</figcaption>" if cap_ru else ""
    cls = f' class="{size}"' if size else ""
    return (f'\n    <figure{cls}><img src="img/{name}.png" alt="{_html.escape(alt_ru, quote=True)}" '
            f'data-alt-en="{_html.escape(alt_en, quote=True)}" loading="lazy">{cap}</figure>')


def real(name: str, alt_ru: str, alt_en: str, cap_ru: str = "", cap_en: str = "", size: str = "") -> str:
    """A real Heardly screenshot that already exists in docs/img/ (<name>.png + <name>-en.png).
    size: see fig(). Use "narrow" for menubar-popup, dictation bars and other portrait shots."""
    cap = f"<figcaption>{bi(cap_ru, cap_en)}</figcaption>" if cap_ru else ""
    cls = f' class="{size}"' if size else ""
    return (f'\n    <figure{cls}><img src="../docs/img/{name}.png" alt="{_html.escape(alt_ru, quote=True)}" '
            f'data-alt-en="{_html.escape(alt_en, quote=True)}" loading="lazy">{cap}</figure>')


def need(items) -> str:
    """'What you need' checklist. items: list of (ru, en, kind) where kind in
    'req' (required), 'opt' (optional), 'pro' (needs Pro)."""
    tag = {"req": ("Нужно", "Required"), "opt": ("По желанию", "Optional"), "pro": ("Pro", "Pro")}
    lis = "".join(
        f'<li class="k-{k}"><span class="uc-k">{bi(*tag[k])}</span><span class="uc-v">{bi(r, e)}</span></li>'
        for r, e, k in items)
    return f'\n    <ul class="uc-need">{lis}</ul>'


def steps(items) -> str:
    """Numbered steps. items: list of (title_ru, title_en, body_html) — body_html is
    already-bilingual HTML (use p(), fig(), prompt() inside) or ''."""
    lis = "".join(f"<li><b>{bi(tr, te)}</b>{body}</li>" for tr, te, body in items)
    return f'\n    <ol class="steps uc-steps">{lis}</ol>'


def result(ru_html: str, en_html: str, title_ru: str = "Что ответил чат", title_en: str = "What the chat replied") -> str:
    """An example output, shown as a framed answer (text, not an image — readers copy from it)."""
    return (f'\n    <div class="uc-result"><div class="uc-result-h">{bi(title_ru, title_en)}</div>'
            f'<div lang="ru">{ru_html}</div><div lang="en">{en_html}</div></div>')


def note(kind: str, title_ru: str, title_en: str, ru: str, en: str) -> str:
    """kind: tip | warn | pro (docs.css callouts)."""
    return f'\n    <div class="note {kind}"><b>{bi(title_ru, title_en)}</b><p>{bi(ru, en)}</p></div>'


def followup(id_: str, title_ru: str, title_en: str, text_ru: str, text_en: str, prompt_ru: str, prompt_en: str) -> str:
    """One follow-up: h3 + explanation + copyable prompt."""
    return h3(id_, title_ru, title_en) + p(text_ru, text_en) + prompt(prompt_ru, prompt_en)


def tips(items) -> str:
    """Tips/limits as h3 + paragraph. items: list of (id, title_ru, title_en, ru, en)."""
    return "".join(h3(i, tr, te) + p(r, e) for i, tr, te, r, e in items)
