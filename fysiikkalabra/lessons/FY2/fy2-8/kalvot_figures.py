"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import math
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER, COLD

DARK, LIGHT = "#495057", "#ffc078"


def _bars(fid, label, rows, top, result=None):
    f = Fig(fid, 420, label, size=34)
    for i, (name, value, color, text) in enumerate(rows):
        y = 60 + 130 * i
        f.tex(40, y, rf"\text{{{name}}}", "start", INK, 34, 320)
        f.rect(40, y + 30, 400 * value / top, 52, color, INK, 2)
        f.tex(52 + 400 * value / top, y + 68, text, "start", INK, 34, 180)
    if result:
        f.tex(300, 370, result, "middle", HOT, 38, 560)
    return f.svg()


def _stepped(key, svg):
    """The whole drawing appears with one step of the slide: its bars and labels are all the result."""
    start = svg.index(">", svg.index("<svg")) + 1
    end = svg.rindex("</svg>")
    return f'{svg[:start]}<g class="f" data-f="{key}">{svg[start:end]}</g>{svg[end:]}'


def family():
    return _bars("kal28-f", "Kaavakuva: perheen 4800 kWh sähköä maakaasulla, päästökerroin 490 g/kWh.",
                 [("maakaasu", 490, DARK, r"490\,\tfrac{\text{g}}{\text{kWh}}")], 490, r"E = 4800\,\text{kWh}, \ m = ?")


def family_end():
    return _stepped("a", _bars("kal28-f2", "Pylväskaavio: maakaasulla 2,4 t ja tuulivoimalla 58 kg samasta sähköstä.",
                 [("maakaasu", 2352, DARK, r"2{,}4\,\text{t}"), ("tuulivoima", 58, LIGHT, r"58\,\text{kg}")], 2352))


def hall():
    return _bars("kal28-h", "Pylväskaavio: biomassan päästökerroin 230 g/kWh ja vesivoiman 24 g/kWh samassa mittakaavassa.",
                 [("biomassa", 230, DARK, r"230\,\tfrac{\text{g}}{\text{kWh}}"), ("vesivoima", 24, LIGHT, r"24\,\tfrac{\text{g}}{\text{kWh}}")], 230, r"E = 25\,\text{MWh}")


def hall_end():
    return _stepped("a", _bars("kal28-h2", "Pylväskaavio: 25 MWh sähköä biomassalla 5,8 t ja vesivoimalla 0,60 t.",
                 [("biomassa", 5.75, DARK, r"5{,}8\,\text{t}"), ("vesivoima", 0.6, LIGHT, r"0{,}60\,\text{t}")], 5.75, r"\text{erotus } 5{,}2\,\text{t}"))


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


def nogreen():
    f = Fig("kal28-nogreen", 600, "Kaavakuva: Auringon säteilyä osuu Maahan, jolta puuttuvat kasvihuonekaasut.", size=44)
    f.circle(110, 110, 70, HEAT_LIGHT, HOT, 5)
    for dx in (0, 70, 140): f.block_arrow(200 + dx, 130 + dx * 0.3, 260 + dx, 300 + dx * 0.3, HEAT_LIGHT, shaft=16, head=44, headlen=34)
    f.path("M20,500 Q300,330 580,500 V580 H20 Z", "#a5d8ff", INK, 5)
    f.tex(420, 90, r"\text{ei kasvihuonekaasuja}", "middle", INK, 40, 340)
    f.tex(300, 540, r"\text{Maa}", "middle", INK, 44, 200)
    return f.svg()


def burning():
    f = Fig("kal28-burn", 620, "Kaavakuva: maan alta nostettua hiiltä poltetaan, ja savupiipusta nousee hiilidioksidia.", size=44)
    f.rect(20, 470, 560, 130, "#c9a86a", INK, 4)
    f.rect(60, 525, 300, 50, "#343a40", None, 0)
    f.rect(230, 340, 210, 130, "#ced4da", INK, 5)
    f.rect(370, 200, 50, 140, "#ced4da", INK, 5)
    _smoke(f, 340, 150, 1.0)
    f.arrow(130, 520, 130, 400, INK, 8, 30)
    f.arrow(130, 400, 220, 400, INK, 8, 30)
    f.tex(150, 120, r"\text{CO}_2", "middle", INK, 60, 220)
    f.tex(470, 550, r"\text{hiili}", "middle", INK, 44, 150)
    return f.svg()


