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
    f = Fig("ke17-moolit", 510, "Yksi mooli neljää ainetta vierekkäin. Vettä on 18,016 g, hiiltä 12,01 g, ruokasuolaa 58,44 g ja sokeria "
            "342,296 g. Jokaisessa on yhtä monta hiukkasta (vesimolekyyliä, hiiliatomia, kaavayksikköä, sokerimolekyyliä), mutta "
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
    for cx, y, name, mass in ((150, 172, r"\text{vesi}", r"18{,}016\,\text{g}"), (450, 172, r"\text{hiili}", r"12{,}01\,\text{g}"),
                              (150, 388, r"\text{ruokasuola}", r"58{,}44\,\text{g}"), (450, 388, r"\text{sokeri}", r"342{,}296\,\text{g}")):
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


def oh_group(f, x, y, r, side=1):
    """One hydroxide ion: O (red) with one H (white) bonded to it; `side` -1 puts the H on the left."""
    hx = x + side * 1.22 * r
    f.circle(x, y, r, HOT, INK, 2.5)
    f.circle(hx, y - 0.7 * r, r * 0.6, WHITE, INK, 2.5)
    f.tex(x, y, r"\mathrm{O}", "middle", WHITE, size=28, w=44)
    f.tex(hx, y - 0.7 * r, r"\mathrm{H}", "middle", size=24, w=34)


def moolimassa_osat():
    """Theory: the molar mass of Ca(OH)2 is built from its atoms; the bar is to scale."""
    f = Fig("ke17-osat", 414, "Kalsiumhydroksidin yksi kaavayksikkö, Ca(OH)2: yksi kalsiumioni ja kaksi hydroksidi-ionia, joissa "
            "kummassakin on happiatomi ja vetyatomi. Alla mittakaavassa piirretty palkki näyttää, miten moolimassa 74,096 g/mol "
            "koostuu: kalsium 40,08, kaksi happiatomia 32,00 ja kaksi vetyatomia 2,016 g/mol.")
    f.circle(300, 80, 25, GOOD, INK, 2.5)
    for x, side in ((216, -1), (384, 1)):
        oh_group(f, x, 80, 34, side)
        f.tex(x, 145, r"\mathrm{OH}^-", "middle", w=80)
    f.tex(300, 145, r"\mathrm{Ca}^{2+}", "middle", w=80)
    f.tex(300, 174, r"\text{ionimalli, ei mittakaavassa}", "middle", MUTED, size=24, w=480)
    x0, k = 40.0, 520 / 74.096
    w_ca, w_o, w_h = 40.08 * k, 32.00 * k, 2.016 * k
    f.rect(x0, 196, w_ca, 56, GOOD, INK, 2.5)
    f.rect(x0 + w_ca, 196, w_o, 56, HOT, INK, 2.5)
    f.rect(x0 + w_ca + w_o, 196, w_h, 56, WHITE, INK, 2.5)
    f.tex(x0 + w_ca / 2, 224, r"\mathrm{Ca}", "middle", WHITE, w=80)
    f.tex(x0 + w_ca + w_o / 2, 224, r"2\,\mathrm{O}", "middle", WHITE, w=80)
    f.line(x0 + w_ca + w_o + w_h / 2, 252, x0 + w_ca + w_o + w_h / 2, 310, INK, 2)
    f.tex(x0 + w_ca / 2, 288, r"40{,}08\,\text{g/mol}", "middle", w=200)
    f.tex(x0 + w_ca + w_o / 2 - 14, 288, r"32{,}00\,\text{g/mol}", "middle", w=180)
    f.tex(440, 326, r"\text{vety } (2\,\mathrm{H})\text{: } 2{,}016\,\text{g/mol}", "middle", w=320)
    f.line(x0, 362, x0 + 520, 362, INK, 2.5); f.line(x0, 354, x0, 370, INK, 2.5); f.line(x0 + 520, 354, x0 + 520, 370, INK, 2.5)
    f.tex(300, 392, r"M(\ce{Ca(OH)2}) = 74{,}096\,\text{g/mol}", "middle", w=460)
    return f.svg()


def al_fe():
    """End of theory: 10 g of aluminium and 10 g of iron; one dot stands for 10^22 atoms (22 and 11 dots)."""
    f = Fig("ke17-alfe", 446, "Kaksi vaakaa, kummallakin 10 g metallia. Malli: yksi piste on 10 potenssiin 22 atomia. Alumiinipisteitä "
            "on 22 ja rautapisteitä 11, koska yksi rauta-atomi on noin kaksi kertaa niin raskas kuin alumiiniatomi.")
    for cx, name, n_, fill, cols, amount in ((150, r"\text{alumiini}", 22, ALUMINIUM, 6, r"0{,}371\,\text{mol}"),
                                             (450, r"\text{rauta}", 11, IRON, 6, r"0{,}179\,\text{mol}")):
        rows = math.ceil(n_ / cols)
        for k in range(n_):
            r_, c = divmod(k, cols)
            f.circle(cx - 27 * (cols - 1) / 2 + 27 * c, 190 - 27 * r_, 11, fill, INK, 2)
        scale_body(f, cx, 208, 230, 90, r"10\,\text{g}")
        f.tex(cx, 336, name, "middle", w=180)
        f.tex(cx, 374, r"n \approx " + amount, "middle", w=240)
    f.line(300, 40, 300, 390, RULE, 2, "6 6")
    f.tex(300, 408, r"\text{yksi piste} = 10^{22}\,\text{atomia, ei mittakaavassa}", "middle", MUTED, size=24, w=580)
    return f.svg()


def t_happi():
    """Task figure (L1-02): particles of oxygen gas as a model."""
    f = Fig("ke17-happi", 340, "Malli happikaasusta suljetussa astiassa: hiukkaset ovat kahden punaisen happiatomin pareja, eivätkä "
            "parit kosketa toisiaan. Kuva ei ole mittakaavassa.")
    f.rect(70, 20, 460, 260, GLASS, INK, 3, 18)
    for x, y, a in ((145, 75, 20), (285, 65, 110), (440, 85, 60), (200, 160, 150), (360, 155, 10), (475, 190, 100),
                    (135, 228, 75), (285, 235, 40), (415, 240, 140)):
        dx, dy = 17 * math.cos(math.radians(a)), 17 * math.sin(math.radians(a))
        f.circle(x - dx, y - dy, 20, HOT, INK, 2.5); f.circle(x + dx, y + dy, 20, HOT, INK, 2.5)
    f.tex(300, 310, r"\text{punainen pallo = happiatomi, ei mittakaavassa}", "middle", MUTED, size=24, w=560)
    return f.svg()


def t_folio():
    """Task figure (L1-03): a crumpled ball of aluminium foil on a scale."""
    f = Fig("ke17-folio", 330, "Rypistetty alumiinifoliopallo keittiövaa'alla. Vaa'an näyttö on 54,0 g.")
    poly = lambda pts: "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    outer = []                                        # a ragged outline, flattened where the ball rests on the pan
    for i in range(26):
        a = 2 * math.pi * i / 26
        k = 0.84 + 0.28 * H.rnd(i + 11, 7)
        outer.append((300 + 72 * k * math.cos(a), min(102 + 56 * k * math.sin(a), 152)))
    f.defs_add(f'<clipPath id="ke17-folio-clip"><path d="{poly(outer)}"/></clipPath>')
    step = 24                                         # crumple facets: a jittered grid cut into triangles, clipped to the ball
    grid = [[(216 + step * i + 22 * (H.rnd(i * 9 + j, 3) - 0.5), 36 + step * j + 22 * (H.rnd(i * 9 + j + 300, 3) - 0.5))
             for j in range(7)] for i in range(8)]
    shades = (WHITE, ALUMINIUM, ALUMINIUM, GLASS, METAL_EDGE, ALUMINIUM, WHITE, IRON)
    f.path(poly(outer), ALUMINIUM)
    creases = []
    for i in range(7):
        for j in range(6):
            p, q, r_, t = grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]
            halves = ((p, q, r_), (p, r_, t)) if H.rnd(i * 13 + j, 5) > 0.5 else ((p, q, t), (q, r_, t))
            for n, tri in enumerate(halves):
                k = i * 100 + j * 10 + n
                f.path(poly(tri), shades[int(H.rnd(k + 3, 9) * len(shades))], METAL_EDGE, 1, extra='clip-path="url(#ke17-folio-clip)"')
                if H.rnd(k + 77, 9) > 0.8:
                    creases.append(tri)
    for k, (a_, b_, _) in enumerate(creases):         # sharp folds: a dark edge with a light one beside it
        f.path(f"M{a_[0]:.1f},{a_[1]:.1f} L{b_[0]:.1f},{b_[1]:.1f}", stroke=INK, w=1.6, extra='clip-path="url(#ke17-folio-clip)"')
        f.path(f"M{a_[0]:.1f},{a_[1] + 2.5:.1f} L{b_[0]:.1f},{b_[1] + 2.5:.1f}", stroke=WHITE, w=2.2, extra='clip-path="url(#ke17-folio-clip)"')
    f.path(poly(outer), stroke=INK, w=2.5)
    scale_body(f, 300, 154, 360, 150, r"54{,}0\,\text{g}", size=34)
    return f.svg()


