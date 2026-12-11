#!/usr/bin/env python3
"""Render every `.shot[data-name]` in the given HTML files to use-cases/img/<name>.png at 2x.

    python3 use-cases/_src/shots/render.py use-cases/_src/shots/<slug>.html [more.html ...]

Uses the installed Google Chrome through Playwright (channel="chrome").
Each RU shot needs an EN twin named <name>-en; the script warns when one is missing.
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / "img"


def main(files):
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
        for f in files:
            path = pathlib.Path(f).resolve()
            page.goto(path.as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(300)
            names = []
            for el in page.query_selector_all(".shot[data-name]"):
                name = el.get_attribute("data-name")
                el.screenshot(path=str(OUT / f"{name}.png"))
                names.append(name)
                print("wrote", f"img/{name}.png")
            ru = {n for n in names if not n.endswith("-en")}
            for n in sorted(ru):
                if f"{n}-en" not in names:
                    print(f"WARNING: {path.name}: no EN twin for {n}")
        browser.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
