#!/usr/bin/env python3
"""Writes the share image (Open Graph, 1200x630 px) of each language into assets/shared/brand/ruukkilabra-jakokuva-<lang>.png.
Only existing material: the wordmark logo of the language (ruukkilabra-logo-<lang>.svg), the front page's own tagline (site.home_title
in lang/<lang>.json) and the site's colours and font (templates/site.css). Needs playwright and Pillow; run it again only when a logo
or a tagline changes. The files are published as brand/ruukkilabra-jakokuva-<lang>.png (the fi-easy pages use the fi image)."""
import os, json, pathlib, base64, io, sys
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
BRAND = ROOT / "assets/shared/brand"
FONT = ROOT / "templates/vendor/fonts/plus-jakarta-sans-latin-wght-normal.woff2"
BG, INK, GREEN = "#f7f3ec", "#14171e", "#1a4b2e"
LANGS = ("fi", "en")
HTML = """<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:J;font-weight:200 800;src:url(data:font/woff2;base64,{font}) format("woff2")}}
html,body{{margin:0;width:1200px;height:630px;background:{bg};font-family:J,sans-serif;overflow:hidden}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:28px;background:{green}}}
.logo{{position:absolute;left:110px;top:150px;width:980px}}
.tag{{position:absolute;left:112px;top:410px;width:980px;font-size:56px;font-weight:700;color:{ink};line-height:1.2}}
.rule{{position:absolute;left:112px;top:385px;width:120px;height:8px;background:#b85f2a;border-radius:4px}}
</style><div class=bar></div>
<img class=logo src="data:image/svg+xml;base64,{logo}"><div class=rule></div><div class=tag>{tag}</div>"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": "/opt/pw-browsers/chromium"} if pathlib.Path("/opt/pw-browsers/chromium").exists() and not os.environ.get("FL_DEFAULT_BROWSER") else {})); pg = b.new_page(viewport={"width": 1200, "height": 630})
        for lang in LANGS:
            tag = json.loads((ROOT / f"lang/{lang}.json").read_text())["site"]["home_title"]
            logo = base64.b64encode((BRAND / f"ruukkilabra-logo-{lang}.svg").read_bytes()).decode()
            pg.set_content(HTML.format(font=base64.b64encode(FONT.read_bytes()).decode(), bg=BG, ink=INK, green=GREEN, logo=logo, tag=tag))
            pg.wait_for_timeout(300)
            im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").quantize(64, dither=Image.Dither.NONE)
            im.save(BRAND / f"ruukkilabra-jakokuva-{lang}.png", optimize=True)
        b.close()


if __name__ == "__main__": main()