def t_caoh2():
    """Task figure (L2-04): one formula unit of calcium hydroxide."""
    f = Fig("ke17-caoh2", 250, "Yksi kalsiumhydroksidin kaavayksikkö mallina: yksi kalsiumioni ja sen kummallakin puolella yksi "
            "hydroksidi-ioni. Hydroksidi-ionissa on yksi happiatomi ja yksi vetyatomi.")
    oh_group(f, 193, 110, 44, -1); f.circle(300, 110, 32, GOOD, INK, 2.5); oh_group(f, 407, 110, 44)
    for x, t in ((193, r"\mathrm{OH}^-"), (300, r"\mathrm{Ca}^{2+}"), (407, r"\mathrm{OH}^-")):
        f.tex(x, 196, t, "middle", w=80)
    f.tex(300, 232, r"\text{ionimalli, ei mittakaavassa}", "middle", MUTED, size=24, w=480)
    return f.svg()


def t_kaksivaakaa():
    """Task figure (L2-03): 18,0 g of water and 18,0 g of dry ice on two scales."""
    f = Fig("ke17-kaksivaakaa", 360, "Kaksi vaakaa. Vasemmalla lasissa vettä, oikealla astiassa kuivajäätä eli kiinteää "
            "hiilidioksidia. Kummankin näytteen massa on 18,0 g; astioiden massa on vähennetty.")
    glass = "M115,70 L128,188 Q130,196 138,196 H178 Q186,196 188,188 L201,70"
    f.path(glass + " Z", GLASS)
    f.path("M122,132 Q140,126 158,132 T194,132 L188,188 Q186,194 178,194 H138 Q130,194 128,188 Z", WATER_LIGHT)
    f.path(glass, stroke=INK, w=3.5)
    f.path("M378,168 Q382,196 402,196 H482 Q502,196 506,168 Z", GLASS, INK, 3.5)
    for d in ("M396,167 L402,130 L432,116 L446,140 L440,167 Z", "M440,167 L448,128 L478,122 L492,148 L486,167 Z"):
        f.path(d, WHITE, INK, 3)
    f.path("M402,130 L426,142 L432,116 M426,142 L424,167 M448,128 L466,144 L492,148", stroke=METAL_EDGE, w=2)
    for x in (415, 455, 480):
        f.path(f"M{x},104 q-12,-14 0,-28 q12,-14 0,-28", stroke=METAL_EDGE, w=3, extra='stroke-linecap="round"')
    for cx, name in ((158, r"\text{vesi}"), (442, r"\text{kuivajää}")):
        scale_body(f, cx, 197, 240, 100, r"18{,}0\,\text{g}", size=28)
        f.tex(cx, 332, name, "middle", w=240)
    return f.svg()


