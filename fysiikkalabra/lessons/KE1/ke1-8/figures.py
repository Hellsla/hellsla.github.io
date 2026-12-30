"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-8` writes them into lesson.md.
Particle figures are models and say so. Solutions of sugar and salt are colourless: the water stays blue-tinted as water and
the dissolved particles are dots; only the food-colouring series is tinted."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT, HEAT_LIGHT, HOT, COLD, GOOD, ALUMINIUM, METAL_EDGE, IRON, PAPER)
import herolib as H

SOLUTE = GRAIN          # dissolved sugar, as a particle


def beaker(f, x, ytop, w, h, level, dots=0, seed=1, r=5, liquid=WATER_LIGHT, op=None, spoon=False):
    """A glass: x = left edge, ytop = rim, level = liquid height as a fraction of h; `dots` dissolved particles on a
    jittered grid inside the liquid."""
    b = ytop + h
    wall = f"M{x},{ytop} V{b - 12} Q{x},{b} {x + 12},{b} H{x + w - 12} Q{x + w},{b} {x + w},{b - 12} V{ytop}"
    f.path(wall + " Z", GLASS)
    ly = b - h * level
    f.path(f"M{x + 2},{ly} H{x + w - 2} V{b - 12} Q{x + w - 2},{b - 2} {x + w - 12},{b - 2} H{x + 12} Q{x + 2},{b - 2} {x + 2},{b - 12} Z",
           liquid, extra=f'fill-opacity="{op}"' if op is not None else "")
    f.line(x + 2, ly, x + w - 2, ly, WATER, 2)
    if dots:
        cols = max(1, round(math.sqrt(dots * (w - 20) / (b - ly - 14))))
        rows = math.ceil(dots / cols)
        dx, dy = (w - 20) / cols, (b - ly - 18) / rows
        for k in range(dots):
            row, col = divmod(k, cols)
            cx = x + 10 + dx * (col + 0.5) + (H.rnd(k, seed) - 0.5) * max(0, dx - 2 * r - 2)
            cy = ly + 8 + dy * (row + 0.5) + (H.rnd(k + 50, seed) - 0.5) * max(0, dy - 2 * r - 2)
            f.circle(cx, cy, r, SOLUTE, INK, 1.5)
    f.path(wall, stroke=INK, w=3.5)
    f.path(f"M{x + 10},{ytop + 14} V{b - 24}", stroke=WHITE, w=5, extra='stroke-opacity="0.8" stroke-linecap="round"')


def scale_body(f, cx, top, w, h, reading=None, size=24):
    """A kitchen scale: a flat weighing pan on a body with a display; `top` is the pan's upper edge."""
    f.rect(cx - w / 2, top, w, h * 0.14, ALUMINIUM, INK, 2.5, 6)
    f.rect(cx - w * 0.16, top + h * 0.14, w * 0.32, h * 0.12, METAL_EDGE, INK, 2)
    f.path(f"M{cx - w * 0.42},{top + h * 0.26} H{cx + w * 0.42} L{cx + w * 0.47},{top + h} H{cx - w * 0.47} Z", ALUMINIUM, INK, 2.5)
    f.rect(cx - w * 0.2, top + h * 0.4, w * 0.4, h * 0.42, GLASS, INK, 2, 5)
    if reading:
        f.tex(cx, top + h * 0.61, reading, "middle", size=size, w=w * 0.4)


