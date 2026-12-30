"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import math
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER, COLD

def mass():
    return _mass("kal25-m", r"E = ?")


def mass_end():
    return _mass("kal25-m2", r"E = 90\,\text{MJ}", "a")


def _mass(fid, result, key=None):
    f = Fig(fid, 420, "Kaavakuva: takassa poltetaan 6,0 kg ilmakuivaa polttopuuta, jonka lämpöarvo on 15 MJ/kg.", size=34)
    for x, y in ((90, 260), (170, 260), (250, 260), (130, 192), (210, 192)):
        f.circle(x, y, 38, COPPER, INK, 3)
        f.circle(x, y, 24, "#e8c890", INK, 2)
        f.circle(x, y, 10, "none", INK, 1.5)
    f.tex(400, 130, r"m = 6{,}0\,\text{kg}", "start", INK, 34, 200)
    f.tex(400, 210, r"H = 15\,\tfrac{\text{MJ}}{\text{kg}}", "start", INK, 34, 200)
    if key: f.add(f'<g class="f" data-f="{key}">')
    f.tex(360, 310, result, "start", HOT, 38, 240)
    if key: f.add("</g>")
    return f.svg()


def wood():
    """A dry and a wet log of a kilogram each, and under each the share of wood and water (no numbers)."""
    f = Fig("kal25-w", 340, "Kaavakuva: kaksi 1 kg:n halkoa, kuiva ja märkä. Kummankin alla palkki näyttää puun ja veden osuuden: märässä halossa on paljon enemmän vettä.", width=620, size=32)
    for x0, name, water, wet in ((0, "kuiva halko, 1 kg", 0.16, False), (320, "märkä halko, 1 kg", 0.45, True)):
        f.rect(x0 + 20, 60, 220, 110, "#8a5f22" if wet else COPPER, INK, 4, 14)
        for y, n in ((84, 120), (114, 160), (146, 100)): f.line(x0 + 40, y, x0 + 40 + n, y, INK, 1.5)
        for rx, ry, fill in ((34, 55, "#f0d9b0"), (22, 36, "none"), (10, 17, "none")):
            f.add(f'<ellipse cx="{x0 + 240}" cy="115" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="3"/>')
        if wet:
            for a, b in ((60, 96), (120, 122), (180, 88), (95, 184), (170, 188)):
                f.path(f"M{x0 + a},{b}q12,18 0,25q-12,-7 0,-25z", COLD, "#ffffff", 2)
        bw = 260 * (1 - water)
        f.rect(x0 + 14, 250, bw, 44, "#e0b377", INK, 2)
        f.rect(x0 + 14 + bw, 250, 260 - bw, 44, "#a5d0f5", INK, 2)
        f.tex(x0 + 144, 30, rf"\text{{{name}}}", "middle", INK, 30, 300)
        f.tex(x0 + 14 + bw / 2, 272, r"\text{puu}", "middle", INK, 30, 110)
        f.tex(x0 + 14 + bw + (260 - bw) / 2, 272 if water > 0.3 else 322, r"\text{vesi}", "middle", INK, 30, 110)
    return f.svg()


def chocolate():
    f = Fig("kal25-c", 420, "Kaavakuva: 150 g maitosuklaata, energiasisältö 22 MJ/kg; kuinka suuri puun massa vastaa sitä.", size=34)
    f.rect(60, 120, 250, 150, COPPER, INK, 4, 10)
    for k in range(1, 4): f.line(60 + 62 * k, 120, 60 + 62 * k, 270, INK, 2)
    f.line(60, 195, 310, 195, INK, 2)
    f.tex(400, 140, r"m_1 = 150\,\text{g}", "start", INK, 34, 200)
    f.tex(400, 220, r"e = 22\,\tfrac{\text{MJ}}{\text{kg}}", "start", INK, 34, 200)
    return f.svg()


