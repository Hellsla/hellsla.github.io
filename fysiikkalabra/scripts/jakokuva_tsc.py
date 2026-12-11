#!/usr/bin/env python3
"""Writes the course share image (Open Graph, 1200x630 px) of Transatlantic Space Camp into assets/shared/brand/tsc-jakokuva.png
(work queue 75.S1; teacher 2026-12-10, B 364 and B 366). Drawn here as plain SVG and rendered with Pillow-free Chromium: navy #012169 sky,
pink #FCA5C7 orbits and a planet arc, a few stars, a rocket; no people, no text, no names, no logos, no contact details.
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
import math
_t = math.radians(212); _a = math.radians(-18); _x, _y = 470 * math.cos(_t), 150 * math.sin(_t)
RX, RY = 640 + _x * math.cos(_a) - _y * math.sin(_a), 330 + _x * math.sin(_a) + _y * math.cos(_a)   # the spacecraft sits on the dotted orbit, nose along its tangent
_dx, _dy = -470 * math.sin(_t), 150 * math.cos(_t)
RA = math.degrees(math.atan2(_dx * math.sin(_a) + _dy * math.cos(_a), _dx * math.cos(_a) - _dy * math.sin(_a)))
if abs(RA) > 90: RA += 180   # nose forward on the way round, never upside-down
SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{NAVY}"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}" opacity=".85"/>' for x, y, r in STARS)}
<circle cx="760" cy="720" r="430" fill="{PINK}"/><circle cx="760" cy="720" r="395" fill="{NAVY}" opacity=".35"/>
<ellipse cx="640" cy="330" rx="470" ry="150" transform="rotate(-18 640 330)" fill="none" stroke="{PINK}" stroke-width="6" stroke-dasharray="2 18" stroke-linecap="round"/>
<g transform="translate({RX} {RY}) rotate({RA}) scale(1.1)">
<path d="M-70 -9 Q-120 -20 -168 0 Q-120 20 -70 9 Z" fill="{PINK}"/><path d="M-70 -5 Q-100 -10 -130 0 Q-100 10 -70 5 Z" fill="{WHITE}"/>
<path d="M-62 -15 L-22 -15 L-52 -50 L-80 -50 Z" fill="{PINK}"/><path d="M-62 15 L-22 15 L-52 50 L-80 50 Z" fill="{PINK}"/>
<path d="M-70 -16 L40 -16 Q92 -16 114 0 Q92 16 40 16 L-70 16 Z" fill="{WHITE}"/>
<path d="M60 -15.6 Q96 -14 114 0 Q96 14 60 15.6 Q74 0 60 -15.6 Z" fill="{PINK}"/>
<circle cx="10" cy="0" r="10" fill="{PINK}"/><circle cx="10" cy="0" r="6.5" fill="{NAVY}"/></g>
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
