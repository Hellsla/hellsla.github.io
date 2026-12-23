"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
helium blue, air iron grey, warm red, dimension and outline ink. Particles are drawn enlarged."""
import math
from figlib import (Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HOT, HOT_LIGHT, ALUMINIUM, IRON, SAND, SAND_DARK, SAND_LIGHT,
                    ICE)

GLASSY = "#eef5f9"


def balloon(f, cx, cy, s, fill):
    """A balloon whose widest point is about 80·s from the middle; returns the y of its knot."""
    P = lambda dx, dy: f"{cx + dx * s:g},{cy + dy * s:g}"
    f.path(f"M{P(0, 96)} Q{P(-84, 60)} {P(-80, -10)} Q{P(-74, -92)} {P(0, -94)} Q{P(74, -92)} {P(80, -10)} Q{P(84, 60)} {P(0, 96)} Z", fill, INK, 4)
    f.path(f"M{P(-10, 108)} L{P(0, 94)} L{P(10, 108)} Z", fill, INK, 3)
    f.path(f"M{P(-50, -30)} Q{P(-44, -66)} {P(-12, -76)}", stroke=WHITE, w=8, extra='stroke-linecap="round"')
    return cy + 108 * s


def _pair(fid, label, rows, height):
    f = Fig(fid, height, label, size=40)
    for cx, col, name, extra in ((150, COLD, "helium", rows[0]), (450, SAND_DARK, "ilma", rows[1])):
        y = balloon(f, cx, 180, 1.5, col)
        f.path(f"M{cx},{y:g} q -14,14 0,24 t 0,20", stroke=INK, w=3)
        f.tex(cx, 420, r"\text{" + name + "}", "middle", INK, 42, 240)
        for k, row in enumerate(extra):
            f.tex(cx, 482 + 60 * k, row, "middle", INK, 40, 290)
    return f


def pair():
    f = _pair("k310-pair", "Kaksi yhtä suurta palloa, toisessa heliumia ja toisessa ilmaa. Tilavuus, paine ja lämpötila ovat samat.", ((), ()), 520)
    f.tex(300, 488, r"\text{sama }V,\ p \text{ ja } T", "middle", MUTED, 42, 500)
    return f.svg()


def pair_n():
    return _pair("k310-pairn", "Heliumpallossa on 0,21 mol kaasua ja massa 0,83 g, ilmapallossa 0,21 mol ja massa 6,0 g.",
                 ((r"n = 0{,}21\,\text{mol}", r"m = 0{,}83\,\text{g}"), (r"n = 0{,}21\,\text{mol}", r"m = 6{,}0\,\text{g}")), 580).svg()


def moles():
    f = Fig("k310-moles", 660, "Kolme yhtä suurta astiaa, kussakin 1,00 mol kaasua. Massa on heliumilla 4,00 g, ilmalla 29,0 g ja hiilidioksidilla 44,0 g.", size=40)
    for top, name, col, r, M in ((10, "helium", COLD, 10, r"4{,}00"), (210, "ilma", IRON, 13, r"29{,}0"), (410, "hiilidioksidi", "#b5652f", 15, r"44{,}0")):
        f.rect(20, top, 170, 170, GLASSY, INK, 4, 10)
        for x, y in ((40, 34), (100, 28), (142, 58), (70, 82), (126, 104), (34, 126), (94, 140), (144, 142)):
            f.circle(20 + x, top + y, r, col)
        f.tex(230, top + 48, r"\text{" + name + "}", "start", INK, 44, 360)
        f.tex(230, top + 120, "M = " + M + r"\,\text{g/mol}", "start", INK, 42, 360)
    f.tex(300, 630, r"\text{kussakin }1{,}00\,\text{mol},\ \text{sama }p, T", "middle", MUTED, 38, 590)
    return f.svg()


def factors():
    f = Fig("k310-factors", 620, "Neljä sylinteriä: lähtötilassa paine p. Paine on 2p, kun hiukkasia on kaksinkertainen määrä, kun kelvinlämpötila on kaksinkertainen tai kun tilavuus puolittuu.", size=40)
    for x0, y0, level, count, fast, lab in ((60, 0, 40, 6, False, r"N,\ T,\ V:\ p"), (360, 0, 40, 12, False, r"2N:\ 2p"),
                                            (60, 310, 40, 6, True, r"2T:\ 2p"), (360, 310, 130, 6, False, r"V/2:\ 2p")):
        w, bottom = 180, y0 + 220
        f.rect(x0, y0 + level, w, 220 - level, HOT_LIGHT if fast else COLD_LIGHT)
        f.path(f"M{x0},{y0 + 10} V{bottom} H{x0 + w} V{y0 + 10}", stroke=INK, w=5)
        f.rect(x0 + 5, y0 + level - 18, w - 10, 18, ALUMINIUM, INK, 3, 3)
        rows = count // 3
        for k in range(count):
            x = x0 + 35 + (k % 3) * 55 + (8 if (k // 3) % 2 else -4)
            y = y0 + level + 28 + (k // 3) * ((220 - level - 56) / max(1, rows - 1))
            f.circle(x, y, 10, IRON)
            if fast:
                for dy in (-5, 5):
                    f.line(x - 15, y + dy, x - 27, y + dy, HOT, 3)
        f.tex(x0 + w / 2, y0 + 262, lab, "middle", INK, 44, 290)
    return f.svg()


def weigh():
    f = Fig("k310-weigh", 560, "5,00 litran lasipallo vaa'alla. Pallossa on kaasua 101 kilopascalin paineessa ja 20 asteen lämpötilassa.", size=40)
    f.tex(300, 34, r"V = 5{,}00\,\textsf{l}", "middle", INK, 42, 420)
    f.tex(300, 92, r"p = 101\,\text{kPa},\ \theta = 20\,{}^\circ\text{C}", "middle", INK, 40, 560)
    f.rect(280, 122, 40, 40, ALUMINIUM, INK, 4, 4)
    f.circle(300, 290, 135, GLASSY, INK, 4)
    for k in range(17):
        r = 110 * math.sqrt((k + 0.5) / 17); a = k * 2.399
        f.circle(300 + r * math.cos(a), 290 + r * math.sin(a), 10, COLD)
    f.rect(170, 424, 260, 16, IRON, INK, 3, 4)
    f.rect(120, 440, 360, 100, ALUMINIUM, INK, 4, 14)
    f.rect(200, 462, 200, 56, WHITE, INK, 3, 8)
    f.tex(300, 490, r"m = \,?", "middle", INK, 40, 190)
    return f.svg()


def flask_R():
    f = Fig("k310-flaskr", 520, "Sama 5,00 litran lasipallo: paine 101 000 pascalia, tilavuus 0,00500 kuutiometriä, lämpötila 293,15 kelviniä.", size=42)
    f.rect(280, 20, 40, 40, ALUMINIUM, INK, 4, 4)
    f.circle(300, 190, 138, GLASSY, INK, 4)
    for k in range(17):
        r = 112 * math.sqrt((k + 0.5) / 17); a = k * 2.399
        f.circle(300 + r * math.cos(a), 190 + r * math.sin(a), 10, IRON)
    f.tex(300, 368, r"p = 101\,000\,\text{Pa}", "middle", INK, 42, 520)
    f.tex(300, 428, r"V = 0{,}00500\,\text{m}^3", "middle", INK, 42, 520)
    f.tex(300, 488, r"T = 293{,}15\,\text{K}", "middle", INK, 42, 520)
    return f.svg()


def particles():
    f = Fig("k310-particles", 480, "Hiukkasia suljetussa astiassa, suurennettuina. Hiukkaset liikkuvat ja törmäävät seinämiin.", size=40)
    f.rect(70, 30, 460, 360, GLASSY, INK, 6, 8)
    for x, y, dx, dy in ((150, 110, -1, -0.5), (300, 90, 0.3, -1), (430, 150, 1, -0.2), (210, 220, 0.8, 0.6),
                         (360, 250, -0.7, 0.7), (130, 320, -1, 0.15), (270, 330, 0.1, 1), (450, 310, 1, 0.5)):
        n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
        f.circle(x, y, 19, IRON, INK, 2.5)
        f.arrow(x + 23 * ux, y + 23 * uy, x + 62 * ux, y + 62 * uy, COLD, 6, 18)
    for x, y in ((70, 66), (312, 30), (530, 130), (70, 330), (272, 390), (530, 352)):
        for k in (-1, 0, 1):
            inx = 1 if x == 70 else -1 if x == 530 else 0
            iny = 1 if y == 30 else -1 if y == 390 else 0
            tx, ty = -iny, inx
            f.line(x + inx * 8 + tx * 12 * k, y + iny * 8 + ty * 12 * k, x + inx * 24 + tx * 22 * k, y + iny * 24 + ty * 22 * k, HOT, 4)
    f.add('<g class="f" data-f="g1">')
    f.tex(300, 440, r"\text{törmäykset} \rightarrow \text{paine}", "middle", INK, 42, 560)
    f.add("</g>")
    return f.svg()


def _cyl(f, x0, level, count, w=200, bottom=420, top=90, fast=False):
    f.rect(x0, level, w, bottom - level, HOT_LIGHT if fast else COLD_LIGHT)
    f.path(f"M{x0},{top} V{bottom} H{x0 + w} V{top}", stroke=INK, w=5)
    f.rect(x0 + 5, level - 20, w - 10, 20, ALUMINIUM, INK, 3, 3)
    f.rect(x0 + w / 2 - 8, level - 70, 16, 50, IRON, INK, 3)
    cols = 3
    rows = math.ceil(count / cols)
    for k in range(count):
        col, row = k % cols, k // cols
        x = x0 + 40 + col * (w - 80) / 2 + (8 if row % 2 else -8)
        y = level + 34 + row * ((bottom - level - 68) / max(1, rows - 1))
        f.circle(x, y, 13, IRON)
        if fast:
            for dy in (-6, 6):
                f.line(x - 18, y + dy, x - 32, y + dy, HOT, 3)


def cyl_base():
    f = Fig("k310-cylbase", 580, "Männällä suljettu kaasusylinteri: hiukkasmäärä N, kelvinlämpötila T, tilavuus V ja paine p.", size=44)
    _cyl(f, 180, 210, 9, 240)
    f.tex(300, 470, r"N,\ T,\ V", "middle", INK, 46, 360)
    f.tex(300, 520, r"\text{paine } p", "middle", INK, 46, 360)
    return f.svg()


def cyl_pair():
    f = Fig("k310-cylpair", 580, "Sama kaasumäärä ennen ja jälkeen: kelvinlämpötila ja tilavuus kaksinkertaistuvat. Painetta kysytään.", size=42)
    _cyl(f, 60, 300, 6, 200)
    _cyl(f, 340, 180, 6, 200, fast=True)
    for cx, lab, p in ((160, r"T,\ V", "p"), (440, r"2T,\ 2V", "?")):
        f.tex(cx, 468, lab, "middle", INK, 44, 260)
        f.tex(cx, 518, r"\text{paine }" + p, "middle", INK, 44, 260)
    f.arrow(275, 300, 325, 300, INK, 7, 22)
    return f.svg()


def _party(fid, known):
    f = Fig(fid, 540, "Heliumilla täytetty juhlapallo: tilavuus 5,0 litraa, paine 101 kilopascalia ja lämpötila 20 celsiusastetta.", size=42)
    y = balloon(f, 300, 180, 1.65, COLD)
    f.path(f"M300,{y:g} q -14,14 0,24 t 0,20", stroke=INK, w=3)
    if known:
        f.tex(300, 430, r"V = 5{,}0\,\textsf{l},\ \theta = 20\,{}^\circ\text{C}", "middle", INK, 42, 580)
        f.tex(300, 490, r"p = 101\,\text{kPa}", "middle", INK, 42, 420)
    return f.svg()


def party():
    return _party("k310-party", True)


def party_solved():
    return _party("k310-party2", True)


def thermo():
    f = Fig("k310-thermo", 540, "Lämpömittari, jossa on rinnakkain celsius- ja kelvinasteikko: 0 astetta on 273,15 kelviniä ja 20 astetta 293,15 kelviniä.", size=40)
    f.rect(278, 40, 44, 400, WHITE, INK, 4, 22)
    f.circle(300, 460, 48, HOT, INK, 4)
    f.rect(290, 260, 20, 170, HOT)
    f.tex(150, 30, r"{}^\circ\text{C}", "middle", INK, 44, 200)
    f.tex(450, 30, r"\text{K}", "middle", INK, 44, 200)
    for y, c, k in ((100, "100", "373{,}15"), (260, "20", "293{,}15"), (300, "0", "273{,}15")):
        f.line(250, y, 350, y, INK, 4)
        f.tex(150, y, c, "middle", INK, 42, 180)
        f.tex(460, y, k, "middle", INK, 42, 200)
    return f.svg()


def title():
    f = Fig("k310-title", 600, "Heliumpallo nousee ylös, samankokoinen ilmapallo lepää lattialla.", size=40)
    f.rect(0, 0, 600, 600, "#f6f1e3", None, 0, 24)
    f.rect(0, 510, 600, 90, SAND_LIGHT, None, 0, 0)
    f.line(0, 510, 600, 510, INK, 4)
    y = balloon(f, 185, 175, 1.5, COLD)
    f.path(f"M185,{y:g} C160,390 215,420 182,465", stroke=INK, w=3.5)
    balloon(f, 418, 348, 1.5, SAND_DARK)
    f.path("M418,510 C460,540 510,520 560,545", stroke=INK, w=3.5)
    return f.svg()


FIGURES = {"title": title, "pair": pair, "pair-n": pair_n, "moles": moles, "factors": factors, "weigh": weigh, "flask-r": flask_R, "particles": particles, "cyl-base": cyl_base,
           "cyl-pair": cyl_pair, "party": party, "party-2": party_solved, "thermo": thermo}
