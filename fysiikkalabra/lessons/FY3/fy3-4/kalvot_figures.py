"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
water blue, force (and the arrows that show pressure pushing on a surface) red, dimension lines ink."""
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, WATER, WATER_LIGHT, GLASS, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, SAND, COPPER, HOT, n

RED = HOT


def water(f, x, y, w, h):
    f.rect(x, y, w, h, WATER_LIGHT)
    f.line(x, y, x + w, y, WATER, 4)


def dim_v(f, x, y1, y2):
    f.line(x, y1, x, y2, INK, 3)
    for y in (y1, y2): f.line(x - 14, y, x + 14, y, INK, 3)


def _dam(f, face, top, bottom, crest, base, left):
    water(f, left, top, face - left, bottom - top)
    f.path(f"M{n(face)},{top - 26} H{face + crest} L{face + base},{bottom} H{face} Z", RULE, INK, 3.5)
    f.rect(left - 10, bottom, face + base - left + 40, 24, SAND, INK, 2.5)


def _arrows(f, face, top, bottom, longest, count=5, w=7):
    for k in range(1, count + 1):
        y = top + (bottom - top) * k / count - 18
        L = longest * (y - top) / (bottom - top)
        f.arrow(face - L, y, face, y, RED, w, min(24, L * 0.55))


def title():
    f = Fig("k34-title", 540, "Pato sivulta: veden paine työntää patoa sitä voimakkaammin, mitä syvemmällä kohta on.", size=40)
    face, top, bottom = 350, 80, 490
    water(f, 50, top, face - 50, bottom - top)
    f.rect(40, bottom, 440, 24, SAND, INK, 2.5)
    f.line(face, top - 26, face, bottom, INK, 5, "14 10")
    f.tex(430, 300, "?", "middle", INK, 90, 120)
    _arrows(f, face, top, bottom, 200)
    dim_v(f, 80, top, bottom)
    f.tex(104, 260, "h", "start", INK, 46)
    f.tex(200, 42, r"p_0", "middle", INK, 46)
    f.arrow(280, 26, 280, 80, INK, 5, 18)
    return f.svg()


def _option(fid, pts):
    f = Fig(fid, 300, "Padon poikkileikkaus: vesi on vasemmalla puolella patoa.", width=300, size=24)
    water(f, 12, 90, 138, 176)
    f.path("M" + " L".join(f"{x},{y}" for x, y in pts) + " Z", RULE, INK, 4)
    f.rect(6, 266, 288, 16, SAND, INK, 2.5)
    return f.svg()


def dam_a(): return _option("k34-a", [(150, 70), (205, 70), (205, 266), (150, 266)])
def dam_b(): return _option("k34-b", [(150, 70), (280, 70), (185, 266), (150, 266)])
def dam_c(): return _option("k34-c", [(150, 70), (185, 70), (280, 266), (150, 266)])
def dam_d(): return _option("k34-d", [(150, 70), (185, 70), (275, 168), (185, 266), (150, 266)])


def bricks():
    f = Fig("k34-bricks", 520, "Sama voima F kohdistuu tiileen pystyssä pienellä alalla A1 ja kyljellään kolme kertaa suuremmalla alalla A2.", size=44)
    ground = 330
    f.rect(20, ground, 560, 28, ICE, ICE_EDGE, 2.5)
    for cx, bw, bh, a in ((150, 60, 180, "A_1"), (430, 180, 60, r"A_2 = 3A_1")):
        top = ground - bh
        f.rect(cx - bw / 2, top, bw, bh, COPPER, INK, 4, 4)
        f.arrow(cx, top - 100, cx, top, RED, 9, 30)
        f.tex(cx + 18, top - 60, "F", "start", RED, 48, 60)
        f.line(cx - bw / 2, ground, cx + bw / 2, ground, RED, 10)
        f.tex(cx, ground + 70, a, "middle", INK, 44, 260)
    f.tex(150, 478, r"\text{suuri paine}", "middle", INK, 40, 280)
    f.tex(430, 478, r"\text{pieni paine}", "middle", INK, 40, 280)
    return f.svg()


def snow():
    f = Fig("k34-snow", 420, "Kenkä uppoaa hankeen, mutta sukset kantavat: sama paino jakautuu eri suurelle alalle.", size=40)
    for x, t in ((150, r"\text{kenkä}"), (450, r"\text{suksi}")):
        f.tex(x, 34, t, "middle", INK, 40)
    f.rect(10, 260, 280, 100, ICE, ICE_EDGE, 2)
    f.rect(310, 260, 280, 100, ICE, ICE_EDGE, 2)
    # boot sunk into the snow
    f.rect(104, 250, 126, 80, WHITE, ICE_EDGE, 2)
    f.path("M112,90 H168 V270 H206 Q222,278 222,322 H112 Z", COPPER, INK, 4)
    # ski lying on the snow with the boot on it
    f.path("M320,250 H556 Q580,246 588,226", "none", INK, 10)
    f.path("M412,90 H468 V190 H506 Q522,198 522,244 H412 Z", COPPER, INK, 4)
    f.tex(150, 394, r"\text{pieni ala}", "middle", INK, 40)
    f.tex(450, 394, r"\text{suuri ala}", "middle", INK, 40)
    return f.svg()


def tack():
    f = Fig("k34-tack", 420, "Nasta: peukalo painaa leveää kantaa, ja terävä kärki painaa seinää samalla voimalla.", size=40)
    f.rect(430, 30, 90, 360, SAND, INK, 3)
    f.rect(230, 130, 36, 160, ALUMINIUM, INK, 4, 8)
    f.path("M266,194 L430,210 L266,226 Z", METAL_EDGE, INK, 3)
    f.arrow(60, 210, 230, 210, RED, 10, 36)
    f.tex(120, 160, "F", "middle", RED, 46)
    f.tex(248, 90, r"\text{kanta}", "middle", INK, 40)
    f.tex(355, 290, r"\text{kärki}", "middle", INK, 40)
    return f.svg()


def press60():
    f = Fig("k34-p60", 420, "Voima 60 newtonia kohdistuu pienelle alalle, 2,0 neliösenttimetriä.", size=42)
    f.rect(60, 290, 480, 80, SAND, INK, 3)
    f.rect(260, 190, 80, 100, ALUMINIUM, INK, 4)
    f.line(260, 290, 340, 290, RED, 10)
    f.arrow(300, 40, 300, 190, RED, 12, 40)
    f.tex(326, 90, r"F = 60\,\text{N}", "start", RED, 46, 240)
    f.tex(170, 402, r"A = 2{,}0\,\text{cm}^2", "start", INK, 46, 300)
    f.line(300, 296, 300, 372, INK, 2.5)
    return f.svg()


def column():
    f = Fig("k34-col", 470, "Vesipatsas: pohjan ala A, korkeus h ja paino G.", size=44)
    water(f, 40, 60, 440, 370)
    f.path("M40,30 V430 H480 V30", "none", INK, 5)
    f.rect(190, 60, 140, 300, WATER, INK, 3, extra='fill-opacity="0.35" stroke-dasharray="10 7"')
    f.line(190, 360, 330, 360, INK, 9)
    f.arrow(260, 130, 260, 352, RED, 10, 38)
    f.tex(236, 210, "G", "end", RED, 50)
    f.tex(260, 396, "A", "middle", INK, 50)
    dim_v(f, 376, 60, 360)
    f.tex(400, 210, "h", "start", INK, 50)
    return f.svg()


def graph():
    f = Fig("k34-ph", 490, "Kuvaaja: veden paine syvyyden funktiona. Suora alkaa ilmanpaineesta 101 kPa ja on 10 metrissä noin 199 kPa.", size=34)
    ax = Axes(f, (100, 400), (490, 70), x=(0, 10), y=(0, 220), xticks=[5, 10], yticks=[50, 100, 150, 200],
              xlabel=r"", ylabel=r"")
    p0, p10 = 101, 101 + 9.81 * 10
    f.tex(20, 14, r"p\ (\text{kPa})", "start", INK, 36, 160)
    f.tex(540, 462, r"h\ (\text{m})", "middle", INK, 36, 130)
    ax.line([(0, p0), (10, p10)], WATER, 7)
    ax.line([(0, p0), (10, p0)], MUTED, 3.5, "12 9")
    ax.point(0, p0); ax.point(10, p10)
    f.tex(ax.X(5), ax.Y(70), r"p_0 = 101\,\text{kPa}", "middle", INK, 36, 250, bg=True)
    bx = 512
    f.path(f"M{bx - 10},{n(ax.Y(p10))} H{bx} V{n(ax.Y(p0))} H{bx - 10}", "none", INK, 3)
    f.tex(bx + 10, (ax.Y(p0) + ax.Y(p10)) / 2, r"\rho g h", "start", WATER, 40, 80)
    return f.svg().replace('viewBox="0 0 600 490"', 'viewBox="0 -16 600 506"', 1)


def shapes():
    f = Fig("k34-shapes", 440, "Kolme erimuotoista astiaa, joissa vesi on yhtä korkealla: paine pohjalla on sama, ja nesteessä paine vaikuttaa joka suuntaan.", size=38)
    top, bot = 100, 340
    for pts in ([(30, top), (90, top), (90, bot), (30, bot)], [(130, top), (380, top), (335, bot), (175, bot)], [(465, top), (515, top), (575, bot), (405, bot)]):
        f.path("M" + " L".join(f"{x},{y}" for x, y in pts) + " Z", WATER_LIGHT)
        f.path(f"M{pts[0][0]},{top - 30} L{pts[0][0]},{top} L{pts[3][0]},{bot} L{pts[2][0]},{bot} L{pts[1][0]},{top} L{pts[1][0]},{top - 30}", "none", INK, 5)
    f.line(10, top, 590, top, WATER, 3, "10 8")
    cx, cy = 255, 220
    f.circle(cx, cy, 10, INK)
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        f.arrow(cx + 80 * dx, cy + 80 * dy, cx + 10 * dx, cy + 10 * dy, RED, 7, 24)
    f.line(10, 380, 590, 380, INK, 3)
    for x in (60, 255, 490): f.line(x, 346, x, 380, INK, 3)
    f.tex(300, 414, r"\text{sama paine pohjalla}", "middle", INK, 38, 460)
    return f.svg()


def tube_pool():
    f = Fig("k34-tube", 440, "Kapea pystyputki ja leveä allas, joissa vesi on 2,0 metrin korkeudella.", size=40)
    top, bot = 100, 370
    water(f, 200, top, 40, bot - top)
    water(f, 310, top, 270, bot - top)
    f.path(f"M200,60 V{bot} H240 V60", "none", INK, 5)
    f.path(f"M310,60 V{bot} H580 V60", "none", INK, 5)
    dim_v(f, 165, top, bot)
    f.tex(140, 235, r"2{,}0\,\text{m}", "end", INK, 42, 180)
    f.tex(220, 410, r"\text{putki}", "middle", INK, 40, 140)
    f.tex(445, 410, r"\text{allas}", "middle", INK, 40, 140)
    for x in (220, 445): f.circle(x, bot - 14, 10, INK)
    return f.svg()


def gauge(f, x, y, dx, dy):
    f.circle(x, y, 28, WHITE, INK, 5)
    f.line(x, y, x + dx, y + dy, RED, 5, cap="round")
    f.circle(x, y, 5, INK)


def depths():
    f = Fig("k34-depths", 470, "Järvi: painemittari 10 metrin ja 20 metrin syvyydessä, pinnalla ilmanpaine 101 kPa.", size=40)
    water(f, 20, 100, 560, 340)
    f.rect(20, 440, 560, 24, SAND, INK, 2.5)
    f.tex(300, 46, r"p_0 = 101\,\text{kPa}", "middle", INK, 42, 320)
    for y, t, q, needle in ((245, r"10\,\text{m}", r"p = \,?", (-14, -14)), (390, r"20\,\text{m}", r"p = \,?", (18, 8))):
        f.line(150, y, 320, y, MUTED, 3, "9 7")
        dim_v(f, 150 if y < 300 else 80, 100, y)
        gauge(f, 350, y, *needle)
        f.tex(400, y, q, "start", INK, 42, 170)
        f.tex(172 if y < 300 else 102, y - 62, t, "start", INK, 42, 150)
    return f.svg()


def _room(f, x, top, wy):
    """The observation room on the right of the lake, its window at x, depth of the window centre at wy."""
    f.rect(x, wy - 90, 600 - x - 14, 180, "#fff6e3", INK, 5)
    f.rect(x - 8, wy - 40, 16, 80, GLASS, INK, 3)


def window():
    f = Fig("k34-win", 470, "Sukeltaja järvessä 12,0 metrin syvyydessä vedenalaisen tarkkailuhuoneen ikkunan vieressä.", size=38)
    water(f, 14, 90, 572, 350)
    f.rect(14, 440, 572, 22, SAND, INK, 2.5)
    wy = 340
    _room(f, 390, 90, wy)
    # diver
    f.rect(190, wy - 18, 110, 36, INK, rx=18)
    f.circle(318, wy, 22, INK); f.rect(322, wy - 10, 20, 18, GLASS, WHITE, 2, 4)
    f.rect(210, wy - 38, 70, 18, ALUMINIUM, INK, 2.5, 9)
    f.path(f"M196,{wy - 6} L140,{wy - 22} L144,{wy + 14} L196,{wy + 10} Z", INK)
    dim_v(f, 80, 90, wy)
    f.tex(102, 200, r"h = 12{,}0\,\text{m}", "start", INK, 40, 260)
    f.tex(300, 44, r"p_0 = 101\,\text{kPa}", "middle", INK, 40, 320)
    f.tex(430, 205, r"A = 150\,\text{cm}^2", "middle", INK, 36, 290, bg=True)
    f.line(440, 232, 400, 296, INK, 2.5)
    f.tex(200, 408, r"\rho = 1000\,\text{kg/m}^3", "middle", INK, 38, 340)
    f.tex(495, wy, r"\text{ilmaa}", "middle", INK, 36, 130)
    return f.svg()


def window_force():
    f = Fig("k34-winf", 470, "Ikkuna sivulta: ulkoa vaikuttaa ilmanpaine ja veden paine, sisältä ilmanpaine.", size=40)
    water(f, 20, 90, 270, 340)
    f.rect(290, 90, 290, 340, "#fff6e3")
    f.rect(286, 150, 28, 220, GLASS, INK, 4)
    f.arrow(60, 260, 286, 260, RED, 14, 44)
    f.arrow(420, 260, 314, 260, RED, 14, 44)
    f.tex(155, 210, r"p_0 + \rho g h", "middle", INK, 42, 250)
    f.tex(410, 210, r"p_0", "middle", INK, 42, 80)
    f.tex(150, 44, r"\text{vesi}", "middle", INK, 40, 120)
    f.tex(440, 44, r"\text{huone}", "middle", INK, 40, 160)
    return f.svg()


def dam30():
    f = Fig("k34-dam", 470, "Pato sivulta: veden ylipaine on pinnalla nolla ja 30 metrin syvyydessä noin 290 kPa.", size=40)
    face, top, bottom = 390, 70, 385
    _dam(f, face, top, bottom, 46, 190, 40)
    _arrows(f, face, top, bottom, 250, 6)
    dim_v(f, 70, top, bottom)
    f.tex(92, 190, r"30\,\text{m}", "start", INK, 42, 160)
    f.tex(400, 24, r"\Delta p = 0", "end", INK, 40, 220)
    f.tex(230, 446, r"\Delta p \approx 290\,\text{kPa}", "middle", INK, 40, 340)
    return f.svg()


def pool_error():
    f = Fig("k34-pool", 440, "Allas, jonka veden syvyys on 4,0 metriä. Tarkasteltava kohta on 1,0 metriä pohjan yläpuolella.", size=40)
    top, bot = 70, 390
    water(f, 90, top, 420, bot - top)
    f.path(f"M90,40 V{bot} H510 V40", "none", INK, 5)
    y = bot - 80
    f.circle(300, y, 14, RED, INK, 3)
    dim_v(f, 55, top, bot)
    f.tex(110, 150, r"4{,}0\,\text{m}", "start", INK, 42, 180)
    dim_v(f, 300, y + 16, bot)
    f.tex(322, y + 44, r"1{,}0\,\text{m}", "start", INK, 42, 180)
    f.tex(300, y - 46, r"\rho g h = \,?", "middle", INK, 44, 260)
    return f.svg()


FIGURES = {"title": title, "dam-a": dam_a, "dam-b": dam_b, "dam-c": dam_c, "dam-d": dam_d, "snow": snow, "tack": tack,
           "press60": press60, "bricks": bricks, "column": column, "graph": graph, "shapes": shapes, "tube-pool": tube_pool,
           "depths": depths, "window": window, "window-force": window_force, "dam30": dam30, "pool-error": pool_error}
