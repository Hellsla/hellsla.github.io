"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-7` writes them into lesson.md.
Particle figures are models and say so ("ei mittakaavassa"). Water: O red, H white with an ink outline."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT, HEAT_LIGHT, HOT, COLD, GOOD, ALUMINIUM, METAL_EDGE, IRON)
import herolib as H


def water_mol(f, x, y, r, rot=0.0):
    """One water molecule: the O atom and two H atoms at about 105 degrees."""
    for da in (-52, 52):
        a = math.radians(rot + da)
        f.circle(x + 1.05 * r * math.sin(a), y + 1.05 * r * math.cos(a), r * 0.62, WHITE, INK, 2)
    f.circle(x, y, r, HOT, INK, 2)


def scale_body(f, cx, top, w, h, reading=None, size=24):
    """A kitchen scale: a flat weighing pan on a body with a display; `top` is the pan's upper edge."""
    f.rect(cx - w / 2, top, w, h * 0.14, ALUMINIUM, INK, 2.5, 6)
    f.rect(cx - w * 0.16, top + h * 0.14, w * 0.32, h * 0.12, METAL_EDGE, INK, 2)
    f.path(f"M{cx - w * 0.42},{top + h * 0.26} H{cx + w * 0.42} L{cx + w * 0.47},{top + h} H{cx - w * 0.47} Z", ALUMINIUM, INK, 2.5)
    f.rect(cx - w * 0.2, top + h * 0.4, w * 0.4, h * 0.42, GLASS, INK, 2, 5)
    if reading:
        f.tex(cx, top + h * 0.61, reading, "middle", size=size, w=w * 0.4)


def hero():
    f = Fig("ke17-hero", 600, "Kuvitus: keittiövaa'alla on lasillinen vettä. Lasista on suurennus, jossa näkyy vesimolekyylejä, joissa "
            "on yksi happiatomi (punainen) ja kaksi vetyatomia (valkoinen). Suurennos ei ole mittakaavassa.", width=1200, hero=True)
    f.defs_add(f'<linearGradient id="ke17h-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WATER_LIGHT}"/><stop offset="1" stop-color="{WATER}"/></linearGradient>')
    f.rect(120, 530, 540, 20, SAND, INK, 2.5, 5)
    scale_body(f, 420, 420, 330, 110)
    glass = "M325,150 L352,410 Q354,420 366,420 H474 Q486,420 488,410 L515,150"
    f.path(glass + " Z", GLASS)
    f.path("M334,235 Q366,224 398,235 T462,235 T506,235 L488,410 Q486,418 474,418 H366 Q354,418 352,410 Z", "url(#ke17h-water)")
    f.path(glass, stroke=INK, w=4)
    f.path("M345,175 L368,390", stroke=WHITE, w=8, extra='stroke-opacity="0.7" stroke-linecap="round"')
    f.circle(455, 310, 16, "none", INK, 4)
    f.line(460, 295, 735, 82, INK, 2.5, "8 8"); f.line(462, 326, 745, 478, INK, 2.5, "8 8")
    f.circle(850, 280, 215, GLASS, INK, 5)
    spots = [(770, 160, 20), (875, 145, 170), (945, 225, 80), (735, 260, 300), (840, 245, 40), (980, 330, 210),
             (875, 350, 130), (775, 355, 250), (845, 440, 340), (935, 430, 100), (700, 190 + 190, 60), (925, 130 + 195, 330)]
    for i, (x, y, rot) in enumerate(spots[:11]):
        water_mol(f, x, y, 24, rot)
    f.tex(850, 540 - 2, r"\text{ei mittakaavassa}", "middle", MUTED, size=40, w=400)
    return f.svg()


