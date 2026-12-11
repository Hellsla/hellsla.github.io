#!/usr/bin/env python3
"""Writes the course share image (Open Graph, 1200x630 px) of Transatlantic Space Camp into assets/shared/brand/tsc-jakokuva.png
(work queue 75.S1; teacher 2026-12-10, B 364 and B 366). Drawn here as plain SVG and rendered with Pillow-free Chromium: navy #012169 sky,
pink #FCA5C7 orbits and a planet arc, a few stars, a small spacecraft; no people, no text, no names, no logos, no contact details.
The picture is the course's own and is listed for the teacher in the pull request README. Needs playwright and Pillow; run it again only
when this drawing changes. Published as brand/tsc-jakokuva.png."""
import os, io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/shared/brand/tsc-jakokuva.png"
NAVY, PINK, WHITE = "#012169", "#FCA5C7", "#FFFFFF"
STARS = [(90, 80, 3), (210, 190, 2), (330, 60, 2.5), (470, 150, 2), (600, 70, 3), (760, 40, 2), (880, 120, 2.5), (1010, 60, 2), (1120, 170, 3),
         (140, 330, 2), (260, 470, 2.5), (60, 540, 2), (400, 560, 2), (560, 590, 3), (1080, 420, 2), (1140, 560, 2.5), (980, 580, 2)]
SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{NAVY}"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}" opacity=".85"/>' for x, y, r in STARS)}
<circle cx="760" cy="720" r="430" fill="{PINK}"/><circle cx="760" cy="720" r="395" fill="{NAVY}" opacity=".18"/>
<ellipse cx="640" cy="330" rx="470" ry="150" transform="rotate(-18 640 330)" fill="none" stroke="{PINK}" stroke-width="6" stroke-dasharray="2 18" stroke-linecap="round"/>
<ellipse cx="640" cy="330" rx="330" ry="100" transform="rotate(-18 640 330)" fill="none" stroke="{WHITE}" stroke-width="3" opacity=".5"/>
<g transform="translate(300 250) rotate(-30) scale(1.5)">
<path d="M-74 -4 Q-100 -4 -118 0 Q-100 4 -74 4 Z" fill="{WHITE}" opacity=".9"/><path d="M-74 -9 Q-96 -14 -112 -2 Q-96 8 -74 9 Z" fill="{PINK}"/>
<path d="M-72 -15 L-30 -15 L-56 -56 L-82 -56 Z" fill="{PINK}"/><path d="M-72 15 L-30 15 L-56 56 L-82 56 Z" fill="{PINK}"/>
<path d="M-76 -16 L40 -16 Q92 -16 114 0 Q92 16 40 16 L-76 16 Z" fill="{WHITE}"/>
<path d="M52 -16 L40 -16 Q92 -16 114 0 Q92 16 40 16 L52 16 Q74 8 74 0 Q74 -8 52 -16 Z" fill="none"/>
<path d="M62 -15.5 Q96 -14 114 0 Q96 14 62 15.5 Q74 0 62 -15.5 Z" fill="{PINK}"/>
<rect x="-76" y="-16" width="14" height="32" rx="3" fill="{PINK}"/>
<circle cx="14" cy="0" r="9" fill="{NAVY}"/><circle cx="14" cy="0" r="5.5" fill="{PINK}" opacity=".55"/></g>
</svg>"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": "/opt/pw-browsers/chromium"} if pathlib.Path("/opt/pw-browsers/chromium").exists() and not os.environ.get("FL_DEFAULT_BROWSER") else {}))
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.set_content(f"<!doctype html><style>html,body{{margin:0;overflow:hidden}}svg{{display:block}}</style>{SVG}")
        im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").quantize(32, dither=Image.Dither.NONE)
        im.save(OUT, optimize=True)
        b.close()


if __name__ == "__main__": main()
