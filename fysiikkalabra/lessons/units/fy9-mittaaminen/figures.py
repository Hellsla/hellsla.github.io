"""Figures of the FY9 review unit fy9-mittaaminen (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures
fy9-mittaaminen` writes them into content/fi/units/fy9-mittaaminen/unit.md. Every number drawn is computed here:
the heating series of the graph anatomy (invented example data) and the cart of the linearisation figure
(s = a t^2 / 2 with a = 0,50 m/s^2, model values)."""
import math
from figlib import (Fig, Axes, fi, n, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND,
                    SAND_DARK, GRAIN, HEAT_LIGHT, HEAT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON,
                    GOOD, GOOD_LIGHT, PAPER)
import herolib as H
from herolib import grad, rnd

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def _fit(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return k, my - k * mx


# the graph anatomy: water heated in a kettle, read every minute, each reading uncertain by 1,0 °C (example data)
HEAT_T = [1, 2, 3, 4, 5, 6]                                     # min
HEAT_TEMP = [24.9, 30.6, 37.8, 43.1, 50.2, 55.6]                 # °C
HEAT_DT = 1.0                                                   # °C, the uncertainty bar of each reading
HEAT_K, HEAT_B = _fit(HEAT_T, HEAT_TEMP)                        # 6,23 °C/min and 18,6 °C


def _extreme_lines():
    """The steepest and the shallowest line that still pass through every uncertainty bar (searched in small steps)."""
    ok = []
    for i in range(4000, 9000):
        k = i / 1000
        lo = max(T - k * t - HEAT_DT for t, T in zip(HEAT_T, HEAT_TEMP))
        hi = min(T - k * t + HEAT_DT for t, T in zip(HEAT_T, HEAT_TEMP))
        if lo <= hi: ok.append((k, (lo + hi) / 2))
    return ok[-1], ok[0]


# the linearisation: a cart starting from rest, s = a t^2 / 2 (model values)
CART_A = 0.50                                                   # m/s^2
CART_T = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]                          # s
CART_S = [CART_A * t * t / 2 for t in CART_T]                    # m