def maarat():
    f = Fig("ke17-maarat", 330, "Kolme sovittua määrää rinnakkain: pari on kaksi esinettä, tusina on kaksitoista (kananmunakennossa on 12 "
            "munaa) ja mooli on 6,022 kertaa kymmenen potenssiin 23 hiukkasta. Moolin astiaan piirretyt pisteet ovat vain "
            "esimerkki, eivät tarkka lukumäärä.")
    for x in (200, 400): f.line(x, 24, x, 306, RULE, 2, "6 6")
    for cx in (78, 122):                                     # a pair: two socks
        f.path(f"M{cx - 14},100 H{cx + 14} V188 Q{cx + 14},214 {cx - 10},214 H{cx - 34} Q{cx - 34},192 {cx - 14},186 Z", COLD, INK, 2.5)
        f.rect(cx - 14, 100, 28, 14, WHITE, INK, 2)
    f.rect(214, 118, 172, 84, SAND_LIGHT, INK, 2.5, 12)
    for row in range(2):
        for col in range(6):
            x, y = 232 + 27.5 * col, 140 + 40 * row
            f.path(f"M{x},{y - 16} C{x + 8},{y - 16} {x + 11},{y - 2} {x + 11},{y + 3} A11,11 0 0 1 {x - 11},{y + 3} C{x - 11},{y - 2} {x - 8},{y - 16} {x},{y - 16} Z", WHITE, INK, 2)
    f.path("M436,100 V212 Q436,226 450,226 H550 Q564,226 564,212 V100", GLASS, INK, 3)
    f.rect(430, 88, 140, 16, ALUMINIUM, INK, 2.5, 4)
    for row in range(11):                                    # staggered grid with a small jitter: no two dots touch
        for col in range(11):
            k = row * 11 + col
            x = 445 + 10 * col + 5 * (row % 2) + (H.rnd(k, 3) - 0.5) * 2.4; y = 118 + 9.8 * row + (H.rnd(k + 700, 3) - 0.5) * 2.4
            f.circle(x, y, 3, COLD)
    for cx, name, val in ((100, r"\text{pari}", "2"), (300, r"\text{tusina}", "12"), (500, r"\text{mooli}", r"6{,}022 \cdot 10^{23}")):
        f.tex(cx, 254, name, "middle", w=150)
        f.tex(cx, 294, val, "middle", w=190)
    return f.svg()


def muunto():
    f = Fig("ke17-muunto", 372, "Kaavio muunnoksista: massa m (vaaka), ainemäärä n (mooli) ja hiukkasten lukumäärä N (hiukkaset). "
            "Massasta ainemäärään jaetaan moolimassalla M ja takaisin kerrotaan sillä. Ainemäärästä lukumäärään kerrotaan "
            "Avogadron vakiolla ja takaisin jaetaan sillä.")
    y = 190
    scale_body(f, 100, y - 8, 150, 76)
    f.path(f"M{100 - 32},{y - 8} L{100 - 24},{y - 52} H{100 + 24} L{100 + 32},{y - 8} Z", SAND, INK, 2.5)
    f.circle(300, y + 6, 52, SAND_LIGHT, INK, 2.5)
    f.tex(300, y + 6, r"1\,\text{mol}", "middle", w=100)
    for row, n_ in enumerate((3, 4, 5, 4, 3)):              # separate particles: centres at least 19 apart, r 8
        for col in range(n_):
            k = row * 5 + col
            x = 500 + 25 * (col - (n_ - 1) / 2) + (H.rnd(k, 9) - 0.5) * 5
            yy = y + 6 + 23 * (row - 2) + (H.rnd(k + 90, 9) - 0.5) * 4
            f.circle(x, yy, 8, COLD, INK, 2)
    for x1, x2 in ((150, 236), (362, 436)):
        f.arrow(x1, y - 58, x2, y - 58, INK, 3, 15)
        f.arrow(x2, y + 90, x1, y + 90, INK, 3, 15)
    f.tex(193, y - 90, r": M", "middle", size=28, w=100)
    f.tex(399, y - 90, r"\cdot\, N_\mathrm{A}", "middle", size=28, w=100)
    f.tex(193, y + 120, r"\cdot\, M", "middle", size=28, w=100)
    f.tex(399, y + 120, r": N_\mathrm{A}", "middle", size=28, w=100)
    for x, a, b in ((100, r"m", r"\text{massa}"), (300, r"n", r"\text{ainemäärä}"), (500, r"N", r"\text{lukumäärä}")):
        f.tex(x, 30, a, "middle", size=34, w=60)
        f.tex(x, 66, b, "middle", w=150)
    return f.svg()