def label():
    f = Fig("kal25-l", 360, "Ravintoarvomerkintä: 2200 kJ sadassa grammassa on 22 MJ/kg.", size=34)
    f.rect(100, 20, 400, 150, "#fffdf8", INK, 4, 12)
    f.tex(300, 75, r"2200\,\text{kJ}", "middle", INK, 40, 380)
    f.tex(300, 135, r"\text{100 g kohti}", "middle", INK, 36, 380)
    f.block_arrow(300, 190, 300, 250, HEAT_LIGHT, shaft=28, head=60, headlen=28)
    f.tex(300, 315, r"e = 22\,\tfrac{\text{MJ}}{\text{kg}}", "middle", HOT, 44, 340)
    return f.svg()


def _vbars(fid, label, rows, top):
    f = Fig(fid, 600, label, size=42)
    base = 480
    for i, (name, val, text, color) in enumerate(rows):
        x = 90 + i * 260
        h = 360 * val / top
        f.rect(x, base - h, 160, h, color, INK, 3)
        f.tex(x + 80, base - h - 35, text, "middle", INK, 42, 250)
        f.tex(x + 80, base + 55, rf"\text{{{name}}}", "middle", INK, 40, 260)
    f.line(40, base, 560, base, INK, 4)
    return f.svg()


def _hbars(fid, label, rows, top, width=600):
    f = Fig(fid, 640, label, size=36, width=width)
    step = 600 / len(rows)
    for i, (name, val, text) in enumerate(rows):
        y = 25 + step * i
        w = max(330 * val / top, 4)
        f.tex(20, y + 14, rf"\text{{{name}}}", "start", INK, 36, 460)
        f.rect(20, y + 40, w, 40, HEAT_LIGHT, INK, 2.5)
        f.tex(36 + w, y + 60, text, "start", INK, 36, 200)
    return f.svg()


def _smoke(f, x, y, s=1.0, color="#adb5bd"):
    for dx, dy, r in ((0, 0, 34), (38, -28, 44), (90, -40, 52), (140, -20, 40)):
        f.circle(x + dx * s, y + dy * s, r * s, color, None, 0)


def _windmill(f, x, y, s=1.0):
    f.line(x, y, x, y + 190 * s, INK, 10 * s)
    for a in (-90, 30, 150):
        f.line(x, y, x + 100 * s * math.cos(math.radians(a)), y + 100 * s * math.sin(math.radians(a)), INK, 12 * s, cap="round")
    f.circle(x, y, 14 * s, HEAT_LIGHT, INK, 3)


def fuels():
    return _vbars("kal25-fuels", "Pylväät: bensiinin lämpöarvo noin 43 MJ/kg ja ilmakuivan puun noin 15 MJ/kg.",
                  (("bensiini", 43, r"43\,\text{MJ/kg}", COPPER), ("puu", 15, r"15\,\text{MJ/kg}", HEAT_LIGHT)), 43)


def boiler():
    f = Fig("kal25-boiler", 600, "Kaavakuva: takassa poltettavan puun energiasta osa lämmittää huonetta ja osa menee savun mukana hukkaan.", size=42)
    f.rect(150, 230, 300, 270, "#ced4da", INK, 6)
    f.rect(195, 320, 210, 150, "#495057", INK, 4)
    for x, h in ((240, 90), (300, 120), (360, 80)):
        f.path(f"M{x - 30},460 Q{x - 36},{460 - h * 0.5} {x},{460 - h} Q{x + 36},{460 - h * 0.5} {x + 30},460 Z", HOT, None, 0)
    f.rect(260, 110, 80, 120, "#ced4da", INK, 6)
    _smoke(f, 245, 80, 0.7)
    f.block_arrow(455, 400, 575, 400, HEAT_LIGHT, shaft=50, head=110, headlen=50)
    f.tex(525, 500, r"\text{hyöty}", "middle", INK, 42, 180)
    f.tex(485, 90, r"\text{hukka}", "middle", HOT, 42, 180)
    f.tex(300, 560, r"\text{takka}", "middle", INK, 42, 200)
    return f.svg()


FIGURES = {"wood": wood, "fuels": fuels, "boiler": boiler, "label": label, "mass-end": mass_end, "mass": mass, "chocolate": chocolate}