def t_suola():
    """Task figure (L2-06): a food package label (example)."""
    f = Fig("ke17-suola", 350, "Valmisruoan pakkausmerkintä (esimerkki): annoksen koko 150 g. Ravintosisältö 100 g:aa kohti: "
            "energiaa 520 kJ, rasvaa 4,8 g, hiilihydraatteja 14 g, proteiinia 6,0 g ja suolaa 1,2 g.")
    f.rect(100, 14, 400, 322, SAND_LIGHT, INK, 3, 16)
    f.tex(300, 46, r"\textbf{Kasviskeitto}", "middle", size=28, w=360)
    f.tex(300, 84, r"\text{annos } 150\,\text{g}", "middle", w=360)
    f.line(120, 106, 480, 106, INK, 3)
    f.tex(300, 130, r"\text{ravintosisältö } /\, 100\,\text{g}", "middle", w=360)
    f.line(120, 150, 480, 150, INK, 1.5)
    for k, (name, val) in enumerate(((r"\text{energia}", r"520\,\text{kJ}"), (r"\text{rasva}", r"4{,}8\,\text{g}"),
                                     (r"\text{hiilihydraatit}", r"14\,\text{g}"), (r"\text{proteiini}", r"6{,}0\,\text{g}"),
                                     (r"\text{suola}", r"1{,}2\,\text{g}"))):
        y = 174 + 34 * k
        f.tex(230, y, name, "middle", w=210)
        f.tex(420, y, val, "middle", w=130)
        if k < 4: f.line(120, y + 17, 480, y + 17, RULE, 1.5)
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


FIGURES = {"hero": hero, "maarat": maarat, "muunto": muunto, "moolit": moolit, "hiukkaset": hiukkaset, "mn-kuvaaja": mn_kuvaaja,
           "moolimassa-osat": moolimassa_osat, "al-fe": al_fe, "happi": t_happi, "folio": t_folio, "caoh2": t_caoh2,
           "kaksi-vaakaa": t_kaksivaakaa, "suolapakkaus": t_suola}