def heap(f, cx, base, half, height, fill, crystal):
    """A heap with a smooth, even top; crystals cover it row by row to the edges (`crystal` draws one)."""
    top = lambda t: base - height * (1 - t * t) ** 1.25
    pts = " ".join(f"L{cx + half * i / 20:.1f},{top(i / 20):.1f}" for i in range(-19, 21))
    f.path(f"M{cx - half},{base} {pts} Z", fill, METAL_EDGE, 2)
    row, y = 0, base - 5.0
    while y > base - height + 2:
        t_max = math.sqrt(max(0.0, 1 - ((base - y) / height) ** 0.8))
        x, col = cx - half * t_max + 5 + 4 * (row % 2), 0
        while x <= cx + half * t_max - 4:
            k = row * 60 + col
            cxk = x + (H.rnd(k, 5) - 0.5) * 3
            cyk = max(y + (H.rnd(k + 500, 5) - 0.5) * 3, top((cxk - cx) / half) + 4.5)   # no crystal above the outline
            crystal(cxk, cyk, H.rnd(k + 900, 5))
            x += 9; col += 1
        y -= 8; row += 1
    f.path(f"M{cx - half},{base} {pts}", stroke=INK, w=2.5)
    f.line(cx - half - 8, base, cx + half + 8, base, INK, 2.5)


def moolit():
    f = Fig("ke17-moolit", 510, "Yksi mooli neljää ainetta vierekkäin. Vettä on 18,02 g, hiiltä 12,01 g, ruokasuolaa 58,44 g ja sokeria "
            "342,3 g. Jokaisessa on yhtä monta hiukkasta (vesimolekyyliä, hiiliatomia, kaavayksikköä, sokerimolekyyliä), mutta "
            "massat ovat erilaiset. Lasi ja kasat ovat havainnekuvia, eivät mittakaavassa.")
    f.defs_add(f'<linearGradient id="ke17m-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WATER_LIGHT}"/><stop offset="1" stop-color="{WATER}"/></linearGradient>'
               f'<linearGradient id="ke17m-white" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{WHITE}"/><stop offset="1" stop-color="{ALUMINIUM}"/></linearGradient>')
    f.line(300, 20, 300, 414, RULE, 2, "6 6"); f.line(20, 221, 580, 221, RULE, 2, "6 6")
    glass = "M112,50 L124,140 Q126,148 134,148 H166 Q174,148 176,140 L188,50"
    f.path(glass + " Z", GLASS)
    f.path("M118,95 Q134,89 150,95 T182,95 L176,140 Q174,146 166,146 H134 Q126,146 124,140 Z", "url(#ke17m-water)")
    f.path(glass, stroke=INK, w=3)
    f.path("M121,60 L130,132", stroke=WHITE, w=4, extra='stroke-opacity="0.8" stroke-linecap="round"')
    for d, fill in (("M398,148 L406,126 L424,116 L446,124 L448,148 Z", INK),
                    ("M446,148 L452,122 L476,112 L496,128 L502,148 Z", INK),
                    ("M420,120 L430,96 L452,86 L470,98 L474,113 L452,122 L446,124 L424,116 Z", INK)):
        f.path(d, fill, INK, 2.5)
    f.path("M440,126 L452,120 L458,147 L440,147 Z", INK)                # closes the gap between the lumps
    for d in ("M406,126 L424,116 L430,134 L412,140 Z", "M452,122 L476,112 L478,130 L462,136 Z", "M430,96 L452,86 L450,104 L436,108 Z"):
        f.path(d, IRON)
    for x1, y1, x2, y2 in ((409, 129, 421, 122), (456, 123, 471, 117), (434, 99, 447, 93)):
        f.line(x1, y1, x2, y2, ALUMINIUM, 2.5)
    f.line(388, 148, 512, 148, INK, 2.5)
    heap(f, 150, 364, 64, 56, "url(#ke17m-white)",
         lambda x, y, r: f.rect(x - 2.5, y - 2.5, 5, 5, WHITE, METAL_EDGE, 1))
    heap(f, 450, 364, 116, 104, "url(#ke17m-white)",
         lambda x, y, r: f.path(f"M{x - 4:.1f},{y - 1 - 2 * r:.1f} L{x + 1:.1f},{y - 4:.1f} L{x + 4:.1f},{y - 1 + 2 * r:.1f} L{x - 1:.1f},{y + 3:.1f} Z", GLASS, METAL_EDGE, 1))
    for cx, y, name, mass in ((150, 172, r"\text{vesi}", r"18{,}02\,\text{g}"), (450, 172, r"\text{hiili}", r"12{,}01\,\text{g}"),
                              (150, 388, r"\text{ruokasuola}", r"58{,}44\,\text{g}"), (450, 388, r"\text{sokeri}", r"342{,}3\,\text{g}")):
        f.tex(cx, y, name, "middle", w=170)
        f.tex(cx, y + 30, mass, "middle", w=170)
    f.tex(300, 454, r"\text{kussakin } 1\,\text{mol hiukkasia}", "middle", w=400)
    f.tex(300, 490, r"\text{ei mittakaavassa}", "middle", MUTED, w=260)
    return f.svg()