def hero():
    """Opening illustration of the Why question: a school lab bench. A measuring cylinder with liquid stands on a digital
    scale, a bottle beside it; in the middle an open notebook with a table and a graph whose points scatter round one
    fitted line; a ruler and a stopwatch on the right. No text, no numerals."""
    f = H.hero("fy9m-hero", "Kuvitus: koulun laboratorion työpöytä. Vasemmalla digitaalisella vaa'alla on mittalasi, jossa on nestettä, "
               "ja sen vieressä pullo. Keskellä on avoin vihko: vasemmalla sivulla mittaustaulukko ja oikealla sivulla kuvaaja, jonka "
               "pisteet ovat virhejanoineen hieman hajallaan yhden sovitetun suoran ympärillä. Oikealla pöydällä ovat viivain ja sekuntikello.")
    f.rect(0, 0, 1200, 600, PAPER)
    f.rect(0, 0, 1200, 360, grad(f, "fy9m-h-wall", "#efe7d6", PAPER))
    for k in range(6):                                         # tiles on the wall
        f.line(0, 60 + 60 * k, 1200, 60 + 60 * k, RULE_LIGHT, 2)
    f.rect(0, 360, 1200, 240, grad(f, "fy9m-h-bench", SAND, SAND_DARK))
    f.line(0, 360, 1200, 360, GRAIN, 3)
    for k in range(5):
        y = 392 + 44 * k
        f.path(f"M0,{y} q300,{n(-8 + 16 * rnd(k, 5))} 600,0 t600,0", stroke=GRAIN, w=1.5, extra='stroke-opacity="0.45"')

    # left: the digital scale with the measuring cylinder, and a bottle
    f.add(f'<ellipse cx="190" cy="452" rx="150" ry="16" fill="{INK}" fill-opacity="0.18"/>')
    f.rect(52, 404, 276, 44, grad(f, "fy9m-h-scale", ALUMINIUM, METAL_EDGE), INK, 3, 10)
    f.rect(78, 414, 92, 24, INK, None, 2, 4)
    for k in range(3):                                         # display segments, no numerals
        f.rect(86 + 26 * k, 420, 18, 12, GOOD_LIGHT, None, 2, 2)
    f.circle(214, 426, 9, IRON, INK, 2); f.circle(248, 426, 9, IRON, INK, 2)
    f.rect(64, 392, 252, 14, IRON, INK, 2.5, 4)                # the weighing plate
    # the measuring cylinder: foot, glass tube, liquid with a meniscus, scale marks
    f.rect(118, 376, 132, 16, GLASS, INK, 2.5, 4)
    f.rect(146, 128, 76, 250, GLASS, None, 0, 0, 'fill-opacity="0.85"')
    f.rect(148, 238, 72, 138, grad(f, "fy9m-h-liquid", WATER_LIGHT, WATER), None)
    f.path("M148,238 Q184,250 220,238", WHITE, extra='fill-opacity="0.6"')
    f.path("M146,378 V128 M222,128 V378", stroke=INK, w=3)
    f.path("M140,124 Q146,128 152,126 M216,126 Q222,128 228,124", stroke=INK, w=2.5)
    for k in range(13):
        y = 360 - 18 * k
        f.line(146, y, 146 + (22 if k % 5 == 0 else 13), y, INK, 2)
    f.line(160, 150, 160, 370, WHITE, 4, cap="round")
    # the bottle
    f.path("M330,360 V250 Q330,226 350,214 V180 H378 V214 Q398,226 398,250 V360 Z", grad(f, "fy9m-h-bottle", HEAT_LIGHT, HEAT), INK, 3)
    f.rect(346, 166, 36, 16, IRON, INK, 2.5, 3)
    f.rect(336, 268, 56, 52, SAND_LIGHT, INK, 2, 4)
    f.line(346, 284, 382, 284, MUTED, 3, cap="round"); f.line(346, 300, 372, 300, MUTED, 3, cap="round")

    # middle: the open notebook, a table on the left page and a graph on the right page
    f.add(f'<path d="M444,402 L956,402 L968,560 L432,560 Z" fill="{INK}" fill-opacity="0.18"/>')
    f.path("M440,386 L696,396 L696,548 L428,544 Z", WHITE, INK, 2.5)
    f.path("M696,396 L952,386 L964,544 L696,548 Z", WHITE, INK, 2.5)
    f.line(696, 396, 696, 548, RULE, 3)
    for k in range(6):                                         # the table: rows and one column rule
        y = 418 + 22 * k
        f.line(456, y, 680, y + 2, RULE, 2)
    f.line(560, 410, 560, 534, RULE, 2)
    for k in range(5):
        y = 429 + 22 * k
        f.line(472, y, 472 + 40 + 12 * rnd(k, 2), y, MUTED, 3, cap="round")
        f.line(580, y + 1, 580 + 50 + 20 * rnd(k, 4), y + 1, COLD, 3, cap="round")
    # the graph on the right page
    gx0, gy0 = 724, 528
    for k in range(1, 10):
        f.line(gx0 + 22 * k, 412, gx0 + 22 * k, gy0, COLD_LIGHT, 1.5)
    for k in range(1, 6):
        f.line(gx0, gy0 - 22 * k, gx0 + 214, gy0 - 22 * k, COLD_LIGHT, 1.5)
    f.arrow(gx0, gy0, gx0 + 222, gy0, INK, 2.5, 11)
    f.arrow(gx0, gy0, gx0, 404, INK, 2.5, 11)
    f.line(gx0 + 6, gy0 - 14, gx0 + 206, gy0 - 108, HOT, 3.5, cap="round")
    for k, (u, d) in enumerate(((0.12, 5), (0.27, -6), (0.42, 4), (0.58, -5), (0.73, 6), (0.88, -3))):
        x = gx0 + 6 + u * 200; y = gy0 - 14 - u * 94 + d
        f.line(x, y - 13, x, y + 13, COLD, 2.5); f.line(x - 5, y - 13, x + 5, y - 13, COLD, 2.5); f.line(x - 5, y + 13, x + 5, y + 13, COLD, 2.5)
        f.circle(x, y, 5.5, COLD, WHITE, 2)
    # a pencil across the notebook
    f.add(f'<g transform="translate(640,568) rotate(-8)"><rect x="-150" y="-9" width="230" height="18" fill="{HEAT_LIGHT}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="-168" y="-9" width="18" height="18" rx="4" fill="{HOT_LIGHT}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M80,-9 L110,0 L80,9 Z" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="2"/><path d="M101,-3 L110,0 L101,3 Z" fill="{INK}"/></g>')

    # right: a ruler lying on the bench and a stopwatch
    f.add(f'<g transform="translate(1062,500) rotate(-14)"><rect x="-120" y="-20" width="240" height="40" rx="4" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="2.5"/>'
          + "".join(f'<line x1="{-108 + 12 * k}" y1="-20" x2="{-108 + 12 * k}" y2="{-6 if k % 5 else 2}" stroke="{INK}" stroke-width="2"/>' for k in range(19))
          + "</g>")
    f.add(f'<ellipse cx="1060" cy="404" rx="70" ry="12" fill="{INK}" fill-opacity="0.18"/>')
    H.stopwatch(f, 1060, 320, 76, 0.18)
    return f.svg()