def lifecycle():
    return _vbars("kal28-life", "Pylväät: elinkaaripäästöt tuulivoima 12 g/kWh ja kivihiili 820 g/kWh.",
                  (("tuulivoima", 12, r"12\,\text{g/kWh}", HEAT_LIGHT), ("kivihiili", 820, r"820\,\text{g/kWh}", "#495057")), 820)


def mass_eq():
    f = Fig("kal28-mass", 600, "Kaavakuva: päästökerroin e kertaa sähköenergia E antaa päästön massan m.", size=44)
    f.rect(60, 90, 190, 190, HEAT_LIGHT, INK, 5, 12)
    f.tex(155, 185, r"E", "middle", INK, 70, 120)
    f.tex(155, 330, r"\text{kWh}", "middle", INK, 46, 180)
    f.tex(295, 185, r"\cdot\, e", "middle", INK, 60, 100)
    f.tex(365, 185, r"=", "middle", INK, 60, 60)
    _smoke(f, 430, 200, 0.85)
    f.tex(495, 185, r"m", "middle", INK, 70, 100)
    f.tex(470, 330, r"\text{g CO}_2\text{-ekv.}", "middle", INK, 46, 250)
    f.tex(300, 440, r"e\text{: g/kWh}", "middle", INK, 48, 360)
    return f.svg()


def choices():
    f = Fig("kal28-choices", 640, "Kuvakkeet: aurinkovoima, tuulivoima, vesivoima ja ydinvoima.", size=40)
    f.path("M70,230 L120,110 H270 L220,230 Z", COLD, INK, 5)
    f.line(145, 110, 95, 230, "#fffdf8", 3); f.line(95, 170, 245, 170, "#fffdf8", 3)
    f.line(170, 230, 170, 260, INK, 9)
    _windmill(f, 450, 120, 0.8)
    f.path("M60,380 L120,380 L190,530 H60 Z", "#adb5bd", INK, 5)
    f.rect(160, 500, 100, 30, COLD, INK, 3)
    f.rect(15, 395, 45, 135, COLD, INK, 3)
    f.path("M400,530 V450 A50,60 0 0 1 500,450 V530 Z", "#ced4da", INK, 5)
    for x, y, t in ((165, 310, "aurinko"), (450, 310, "tuuli"), (155, 590, "vesi"), (450, 590, "ydin")):
        f.tex(x, y, rf"\text{{{t}}}", "middle", INK, 40, 260)
    return f.svg()


def greenhouse():
    f = Fig("kal28-gh", 640, "Kaavakuva: Auringon säteily pääsee ilmakehän läpi maanpintaan. Maanpinta lähettää lämpösäteilyä, josta kasvihuonekaasut säteilevät osan takaisin ja osa pääsee avaruuteen.", size=38)
    f.circle(80, 80, 55, HEAT_LIGHT, HOT, 5)
    f.rect(20, 220, 560, 90, "#e7f5ff", INK, 3, 14)
    f.tex(390, 265, r"\text{kasvihuonekaasut}", "middle", INK, 38, 350)
    f.rect(20, 530, 560, 80, "#c9a86a", INK, 4, 10)
    f.tex(300, 570, r"\text{maanpinta}", "middle", INK, 40, 260)
    f.block_arrow(75, 150, 110, 520, HEAT_LIGHT, shaft=24, head=58, headlen=40)
    f.block_arrow(290, 520, 290, 325, HOT, shaft=30, head=66, headlen=40)
    f.block_arrow(405, 325, 405, 520, HOT, shaft=22, head=54, headlen=36)
    f.block_arrow(360, 215, 360, 80, HOT, shaft=14, head=40, headlen=30)
    f.tex(410, 120, r"\text{avaruuteen}", "start", INK, 36, 190)
    f.tex(200, 420, r"\text{lämpö-}", "middle", INK, 32, 120)
    f.tex(200, 460, r"\text{säteily}", "middle", INK, 32, 120)
    f.tex(445, 440, r"\text{takaisin}", "start", INK, 36, 150)
    return f.svg()


FIGURES = {"greenhouse": greenhouse, "nogreen": nogreen, "burning": burning, "lifecycle": lifecycle, "mass-eq": mass_eq, "choices": choices, "family": family, "family-end": family_end, "hall": hall, "hall-end": hall_end}