def hiukkaset():
    f = Fig("ke17-hiukkaset", 356, "Mitä hiukkasia lasketaan, malli, ei mittakaavassa: heliumissa yksittäisiä atomeja, vedessä "
            "molekyylejä ja ruokasuolassa natrium- ja kloridi-ionien hila, jossa yksi natriumioni ja yksi kloridi-ioni "
            "muodostavat kaavayksikön.")
    for x in (200, 400): f.line(x, 20, x, 300, RULE, 2, "6 6")
    for x, y in ((55, 70), (130, 60), (100, 130), (45, 180), (150, 165), (90, 225)):
        f.circle(x, y, 17, ALUMINIUM, INK, 2.5)
    for x, y, rot in ((255, 80, 30), (345, 90, 200), (300, 160, 100), (250, 230, 300), (350, 225, 60)):
        water_mol(f, x, y, 17, rot)
    for r in range(4):
        for c in range(4):
            x, y = 432 + 42 * c, 78 + 48 * r
            if (r + c) % 2: f.circle(x, y, 20, GOOD, INK, 2); f.tex(x, y, r"-", "middle", WHITE, size=24, w=30)
            else: f.circle(x, y, 14, HEAT, INK, 2); f.tex(x, y, r"+", "middle", WHITE, size=24, w=30)
    f.rect(408, 54, 90, 48, "none", INK, 3, 14)
    for cx, name in ((100, r"\text{atomi}"), (300, r"\text{molekyyli}"), (500, r"\text{kaavayksikkö}")):
        f.tex(cx, 280, name, "middle", w=180)
    f.tex(300, 330, r"\text{ei mittakaavassa}", "middle", MUTED, w=260)
    return f.svg()


def mn_kuvaaja():
    """Task figure (ke1-7-L3-04): measured masses of samples of one element against their amounts of substance."""
    f = Fig("ke17-mn", 360, "Kuvaaja mittakaavassa: näytteiden massa m grammoina ainemäärän n funktiona mooleina. Mittauspisteet "
            "(0,10 mol; 6,4 g), (0,20 mol; 12,7 g), (0,30 mol; 19,1 g) ja (0,40 mol; 25,4 g) ovat origon kautta kulkevalla "
            "suoralla. Ruudukon väli on 0,10 mol ja 5 g.")
    ax = Axes(f, (96, 300), (470, 60), x=(0, 0.5), y=(0, 30), xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[5, 10, 15, 20, 25, 30],
              xlabel=r"n\ (\text{mol})", ylabel=r"m\ (\text{g})", xfmt=lambda v: f"{v:.1f}".replace(".", "{,}"))
    ax.line([(0, 0), (0.4, 0.4 * 63.55)], HEAT, 3)
    ax.line([(0.4, 0.4 * 63.55), (0.45, 0.45 * 63.55)], HEAT, 3, "6 6")
    for n_ in (0.1, 0.2, 0.3, 0.4):
        ax.point(n_, n_ * 63.55, HEAT)
    return f.svg()


FIGURES = {"hero": hero, "maarat": maarat, "muunto": muunto, "moolit": moolit, "hiukkaset": hiukkaset, "mn-kuvaaja": mn_kuvaaja}