# ---- the situation pictures of the recognition chart (work queue 44.7): the same kit and card in every FY9 unit ----------------
# A picture is drawn in its own frame of PW x PH figure units, local coordinates; symbols only (no words), vectors with an
# overline, force red and solid, velocity blue and acceleration orange with an open head (scripts/fbd.py conventions), and
# a quantity is always named by its label, never by its colour alone.
import math
from fbd import FORCE, VELOCITY, ACCEL
PW, PH, S, FLOOR = 322, 74, 1.6, "#fbfaf6"      # the frame, the local height of a picture and its scale (144 x 74 local units)
PHF = round(PH * S) + 8


def _pic(f, x, y, draw):
    """The picture's frame, the whole width of the card; the picture is drawn 144 x 74 local units, scaled by S and centred."""
    f.rect(x, y, PW, PHF, FLOOR, RULE, 1.5, 8)
    f.add(f'<g transform="translate({n(x + (PW - 144 * S) / 2)},{n(y + 4)}) scale({S})">'); draw(f); f.add("</g>")


def _t(f, x, y, tex, col=INK, anchor="middle", w=None):
    return f.tex(x, y, tex, anchor, col, size=11, w=w)


def _arr(f, x1, y1, x2, y2, col=FORCE, kind="force"):
    """A force (solid head) or a velocity or acceleration (open head) from (x1, y1) to the tip (x2, y2)."""
    if kind == "force": return f.arrow(x1, y1, x2, y2, col, 2.5, 8)
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, 2)
    for s in (1, -1):
        f.line(x2, y2, x2 - 8 * ux - s * 4.5 * uy, y2 - 8 * uy + s * 4.5 * ux, col, 2, cap="round")


def _floor(f, y, rough=False, x0=8, x1=136):
    f.line(x0, y, x1, y, INK, 2.5, cap="round")
    if rough:
        for x in range(x0 + 4, x1 - 4, 9): f.line(x, y + 1, x - 5, y + 7, MUTED, 1.5, cap="round")


def _box(f, cx, yb, w=28, h=20, fill=SAND_LIGHT):
    f.rect(cx - w / 2, yb - h, w, h, fill, "#a97a35", 2, 2)


def _dim(f, x1, x2, y, tex, col=INK, label_dy=9):
    """A dimension line with ticks between x1 and x2 at height y, its label under it."""
    f.line(x1, y, x2, y, col, 1.5)
    for x in (x1, x2): f.line(x, y - 4, x, y + 4, col, 1.5)
    _t(f, (x1 + x2) / 2, y + label_dy, tex, col)


def _axes(f, x0, y0, x1, y1, xl, yl):
    """Two axes from the origin (x0, y0) to their ends (x1 right, y1 up), each named at its tip."""
    _arr(f, x0, y0, x1, y0, INK, "motion"); _arr(f, x0, y0, x0, y1, INK, "motion")
    _t(f, x1 - 1, y0 + 9, xl, INK, "end"); _t(f, x0 + 5, y1 - 2, yl, INK, "start")