def flask_body(bottom, r, hw):
    """The left side of the flask's body from the foot of the neck to the flat base, as (half width, y) points."""
    jy = bottom - 1.75 * r
    def bez(a, b, c, d, t):
        return tuple((1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t ** 3 * d[i] for i in (0, 1))
    pts = [bez((hw, jy), (hw, jy + 0.35 * r), (r, bottom - r), (r, bottom - 0.5 * r), k / 16) for k in range(17)]
    return pts + [bez((r, bottom - 0.5 * r), (r, bottom - 0.2 * r), (0.85 * r, bottom), (0.65 * r, bottom), k / 12) for k in range(1, 13)]


def flask(f, cx, bottom, r, fill=WATER_LIGHT, level=None, mark=True, op=None):
    """A volumetric flask: a long narrow neck with the mark, a pear-shaped body of half width r and a flat base.
    level: 'mark' (to the mark), a fraction of the body height, or None (empty)."""
    jy = bottom - 1.75 * r
    hw = max(16, r * 0.34) / 2
    ntop = jy - r * 1.5
    right = (f"C{cx + 0.85 * r},{bottom} {cx + r},{bottom - 0.2 * r} {cx + r},{bottom - 0.5 * r} "
             f"C{cx + r},{bottom - r} {cx + hw},{jy + 0.35 * r} {cx + hw},{jy}")
    outline = (f"M{cx - hw},{ntop} V{jy} C{cx - hw},{jy + 0.35 * r} {cx - r},{bottom - r} {cx - r},{bottom - 0.5 * r} "
               f"C{cx - r},{bottom - 0.2 * r} {cx - 0.85 * r},{bottom} {cx - 0.65 * r},{bottom} H{cx + 0.65 * r} {right} V{ntop}")
    f.path(outline + " Z", GLASS)
    mark_y = ntop + (jy - ntop) * 0.45
    if level:
        yl = mark_y if level == "mark" else bottom - 1.75 * r * level
        side = [(w, y) for w, y in flask_body(bottom, r, hw) if y > yl]
        if level == "mark":
            side = [(hw, yl)] + side
        else:
            side = [(side[0][0], yl)] + side
        pts = [(cx - w, y) for w, y in side] + [(cx + w, y) for w, y in reversed(side)]
        f.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z", fill, extra=f'fill-opacity="{op}"' if op is not None else "")
        f.line(pts[0][0], yl, pts[-1][0], yl, WATER, 2)
    f.path(outline, stroke=INK, w=3, extra='stroke-linejoin="round"')
    f.line(cx - hw - 3, ntop, cx + hw + 3, ntop, INK, 3.5)
    if mark: f.line(cx - hw - 8, mark_y, cx + hw + 8, mark_y, HOT, 3)
    return mark_y


def sugar_heap(f, cx, base, half, height):
    f.path(f"M{cx - half},{base} Q{cx - half * 0.5},{base - height} {cx},{base - height} Q{cx + half * 0.5},{base - height} {cx + half},{base} Z", WHITE, INK, 2.5)
    for k in range(14):
        x = cx + (H.rnd(k, 4) - 0.5) * half * 1.1
        y = base - 4 - H.rnd(k + 40, 4) * (height - 12) * (1 - abs(x - cx) / half * 0.6)
        f.rect(x - 2.5, y - 2.5, 5, 5, WHITE, METAL_EDGE, 1)


def hero():
    f = Fig("ke18-hero", 600, "Kuvitus: puisella pöydällä on kaksi lasia sokerivettä ja sokerikasa. Kummastakin lasista on "
            "suurennus, jossa sokerin hiukkasia on vedessä eri tiheydessä. Suurennokset eivät ole mittakaavassa.", width=1200, hero=True)
    f.rect(0, 0, 1200, 600, PAPER)
    f.rect(60, 510, 1080, 34, SAND, INK, 2.5, 8)
    beaker(f, 300, 280, 150, 230, 0.72)
    beaker(f, 750, 280, 150, 230, 0.72)
    sugar_heap(f, 600, 510, 90, 70)
    f.circle(410, 420, 14, "none", INK, 3); f.circle(790, 420, 14, "none", INK, 3)
    for cx, x0, n, seed in ((190, 410, 6, 3), (1010, 790, 18, 5)):
        f.line(x0, 408, cx + (60 if cx < x0 else -60), 190, INK, 2.5, "8 8")
        f.circle(cx, 150, 135, GLASS, INK, 5)
        f.circle(cx, 150, 127, WATER_LIGHT)
        cols = 3 if n < 10 else 5
        step = 66 if n < 10 else 42
        rows = math.ceil(n / cols)
        for k in range(n):
            row, col = divmod(k, cols)
            x = cx + step * (col - (cols - 1) / 2) + (H.rnd(k, seed) - 0.5) * 16 * (1 if n < 10 else 0.6)
            y = 150 + step * (row - (rows - 1) / 2) + (H.rnd(k + 9, seed) - 0.5) * 16 * (1 if n < 10 else 0.6)
            f.circle(x, y, 13, SOLUTE, INK, 2)
    return f.svg()


def liuos_osat():
    f = Fig("ke18-osat", 340, "Vesilasi ja sokerikasa yhdistyvät liuokseksi: vesi on liuotin, sokeri liuennut aine ja "
            "sokerivesi liuos. Liuoksessa sokerin hiukkaset ovat tasaisesti veden seassa. Malli, ei mittakaavassa.")
    beaker(f, 40, 90, 110, 150, 0.65)
    sugar_heap(f, 260, 240, 56, 52)
    beaker(f, 440, 90, 120, 150, 0.72, dots=14, seed=2, r=6)
    f.tex(185, 180, r"+", "middle", size=44, w=50)
    f.arrow(335, 180, 410, 180, INK, 4, 18)
    for x, a, b, w in ((80, r"\text{vesi}", r"\text{liuotin}", 130), (265, r"\text{sokeri}", r"\text{liuennut aine}", 190),
                       (500, r"\text{sokerivesi}", r"\text{liuos}", 170)):
        f.tex(x, 274, a, "middle", w=w); f.tex(x, 308, b, "middle", MUTED, w=w)
    f.tex(300, 40, r"\text{malli, ei mittakaavassa}", "middle", MUTED, w=360)
    return f.svg()


def naytteet():
    f = Fig("ke18-naytteet", 340, "Suuresta astiasta otetaan pieni näyte. Isossa astiassa on enemmän sokerin hiukkasia, mutta "
            "hiukkasten tiheys on sama kuin pienessä näytteessä. Malli, ei mittakaavassa.")
    beaker(f, 40, 40, 250, 220, 0.8, dots=40, seed=7, r=6)
    beaker(f, 400, 130, 125, 130, 0.68, dots=10, seed=11, r=6)
    f.arrow(310, 120, 385, 160, INK, 4, 18)
    f.tex(165, 292, r"\text{koko liuos}", "middle", w=220)
    f.tex(462, 292, r"\text{näyte}", "middle", w=160)
    f.tex(300, 324, r"\text{sama pitoisuus, eri määrä}", "middle", w=420)
    return f.svg()


def ympyra():
    f = Fig("ke18-ympyra", 330, "Ympyräkaavio liuoksen massasta: 100 g liuosta, josta 5,0 g eli 5,0 prosenttia on sokeria ja "
            "95,0 g eli 95,0 prosenttia vettä. Lohkojen koot ovat mittakaavassa.")
    cx, cy, r = 170, 165, 130
    a = math.radians(18)                         # 5,0 % of 360 degrees
    f.circle(cx, cy, r, WATER_LIGHT, INK, 3)
    f.path(f"M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 0 1 {cx + r * math.sin(a):.1f},{cy - r * math.cos(a):.1f} Z", SOLUTE, INK, 3)
    f.rect(345, 50, 28, 28, SOLUTE, INK, 2.5)
    f.tex(385, 64, r"\text{sokeri } 5{,}0\,\text{g}", w=210)
    f.tex(385, 100, r"5{,}0\,\%", w=120)
    f.rect(345, 150, 28, 28, WATER_LIGHT, INK, 2.5)
    f.tex(385, 164, r"\text{vesi } 95{,}0\,\text{g}", w=210)
    f.tex(385, 200, r"95{,}0\,\%", w=120)
    f.line(345, 240, 590, 240, INK, 2)
    f.tex(345, 270, r"\text{liuos } 100{,}0\,\text{g}", w=240)
    return f.svg()


def vaaka():
    f = Fig("ke18-vaaka", 330, "Keittiövaa'alla on lasi, jossa on liuosta. Vaa'an näytöllä lukee 180 g: vaaka näyttää vain "
            "grammoja, ei prosentteja. Astian massa on vähennetty.")
    beaker(f, 235, 40, 130, 135, 0.7)
    scale_body(f, 300, 176, 330, 140, r"180\,\text{g}", size=34)
    f.tex(480, 60, r"\text{astian massa}", "middle", MUTED, w=220)
    f.tex(480, 92, r"\text{vähennetty}", "middle", MUTED, w=220)
    return f.svg()


def mittapullo():
    f = Fig("ke18-pullo", 440, "Liuoksen valmistaminen mittapullossa kolmessa vaiheessa: 1) punnittu aine pulloon, 2) lisätään "
            "vähän vettä ja liuotetaan aine, 3) lisätään vettä, kunnes liuoksen pinta on kaulan viivalla. Tilavuus on silloin "
            "liuoksen tilavuus. Kaaviokuva.")
    for x in (200, 400): f.line(x, 20, x, 400, RULE, 2, "6 6")
    bottom = 330
    flask(f, 100, bottom, 66)
    for k in range(12):
        f.rect(84 + 30 * H.rnd(k, 8), bottom - 26 + 18 * H.rnd(k + 6, 8), 8, 8, WHITE, METAL_EDGE, 1.2)
    flask(f, 300, bottom, 66, level=0.34)
    flask(f, 500, bottom, 66, level="mark")
    for cx, k in ((100, "1"), (300, "2"), (500, "3")):
        f.circle(cx - 62, 56, 22, WHITE, INK, 2.5)
        f.tex(cx - 62, 56, k, "middle", w=40)
    f.tex(100, 362, r"\text{aine pulloon}", "middle", w=190)
    f.tex(300, 362, r"\text{vettä vähän,}", "middle", w=190)
    f.tex(300, 394, r"\text{liuota}", "middle", w=190)
    f.tex(500, 362, r"\text{vettä viivaan}", "middle", w=190)
    f.tex(500, 394, r"\text{asti}", "middle", w=190)
    f.tex(300, 426, r"\text{viiva = liuoksen tilavuus}", "middle", HOT, w=420)
    return f.svg()


def muunto():
    f = Fig("ke18-muunto", 340, "Muuntokartta: massa m jaetaan moolimassalla M, jolloin saadaan ainemäärä n. Ainemäärä jaetaan "
            "liuoksen tilavuudella V, jolloin saadaan konsentraatio c. Takaisin päin kerrotaan.")
    for x, a, b in ((90, "m", r"\text{massa (g)}"), (300, "n", r"\text{ainemäärä (mol)}"), (510, "c", r"\text{konsentraatio}")):
        f.circle(x, 150, 58, SAND_LIGHT if x == 300 else GLASS, INK, 3)
        f.tex(x, 150, a, "middle", size=44, w=60)
        f.tex(x, 40, b, "middle", w=170 if x != 300 else 190)
    for x1, x2 in ((160, 232), (368, 440)):
        f.arrow(x1, 118, x2, 118, INK, 3, 15)
        f.arrow(x2, 182, x1, 182, INK, 3, 15)
    f.tex(196, 92, r": M", "middle", size=30, w=100)
    f.tex(404, 92, r": V", "middle", size=30, w=100)
    f.tex(196, 214, r"\cdot\, M", "middle", size=30, w=100)
    f.tex(404, 214, r"\cdot\, V", "middle", size=30, w=100)
    f.tex(300, 280, r"M\text{ = moolimassa, }V\text{ = liuoksen tilavuus}", "middle", MUTED, size=24, w=580)
    return f.svg()


def sarja():
    f = Fig("ke18-sarja", 300, "Laimennossarja: neljä samanlaista mittapulloa, joissa punaisen väriaineen liuos vaalenee vasemmalta "
            "oikealle. Väriaineen pitoisuus on 8, 4, 2 ja 1 mg/l. Kaaviokuva.")
    for i, c in enumerate((8, 4, 2, 1)):
        cx = 80 + 147 * i
        flask(f, cx, 240, 52, fill=HOT, level="mark", op=c / 10)
        f.tex(cx, 272, rf"{c}\,\text{{mg/}}\textsf{{l}}", "middle", w=140)
    return f.svg()


# --- task figures ---------------------------------------------------------------------------------------------
def t_kolme():
    f = Fig("ke18-kolme", 330, "Kolme astiaa, mallina. Astiassa A on 6 hiukkasta ja yksi tilavuusyksikkö liuosta, astiassa B "
            "8 hiukkasta ja kaksi tilavuusyksikköä, astiassa C 9 hiukkasta ja kolme tilavuusyksikköä. Astiat ovat yhtä leveitä, "
            "joten liuoksen korkeus kertoo tilavuuden.")
    for x, name, n, units in ((40, "A", 6, 1), (232, "B", 8, 2), (424, "C", 9, 3)):
        beaker(f, x, 40, 136, 220, units * 0.3, dots=n, seed=ord(name), r=7)
        f.tex(x + 68, 292, rf"\text{{{name}}}", "middle", w=60)
    for k in range(1, 4):
        y = 260 - 220 * 0.3 * k
        f.line(34, y, 580, y, RULE, 1.5, "6 6")
        f.tex(18, y, str(k), "middle", MUTED, w=30)
    f.tex(12, 22, r"\text{tilavuusyksikköä}", w=240)
    return f.svg()


def t_pullo():
    f = Fig("ke18-pullo-teht", 420, "Mittapullo, jonka tilavuus on 500 ml ja jossa liuoksen pinta on kaulan viivalla. Pullon "
            "lapussa lukee: glukoosia 0,15 mol.")
    mark_y = flask(f, 220, 380, 100, level="mark")
    f.rect(160, 270, 120, 80, WHITE, INK, 2.5, 8)
    f.tex(220, 294, r"\text{glukoosia}", "middle", w=120)
    f.tex(220, 326, r"0{,}15\,\text{mol}", "middle", w=120)
    f.rect(400, 60, 160, 60, SAND_LIGHT, INK, 2.5, 8)
    f.tex(480, 90, r"500\,\textsf{ml}", "middle", w=140)
    f.line(400, 100, 245, mark_y, INK, 2)
    return f.svg()


def t_kaksi():
    f = Fig("ke18-kaksi", 390, "Kaksi liuosta. Astiassa A on 20 g sokeria ja 180 g vettä, astiassa B 30 g sokeria ja 370 g vettä. "
            "Liuosta B on massaltaan kaksi kertaa niin paljon kuin liuosta A.")
    beaker(f, 70, 80, 130, 180, 0.6)
    beaker(f, 360, 30, 170, 230, 0.72)
    for cx, name, s, w in ((135, "A", 20, 180), (445, "B", 30, 370)):
        f.tex(cx, 292, rf"\text{{{name}}}", "middle", w=60)
        f.tex(cx, 328, rf"\text{{sokeria }}{s}\,\text{{g}}", "middle", w=220)
        f.tex(cx, 364, rf"\text{{vettä }}{w}\,\text{{g}}", "middle", w=220)
    return f.svg()


def t_liemi():
    f = Fig("ke18-liemi", 420, "Lasipurkki säilöntälientä. Etiketissä lukee: säilöntäliemi, suolaa 6,0 massaprosenttia, "
            "sisältö 750 g.")
    f.rect(214, 24, 172, 34, ALUMINIUM, INK, 3, 8)
    f.path("M226,58 V76 Q180,90 180,130 V380 Q180,398 198,398 H402 Q420,398 420,380 V130 Q420,90 374,76 V58 Z", GLASS, INK, 3.5)
    f.path("M184,130 H416 V380 Q416,394 402,394 H198 Q184,394 184,380 Z", WATER_LIGHT)
    f.rect(196, 172, 208, 170, WHITE, INK, 2.5, 10)
    f.tex(300, 204, r"\textbf{Säilöntäliemi}", "middle", w=200)
    f.line(210, 226, 390, 226, INK, 1.5)
    f.tex(300, 254, r"\text{suolaa}", "middle", w=190)
    f.tex(300, 288, r"6{,}0\,\text{massa-\%}", "middle", w=190)
    f.tex(300, 320, r"\text{sisältö } 750\,\text{g}", "middle", w=190)
    return f.svg()


def t_varisarja():
    f = Fig("ke18-varisarja", 340, "Neljä tunnettua väriaineliuosta samanlaisissa mittapulloissa: 1, 2, 4 ja 8 mg/l. Lisäksi "
            "näyte X. Värin voimakkuus asteikolla 0–100: 1 mg/l on 10, 2 mg/l on 20, 4 mg/l on 40, 8 mg/l on 80 ja näyte X on 30.")
    for i, (c, name) in enumerate(((1, None), (2, None), (4, None), (8, None), (3, "X"))):
        cx = 62 + 119 * i
        if name: cx += 4
        flask(f, cx, 250, 46, fill=HOT, level="mark", op=c / 10)
        f.tex(cx, 280, rf"\text{{{name}}}" if name else rf"{c}", "middle", w=60)
    f.line(478, 40, 478, 250, RULE, 2, "6 6")
    f.tex(240, 316, r"\text{pitoisuus, mg/}\textsf{l}", "middle", MUTED, w=300)
    return f.svg()


def t_nv():
    f = Fig("ke18-nv", 360, "Kuvaaja mittakaavassa: glukoosiliuoksesta otettujen näytteiden ainemäärä n mooleina liuoksen "
            "tilavuuden V funktiona litroina. Mittauspisteet (0,10 l; 0,060 mol), (0,20 l; 0,120 mol), (0,30 l; 0,180 mol) ja "
            "(0,40 l; 0,240 mol) ovat origon kautta kulkevalla suoralla.")
    ax = Axes(f, (110, 300), (470, 60), x=(0, 0.5), y=(0, 0.3), xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.06, 0.12, 0.18, 0.24, 0.3],
              xlabel=r"V\ (\textsf{l})", ylabel=r"n\ (\text{mol})", xfmt=lambda v: f"{v:.1f}".replace(".", "{,}"),
              yfmt=lambda v: f"{v:.2f}".replace(".", "{,}"))
    ax.line([(0, 0), (0.4, 0.24)], HEAT, 3)
    for v in (0.1, 0.2, 0.3, 0.4):
        ax.point(v, 0.6 * v, HEAT)
    return f.svg()


FIGURES = {"hero": hero, "liuos-osat": liuos_osat, "naytteet": naytteet, "sarja": sarja, "ympyra": ympyra, "vaaka": vaaka,
           "mittapullo": mittapullo, "muunto": muunto, "kolme": t_kolme, "pullo-teht": t_pullo, "kaksi": t_kaksi,
           "liemi": t_liemi, "varisarja": t_varisarja, "nv": t_nv}