def _layout(rows, top=98, gap=14):
    """The top and height of each card; a row is (sign, choice lines, law, pill width, picture, wide); `wide` puts the law's pill on a row of its own under the choice."""
    hs = []
    for r in rows:
        body = max(1, len(r[1])) * 22 + (30 if r[5] else 0)
        hs.append(46 + body + 6 + PHF + 8)
    ys = [top + sum(hs[:k]) + gap * k for k in range(len(rows))]
    return ys, hs, ys[-1] + hs[-1] + 8


def _cards(f, rows, ys, hs, x0=30, x1=372):
    """One card per sign: the sign on top, then the choice and the law's pill, and under them the situation picture the width of the card."""
    for (sign, choice, law, pw, pic, wide), y, h in zip(rows, ys, hs):
        f.line(14, y + h / 2, x0, y + h / 2, RULE, 3)
        f.rect(x0, y, x1 - x0, h, WHITE, MUTED, 2, 10)
        f.tex(x0 + 14, y + 22, sign, "start", INK, size=19, w=x1 - x0 - 28)
        f.line(x0 + 10, y + 40, x1 - 10, y + 40, RULE_LIGHT, 1.5)
        for k, c in enumerate(choice): f.tex(x0 + 14, y + 56 + 22 * k, c, "start", MUTED, size=17, w=168)
        body = max(1, len(choice)) * 22 + (30 if wide else 0)
        py = y + 56 + 22 * len(choice) + 6 if wide else y + 56
        px = x0 + 14 if wide else x1 - 10 - pw
        f.rect(px, py - 12, pw, 24, ACCENT, ACCENT, 2, 8)
        f.tex(px + pw / 2, py + 1, law, "middle", WHITE, size=17, w=pw - 8)
        _pic(f, x0 + 10, y + 46 + body + 6, pic)


def _nl(f, y=50):
    _arr(f, 8, y, 138, y, INK, "motion")


def _dots(f, xs, y=44, col=COLD):
    for x in xs: f.circle(x, y, 3.8, col, INK, 1.5)


MEAS = (44, 56, 62, 70, 78, 92)


def _da_toisto(f):
    _nl(f, 54); _dots(f, MEAS, 44)
    xm = sum(MEAS) / len(MEAS)
    f.line(xm, 18, xm, 58, HEAT, 2, "4 3"); _t(f, xm, 10, r"\bar{x}", HEAT)


def _da_suhteellinen(f):
    f.rect(14, 34, 96, 16, COLD_LIGHT, INK, 2, 2); _t(f, 62, 42, r"\bar{x}", INK)
    f.line(96, 20, 124, 20, HEAT, 2.5); f.line(96, 15, 96, 25, HEAT, 2.5); f.line(124, 15, 124, 25, HEAT, 2.5)
    _t(f, 110, 8, r"\Delta x", HEAT)


def _da_karkea(f):
    _nl(f, 54); _dots(f, (50, 58, 62, 68, 74), 44); _dots(f, (122,), 44, HEAT_LIGHT)
    f.circle(122, 44, 9, "none", HEAT, 1.8)


def _da_systemaattinen(f):
    _nl(f, 54); _dots(f, (70, 76, 82, 90, 96), 44)
    f.line(36, 18, 36, 58, INK, 2, "4 3"); _t(f, 36, 10, r"x_0", INK)
    _arr(f, 38, 28, 80, 28, HEAT, "motion")


PTS = ((30, 50), (46, 44), (60, 40), (74, 30), (90, 28), (104, 18), (118, 14))


def _scatter(f, xl=r"x", yl=r"y", line=True):
    _axes(f, 20, 62, 134, 6, xl, yl)
    if line: f.line(20, 56, 128, 10, COLD, 2.2)
    for x, y in PTS: f.circle(x, y + 2, 3.2, WHITE, INK, 1.8)


def _da_suora(f): _scatter(f)


def _da_kulmakerroin(f):
    _scatter(f)
    f.line(30, 52, 118, 52, INK, 1.5, "4 3"); f.line(118, 52, 118, 14, INK, 1.5, "4 3")
    _t(f, 74, 43, r"\Delta x", INK, "middle", 18); _t(f, 124, 34, r"\Delta y", INK, "start", 18)


def _da_aariviivat(f):
    for x, y in PTS: f.line(x, y - 3, x, y + 7, INK, 1.5); f.line(x - 2, y - 3, x + 2, y - 3, INK, 1.5); f.line(x - 2, y + 7, x + 2, y + 7, INK, 1.5)
    _scatter(f, line=False)                                                        # the error bars ±5: the steepest and the gentlest line through all of them
    f.line(20, 62.0, 126, 7.0, COLD, 2, "5 3"); f.line(20, 50.0, 126, 18.5, HEAT, 2, "5 3")
    _t(f, 130, 6, r"k_1", COLD, "start", 14); _t(f, 130, 22, r"k_2", HEAT, "start", 14)


def _da_st2(f):
    _axes(f, 20, 62, 134, 6, r"t^2", r"s")
    f.line(20, 62, 126, 12, COLD, 2.2)
    for x, y in ((32, 56), (50, 46), (68, 38), (86, 29), (104, 20), (118, 15)): f.circle(x, y, 3.2, WHITE, INK, 1.8)


def _da_vaihtelu(f):
    _nl(f, 54); _dots(f, MEAS, 44)
    for x in (44, 92): f.line(x, 22, x, 40, MUTED, 1.5, "3 3")
    f.line(44, 20, 92, 20, INK, 1.5); f.line(44, 15, 44, 25, INK, 1.5); f.line(92, 15, 92, 25, INK, 1.5); _t(f, 68, 8, r"2\Delta x", INK)


def _da_tulos(f):
    _nl(f, 54); f.circle(68, 40, 4.5, HEAT, INK, 1.5)
    f.line(40, 40, 96, 40, HEAT, 2.5); f.line(40, 34, 40, 46, HEAT, 2.5); f.line(96, 34, 96, 46, HEAT, 2.5)
    _t(f, 68, 22, r"\bar{x} \pm \Delta x", INK, "middle", 70)


def _da_origo(f):
    _axes(f, 20, 62, 134, 6, r"x", r"y")
    f.line(20, 62, 128, 20, MUTED, 1.8, "5 3")
    f.line(20, 46, 128, 8, COLD, 2.2)
    for x, y in ((34, 44), (56, 35), (80, 27), (104, 17), (120, 12)): f.circle(x, y + 1, 3.2, WHITE, INK, 1.8)
    f.circle(20, 46, 3.5, HEAT, INK, 1.5); _t(f, 28, 52, r"b", HEAT, "start", 8)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words: the sign on top, the choice it leads to and, as the result in a pill in the
    site's dark green, the method (no list of formulas), and under them a picture of the sign (work queue 44.7, teacher
    2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own). Stacked for a phone:
    a spine down the left from the start box."""
    rows = [
        (r"\text{toistettu mittaus}", [r"\to\ \text{paras arvio}"], r"\bar{x} \pm \Delta x", 110, _da_toisto, False),
        (r"\text{kuinka suuri virhe on}", [r"\to\ \text{suhteellinen}"], r"\varepsilon = \Delta x/\bar{x}", 140, _da_suhteellinen, False),
        (r"\text{yksi poikkeava tulos}", [r"\to\ \text{tarkista}"], r"\text{karkea virhe}", 130, _da_karkea, False),
        (r"\text{poikkeama aina samaan suuntaan}", [r"\to\ \text{etsi syy}"], r"\text{systemaattinen}", 140, _da_systemaattinen, False),
        (r"\text{pisteet asettuvat suoralle}", [r"\to\ \text{sovita suora}"], r"y = kx + b", 100, _da_suora, False),
        (r"\text{kysytään kuvaajan jyrkkyyttä}", [r"\to\ \text{kaukaiset pisteet}"], r"k = \Delta y/\Delta x", 120, _da_kulmakerroin, False),
        (r"\text{kulmakertoimen epävarmuus}", [r"\to\ \Delta k"], r"\text{ääriviivat}", 110, _da_aariviivat, False),
        (r"\text{pisteet muodostavat käyrän}", [r"\to\ \text{uusi suure}"], r"s\ \text{vs.}\ t^2", 100, _da_st2, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9m-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan menetelmän?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{mitä aineisto antaa, mitä kysytään?}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä menetelmää käytän? Katso, mitä tehtävä antaa ja mitä siinä kysytään. Jokaisen tunnusmerkin alla on kuva. '
               'Toistettu mittaus: paras arvio on keskiarvo ja hajonta on vaihteluvälin puolikas, tulos on keskiarvo plus miinus epävarmuus. Kuvassa mittaustulokset ovat lukusuoralla ja keskiarvo on katkoviivalla. '
               'Kuinka suuri virhe on: suhteellinen epävarmuus on epävarmuus jaettuna keskiarvolla. Kuvassa keskiarvoa kuvaavan palkin päässä on epävarmuuden delta x väli. '
               'Yksi poikkeava tulos: karkea virhe, tarkista tulos äläkä poista sitä perustelematta. Kuvassa yksi tulos on kaukana muista ja merkitty ympyrällä. '
               'Poikkeama aina samaan suuntaan: systemaattinen virhe, toisto ei poista sitä. Kuvassa kaikki tulokset ovat samalla puolella oikeaa arvoa x nolla. '
               'Pisteet asettuvat suoralle: sovita suora, y on k x plus b. Kuvassa mittauspisteet ovat lähellä suoraa kuvaajassa. '
               'Kysytään kuvaajan jyrkkyyttä: kulmakerroin luetaan suoran kahdesta kaukana toisistaan olevasta pisteestä, k on delta y jaettuna delta x:llä. Kuvassa on suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta x ja delta y. '
               'Kulmakertoimen epävarmuus: piirrä ääriviivat, epävarmuus on suurimman ja pienimmän kulmakertoimen erotuksen puolikas. Kuvassa pisteiden epävarmuusjanojen kautta kulkee kaksi suoraa, jyrkin k yksi ja loivin k kaksi. '
               'Pisteet muodostavat käyrän: muuta akselin suuretta, esimerkiksi matka ajan neliön funktiona, jolloin kuvaaja on suora. Kuvassa on matka s ajan neliön t toiseen funktiona suorana.')


def anatomia():
    """The parts of a fitted graph: points with uncertainty bars, the fitted line, the steepest and the shallowest line,
    the slope read from two far-apart points of the line, and the intercept on the vertical axis."""
    (k_hi, b_hi), (k_lo, b_lo) = _extreme_lines()
    f = Fig("fy9m-anatomia", 410, "Kuvaaja mittakaavassa, keksitty esimerkkiaineisto: veden lämpötila θ celsiusasteina ajan t funktiona "
            f"minuutteina. Kuusi mittauspistettä hetkillä 1–6 min, jokaisella pystysuora epävarmuusjana ±1 °C. Pisteiden lomaan on sovitettu "
            f"yhtenäinen suora θ = {f'{HEAT_K:.1f}'.replace('.', ',')} °C/min · t + {HEAT_B:.0f} °C, ja katkoviivoina ovat jyrkin ja loivin suora, jotka "
            "vielä kulkevat kaikkien janojen kautta. Suoralle on piirretty kolmio kaukana toisistaan olevien pisteiden t = 1 min ja t = 6 min "
            "väliin: vaakasivu on Δt ja pystysivu Δθ, ja kulmakerroin on k = Δθ/Δt. Suora leikkaa pystyakselin kohdassa b, joka on alkulämpötila. "
            "Oikeassa alakulmassa on selite: katkoviiva tarkoittaa jyrkintä ja loivinta suoraa.", size=27)
    ax = Axes(f, (84, 356), (462, 60), x=(0, 7), y=(0, 60), xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[15, 30, 45, 60],
              xlabel=r"t\ (\text{min})", ylabel=r"\theta\ (^\circ\text{C})")
    ax.line([(0, b_hi), (6.6, b_hi + 6.6 * k_hi)], MUTED, 2, dash="8 6")
    ax.line([(0, b_lo), (7, b_lo + 7 * k_lo)], MUTED, 2, dash="8 6")
    ax.line([(0, HEAT_B), (6.9, HEAT_B + 6.9 * HEAT_K)], INK, 3)
    # the slope triangle between t = 1 min and t = 6 min on the fitted line
    y1, y2 = HEAT_B + HEAT_K, HEAT_B + 6 * HEAT_K
    f.line(ax.X(1), ax.Y(y1), ax.X(6), ax.Y(y1), HEAT, 2.5)
    f.line(ax.X(6), ax.Y(y1), ax.X(6), ax.Y(y2), HEAT, 2.5)
    for t, T in zip(HEAT_T, HEAT_TEMP):
        x, y0, y9 = ax.X(t), ax.Y(T - HEAT_DT), ax.Y(T + HEAT_DT)
        f.line(x, y0, x, y9, COLD, 2.5); f.line(x - 6, y0, x + 6, y0, COLD, 2.5); f.line(x - 6, y9, x + 6, y9, COLD, 2.5)
        ax.point(t, T, COLD)
    f.tex(ax.X(3.5), ax.Y(y1) + 22, r"\Delta t", "middle", HEAT)
    f.tex(ax.X(6) + 12, ax.Y((y1 + y2) / 2) + 26, r"\Delta \theta", "start", HEAT)
    f.tex(ax.X(3.2), ax.Y(52), r"k = \dfrac{\Delta \theta}{\Delta t}", "end", INK)
    f.circle(ax.X(0), ax.Y(HEAT_B), 9, "none", INK, 2)
    f.tex(ax.X(0) + 16, ax.Y(HEAT_B) + 14, "b", "start")
    lx, ly = ax.X(3.7), ax.Y(7)                                    # the legend in the empty lower right corner
    f.line(lx, ly, lx + 34, ly, MUTED, 2.5, "8 6")
    f.tex(lx + 42, ly, r"\text{jyrkin, loivin}", "start", MUTED)
    return f.svg()


def linearisointi():
    """The same cart data twice: s against t is a curve, s against t^2 a line through the origin with the slope a/2."""
    f = Fig("fy9m-linearisointi", 340, "Kaksi kuvaajaa samasta mallin aineistosta: levosta tasaisesti kiihtyvä vaunu, kiihtyvyys 0,50 m/s². "
            "Vasemmalla matka s metreinä ajan t funktiona: kuusi pistettä hetkillä 0,5–3,0 s asettuvat ylöspäin kaartuvalle käyrälle. "
            "Oikealla sama matka ajan neliön t² funktiona: pisteet ovat origon kautta kulkevalla suoralla, jonka kulmakerroin on "
            "puolet kiihtyvyydestä, 0,25 m/s².", size=27)
    left = Axes(f, (52, 284), (200, 60), x=(0, 3.5), y=(0, 2.5), xticks=[1, 2, 3], yticks=[1, 2],
                xlabel=r"t\ (\text{s})", ylabel=r"s\ (\text{m})", arrow_room=20)
    left.curve(lambda t: CART_A * t * t / 2, 0, 3.2, MUTED, 2, dash="7 6")
    for t, s in zip(CART_T, CART_S): left.point(t, s, COLD)
    right = Axes(f, (352, 284), (470, 60), x=(0, 10), y=(0, 2.5), xticks=[3, 6, 9], yticks=[1, 2],
                 xlabel=r"t^2\ (\text{s}^2)", ylabel=r"s\ (\text{m})", arrow_room=20)
    right.line([(0, 0), (9.8, CART_A * 9.8 / 2)], INK, 3)
    for t, s in zip(CART_T, CART_S): right.point(t * t, s, COLD)
    # the slope on one line, as in the text, at the end of the line in its colour and clear of the gridlines
    f.tex(right.X(10) + 10, right.Y(1.5), r"k = a/2", "start", INK)
    return f.svg()


# the skill path (Taitopolku): a cart rolling down a slope, a logger reads the position every 0,5 s (invented example data);
# s = 0,25 t^2 m, so v = 0,50 t m/s. The table of the text has the readings in cm, rounded to whole centimetres.
EX_T = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]                      # s
EX_S = [0.25 * t * t for t in EX_T]                              # m
EX_A = 0.50                                                     # m/s^2


def tangentti():
    """s(t) of the example cart with the tangent at t = 2,0 s and its slope triangle: the slope is the speed."""
    f = Fig("fy9m-tangentti", 340, "Kuvaaja mittakaavassa, keksitty esimerkkiaineisto: vaunun paikka s metreinä ajan t funktiona sekunteina. "
            "Seitsemän mittauspistettä hetkillä 0–3,0 s asettuu ylöspäin kaartuvalle käyrälle. Hetkeen t = 2,0 s on piirretty käyrän tangentti, "
            "joka kulkee pisteiden (1,0 s; 0,00 m) ja (3,0 s; 2,00 m) kautta. Tangentin alle on piirretty kolmio: vaakasivu Δt = 2,0 s ja "
            "pystysivu Δs = 2,00 m. Tangentin kulmakerroin Δs/Δt = 1,0 m/s on vaunun nopeus hetkellä 2,0 s.", size=27)
    ax = Axes(f, (84, 284), (440, 52), x=(0, 3.5), y=(0, 2.5), xticks=[1, 2, 3], yticks=[1, 2],
              xlabel=r"t\ (\text{s})", ylabel=r"s\ (\text{m})")
    ax.curve(lambda t: 0.25 * t * t, 0, 3.3, MUTED, 2, dash="7 6")
    ax.line([(1.0, 0.0), (3.3, 2.3)], INK, 3)
    f.add(f'<circle cx="{n(ax.X(2.0))}" cy="{n(ax.Y(1.0))}" r="9" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    f.line(ax.X(1), ax.Y(0), ax.X(3), ax.Y(0), GOOD, 2.5)
    f.line(ax.X(3), ax.Y(0), ax.X(3), ax.Y(2), GOOD, 2.5)
    for t, s in zip(EX_T, EX_S): ax.point(t, s, COLD)
    f.tex(ax.X(2), ax.Y(0) - 16, r"\Delta t = " + fi(2.0, 1) + r"\,\text{s}", "middle", GOOD)
    f.tex(ax.X(3) + 12, ax.Y(1.0), r"\Delta s = " + fi(2.0, 2) + r"\,\text{m}", "start", GOOD)
    f.tex(ax.X(0.25), ax.Y(2.05), r"v = \dfrac{\Delta s}{\Delta t} = " + fi(1.0, 1) + r"\,\text{m/s}", "start", INK, bg=True)
    return f.svg()


def pinta_ala():
    """v(t) of the example cart: the area under the line from 0 to 3,0 s is the distance travelled."""
    f = Fig("fy9m-pinta-ala", 340, "Kuvaaja mittakaavassa, keksitty esimerkkiaineisto: vaunun nopeus v metreinä sekunnissa ajan t funktiona sekunteina. "
            "Nopeus kasvaa tasaisesti origosta suoraa pitkin arvoon 1,5 m/s hetkellä 3,0 s. Suoran ja vaaka-akselin välinen kolmio hetkien 0 ja 3,0 s välillä "
            "on väritetty: sen pinta-ala, puolet kannasta 3,0 s ja korkeudesta 1,5 m/s, on 2,25 m eli vaunun kulkema matka.", size=27)
    ax = Axes(f, (84, 284), (440, 52), x=(0, 3.5), y=(0, 2.5), xticks=[1, 2, 3], yticks=[0.5, 1.0, 1.5, 2.0],
              xlabel=r"t\ (\text{s})", ylabel=r"v\ (\text{m/s})")
    ax.area([(0, 0), (3, 0), (3, EX_A * 3)], GOOD_LIGHT, 0.9)
    ax.line([(0, 0), (3.3, EX_A * 3.3)], INK, 3)
    f.tex(ax.X(0.25), ax.Y(2.3), r"s = \tfrac{1}{2} \cdot " + fi(3.0, 1) + r"\,\text{s} \cdot " + fi(1.5, 1) + r"\,\text{m/s}", "start", INK, bg=True)
    f.tex(ax.X(0.25), ax.Y(1.8), r"= " + fi(2.25, 2) + r"\,\text{m}", "start", INK, bg=True)
    f.tex(ax.X(3) + 12, ax.Y(0.75), fi(1.5, 1) + r"\,\text{m/s}", "start", GOOD)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "anatomia": anatomia, "linearisointi": linearisointi, "tangentti": tangentti, "pinta-ala": pinta_ala}
