"""Figures of the FY9 unit fy9-ympyraliike (scripts/figlib.py, fbd.py, herolib.py); `python3 scripts/units.py figures
fy9-ympyraliike` writes them into content/fi/units/fy9-ympyraliike/unit.md. The unit is Finnish, so the decimal sign is
a comma.

hero        the Why scene: a winter twilight, a red wooden house with a satellite dish on its gable pointing low into the
            sky at a television satellite on the geostationary arc (no text, no people)
kartta      the concept map of the review: the force diagram and Newton's second law first, then three branches
            (equilibrium, circular motion, gravitation and satellites), each with its three laws
geo         the hook answered to scale, seen from above the North Pole: the Earth and the geostationary orbit (radii in
            the ratio 6,6), the satellite with its velocity and the gravitational force, the dish's line of sight, and the
            same line 6 h later turned with the Earth
tilanteet   three force diagrams for the Kaava section: a plank on two supports (at rest), a car at the top of a bump
            and a satellite (only gravity), each with what the forces add up to
kaarre      the car in a flat curve for "Johda itse", seen from behind: the weight, the normal force and the static
            friction towards the centre of the curve, the acceleration towards the centre, the velocity into the page
"""
import math
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, SAND_DARK, HEAT_LIGHT, HEAT, HOT,
                    COLD, COLD_LIGHT, ICE, IRON, ALUMINIUM, METAL_EDGE, COPPER, n)
from fbd import FBD, ground, VELOCITY
import herolib as H

figlib.set_language({}, ",")

# the hook (computed here and quoted in unit.md and inquiry.json)
GM = 6.674e-11 * 5.97e24                 # m^3/s^2, the Earth
R_E = 6371e3                             # m
T_GEO = 23 * 3600 + 56 * 60              # s, one turn of the Earth (23 h 56 min)
R_GEO = (GM * T_GEO ** 2 / (4 * math.pi ** 2)) ** (1 / 3)   # 42 157 km
V_GEO = 2 * math.pi * R_GEO / T_GEO                          # 3074 m/s


def _satellite(f, cx, cy, s=1.0, panel=COLD, body=SAND_DARK):
    """A small communications satellite: a box body with a dish, two long solar panels with cell lines."""
    for sgn in (-1, 1):
        x0 = cx + sgn * 16 * s
        x1 = cx + sgn * 92 * s
        f.line(x0, cy, x0 + sgn * 10 * s, cy, METAL_EDGE, 3 * s)
        f.rect(min(x0 + sgn * 10 * s, x1), cy - 13 * s, 66 * s, 26 * s, panel, INK, 2 * s)
        for k in range(1, 4):
            xx = min(x0 + sgn * 10 * s, x1) + k * 16.5 * s
            f.line(xx, cy - 13 * s, xx, cy + 13 * s, COLD_LIGHT, 1.2 * s)
        f.line(min(x0 + sgn * 10 * s, x1), cy, max(x0 + sgn * 10 * s, x1), cy, COLD_LIGHT, 1.2 * s)
    f.rect(cx - 16 * s, cy - 18 * s, 32 * s, 36 * s, body, INK, 2 * s, 3 * s)
    f.add(f'<ellipse cx="{n(cx)}" cy="{n(cy + 26 * s)}" rx="{n(14 * s)}" ry="{n(6 * s)}" fill="{WHITE}" stroke="{INK}" stroke-width="{n(1.5 * s)}"/>')
    f.line(cx, cy + 18 * s, cx, cy + 22 * s, INK, 1.5 * s)


def hero():
    """Winter twilight in the Finnish countryside: a red wooden house with snow on its roof, a satellite dish on the
    gable aimed low up to the left, its faint dashed line of sight reaching a satellite on a dashed arc across the
    sky (the geostationary belt); stars, a dark forest edge, snow banks and spruces."""
    f = H.hero("fy9yl-hero", "Kuvitus: talvinen iltahämärä maaseudulla. Keskellä on punainen puutalo, jonka katolla on lunta ja "
               "ikkunoissa valoa. Talon päätyseinässä on lautasantenni, joka on suunnattu matalalle vasemmalle taivaalle. Antennista "
               "lähtee himmeä katkoviiva taivaalla olevaan televisiosatelliittiin, jolla on kaksi aurinkopaneelia. Satelliitti on "
               "taivaan poikki kulkevalla katkoviivakaarella. Taivaalla on tähtiä, taustalla metsän reuna ja edessä lumipenkkoja ja kuusia.")
    f.defs_add('<linearGradient id="fy9yl-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22406a"/>'
               '<stop offset="0.62" stop-color="#6f93bb"/><stop offset="1" stop-color="#f3d7b4"/></linearGradient>')
    f.rect(0, 0, 1200, 600, "url(#fy9yl-sky)")
    for k in range(60):
        x, y = H.rnd(k, 3) * 1200, H.rnd(k + 300, 3) * 250
        f.add(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(1 + 1.4 * H.rnd(k + 700, 3))}" fill="{WHITE}" fill-opacity="{0.45 + 0.5 * H.rnd(k + 90, 3):.2f}"/>')
    # the geostationary belt as an arc across the sky, the satellite on it
    f.path("M40,300 Q600,40 1160,300", "none", WHITE, 2, extra='stroke-dasharray="3 10" stroke-opacity="0.55" stroke-linecap="round"')
    sx, sy = 430, 196
    _satellite(f, sx, sy, 1.0)
    # forest edge and snow
    H.forest(f, 430, 60, 36, "#24394e", seed=4, depth=30)
    H.forest(f, 446, 46, 30, "#2c4a5f", seed=8, depth=24)
    f.path("M0,452 Q300,440 600,450 T1200,446 V600 H0 Z", "#eef3f8")
    f.path("M0,540 Q360,526 720,540 T1200,534 V600 H0 Z", "#dfe8f0")
    # the house
    hx, hb, hw, hh = 560, 506, 300, 150
    H.red_house(f, hx, hb, hw, hh, snow=True)
    for k in range(int((hw - 40) / 70)):                                  # warm light in the windows
        wx = hx + 30 + k * 70
        f.rect(wx + 3, hb - hh * 0.72 + 3, 34, hh * 0.4 - 6, HEAT_LIGHT)
        f.line(wx + 20, hb - hh * 0.72, wx + 20, hb - hh * 0.32, WHITE, 3)
        f.rect(wx, hb - hh * 0.72, 40, hh * 0.4, "none", INK, 2)
    f.rect(hx + hw - 66, hb - 92, 40, 92, "#7a2a20", INK, 2.5)             # the door
    f.rect(hx + hw - 66, hb - 8, 40, 8, WHITE)
    # the dish on the left gable wall, pointing up-left at the satellite
    mx, my = hx + 40, hb - hh + 26                                         # the wall mount
    f.rect(mx - 6, my - 6, 12, 26, IRON, INK, 2)
    f.line(mx, my, mx - 34, my - 18, IRON, 5, cap="round")                 # the arm
    dx, dy = mx - 46, my - 30                                              # the dish centre
    ang = math.degrees(math.atan2(sy - dy, sx - dx))                       # the aim
    f.line(dx, dy, sx + 4, sy + 30, WHITE, 2, dash="4 10")
    f.add(f'<ellipse cx="{n(dx)}" cy="{n(dy)}" rx="{n(13)}" ry="{n(34)}" fill="{WHITE}" stroke="{INK}" stroke-width="2.5" '
          f'transform="rotate({n(ang)} {n(dx)} {n(dy)})"/>')
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    f.line(dx - 20 * uy, dy + 20 * ux, dx + 44 * ux, dy + 44 * uy, INK, 2.5)   # the feed arm
    f.rect(dx + 44 * ux - 6, dy + 44 * uy - 6, 12, 12, ALUMINIUM, INK, 2, 2)   # the LNB
    # snow banks and spruces in front
    f.path("M0,560 Q120,520 260,548 Q360,568 430,600 H0 Z", WHITE)
    f.path("M900,600 Q980,552 1080,560 Q1150,566 1200,548 V600 Z", WHITE)
    for x, h, c in ((110, 230, "#2b6a3e"), (220, 170, "#2f5a41"), (1000, 200, "#2b6a3e"), (1110, 250, "#2f5a41")):
        H.spruce(f, x, 556, h, c)
    return f.svg()


ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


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


def _yl_momentit(f):
    f.rect(10, 30, 124, 6, SAND_LIGHT, "#a97a35", 2, 1)
    f.path("M62,36 L50,54 L74,54 Z", "#a97a35", INK, 2)
    f.circle(62, 33, 3.5, INK)
    for cx, w in ((38, 22), (110, 14)): f.rect(cx - w / 2, 18, w, 12, WHITE, MUTED, 2, 2)
    _arr(f, 38, 24, 38, 50); _t(f, 33, 46, r"\overline{G}_1", FORCE, "end")
    _arr(f, 110, 24, 110, 37); _t(f, 120, 45, r"\overline{G}_2", FORCE)
    _dim(f, 38, 62, 57, r"r_1", MUTED, 9); _dim(f, 62, 110, 57, r"r_2", MUTED, 9)


def _yl_orbit(f, cx=50, cy=37, r=26, ang=-50, labels=True):
    f.circle(cx, cy, r, "none", RULE, 1.8)
    a = math.radians(ang); px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    return px, py, a


def _yl_ympyrarata(f):
    cx, cy, r = 58, 37, 26
    px, py, a = _yl_orbit(f, cx, cy, r, -40)
    f.circle(cx, cy, 2, MUTED)
    f.circle(px, py, 6, SAND, "#a97a35", 2)
    tx, ty = -math.sin(a), math.cos(a)
    _arr(f, px, py, px + 30 * tx, py + 30 * ty, VELOCITY, "motion"); _t(f, px + 36 * tx + 4, py + 36 * ty - 4, r"\overline{v}", VELOCITY, "start")
    ux, uy = (cx - px) / r, (cy - py) / r
    _arr(f, px, py, px + 20 * ux, py + 20 * uy, ACCEL, "motion"); _t(f, px + 14 * ux - 12, py + 24 * uy, r"\overline{a}_\text{n}", ACCEL, "end")
    f.line(cx, cy, px, py, MUTED, 1.2, "3 3"); _t(f, cx - 6, cy + 14, r"r", INK)


def _yl_kulmanopeus(f):
    cx, cy, r = 54, 37, 26
    px, py, a = _yl_orbit(f, cx, cy, r, -30)
    f.line(cx, cy, px, py, INK, 1.8); f.circle(px, py, 5, SAND, "#a97a35", 2); f.circle(cx, cy, 2, INK)
    f.path(f"M{n(cx + 12)},{n(cy)} A12,12 0 0 0 {n(cx + 12 * math.cos(a))},{n(cy + 12 * math.sin(a))}", "none", INK, 1.5)
    _t(f, cx + 22, cy + 2, r"\omega", INK, "start", 8); _t(f, cx + 8, cy - 22, r"r", INK)
    tx, ty = -math.sin(a), math.cos(a)
    _arr(f, px, py, px + 28 * tx, py + 28 * ty, VELOCITY, "motion"); _t(f, px + 36 * tx, py + 36 * ty - 2, r"\overline{v}", VELOCITY, "start")


def _yl_voima(f):
    cx, cy, r = 58, 37, 26
    px, py, a = _yl_orbit(f, cx, cy, r, 180)
    f.line(cx, cy, px, py, MUTED, 1.2, "3 3"); f.circle(cx, cy, 2, MUTED)
    f.line(px, py, cx, cy, MUTED, 1.2)
    f.circle(px, py, 6, SAND, "#a97a35", 2)
    _arr(f, px + 6, py, px + 22, py, FORCE); _t(f, px + 16, py + 12, r"\overline{T}", FORCE)
    _arr(f, px, py - 6, px, py - 24, VELOCITY, "motion"); _t(f, px + 8, py - 22, r"\overline{v}", VELOCITY, "start")
    _t(f, 118, 37, r"\Sigma\overline{F}", FORCE, "middle", 30)


def _yl_kaarre(f):
    cx, cy, r = 20, 44, 52
    f.path(f"M{cx + r * math.cos(math.radians(-60))},{cy + r * math.sin(math.radians(-60))} A{r},{r} 0 0 1 {cx + r * math.cos(math.radians(-10))},{cy + r * math.sin(math.radians(-10))}", "none", INK, 3)
    f.path(f"M{cx + (r - 14) * math.cos(math.radians(-60))},{cy + (r - 14) * math.sin(math.radians(-60))} A{r - 14},{r - 14} 0 0 1 {cx + (r - 14) * math.cos(math.radians(-10))},{cy + (r - 14) * math.sin(math.radians(-10))}", "none", INK, 3)
    px, py = cx + (r - 7) * math.cos(math.radians(-35)), cy + (r - 7) * math.sin(math.radians(-35))
    f.rect(px - 9, py - 6, 18, 12, "#adb5bd", INK, 2, 3)
    _arr(f, px, py, px - 24, py + 12, FORCE); _t(f, px - 34, py + 6, r"\overline{F}", FORCE, "end", 8)
    _arr(f, px + 6, py - 6, px + 30, py + 2, VELOCITY, "motion"); _t(f, px + 36, py - 4, r"\overline{v}", VELOCITY, "start")


def _yl_gravitaatio(f):
    f.circle(30, 37, 16, "#cfe5f5", INK, 2); f.circle(110, 37, 8, SAND, "#a97a35", 2)
    _t(f, 30, 37, r"M", INK, "middle", 8); _t(f, 110, 54, r"m", INK)
    _arr(f, 46, 37, 62, 37); _arr(f, 102, 37, 86, 37)
    _t(f, 54, 24, r"\overline{F}_\text{g}", FORCE, "middle", 22)
    _dim(f, 30, 110, 66, r"r", INK, 0)


def _yl_paino(f):
    f.circle(72, 52, 20, "#cfe5f5", INK, 2)
    f.rect(63, 20, 18, 12, SAND, "#a97a35", 2, 2)
    _arr(f, 72, 26, 72, 46); _t(f, 80, 40, r"\overline{G}", FORCE, "start")
    _t(f, 72, 8, r"m", INK, "middle", 8)
    f.line(72, 52, 92, 52, MUTED, 1.2, "3 3"); _t(f, 84, 61, r"r", INK, "middle", 8)
    _t(f, 56, 62, r"M", INK, "middle", 8)


def _yl_satelliitti(f):
    f.circle(72, 37, 11, "#cfe5f5", INK, 2); f.circle(72, 37, 28, "none", RULE, 1.8)
    f.rect(96, 32, 10, 10, "#adb5bd", INK, 2, 1)
    _arr(f, 96, 37, 84, 37); _t(f, 90, 50, r"\overline{F}_\text{g}", FORCE, "middle", 22)
    _arr(f, 101, 31, 101, 12, VELOCITY, "motion"); _t(f, 108, 16, r"\overline{v}", VELOCITY, "start")
    _t(f, 72, 37, r"M", INK, "middle", 8)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign
    (work queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{tanko pysyy paikallaan}", [r"\to\ \text{myös momentit}"], r"\Sigma M = 0", 100, _yl_momentit, False),
        (r"\text{ympyrärata}", [r"\to\ \text{normaalikiihtyvyys}"], r"a_\text{n} = v^2/r", 116, _yl_ympyrarata, False),
        (r"\text{kulmanopeus annettu}", [r"\to\ \text{ratanopeus}"], r"v = \omega r", 100, _yl_kulmanopeus, False),
        (r"\text{mikä voima kaartaa rataa?}", [r"\to\ \text{voimien summa}"], r"\Sigma F = ma_\text{n}", 124, _yl_voima, False),
        (r"\text{kaarre tasaisella tiellä}", [r"\to\ \text{lepokitka kaartaa}"], r"F = mv^2/r", 124, _yl_kaarre, False),
        (r"\text{kaksi kappaletta vetää toisiaan}", [r"\to\ \text{gravitaatiolaki}"], r"F_\text{g} = \gamma Mm/r^2", 170, _yl_gravitaatio, True),
        (r"\text{putoamiskiihtyvyys kysytään}", [r"\to\ \text{paino on gravitaatiota}"], r"mg = \gamma Mm/r^2", 170, _yl_paino, True),
        (r"\text{satelliitti kiertää}", [r"\to\ \text{gravitaatio kaartaa}"], r"\gamma Mm/r^2 = mv^2/r", 200, _yl_satelliitti, True),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9yl-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{voimakuvio ensin, sitten tunnusmerkki}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä ensin voimakuvio ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. '
               'Tanko pysyy paikallaan: myös momenttien summa on nolla. Kuvassa lankku lepää tukipisteen päällä, painot G yksi ja G kaksi vaikuttavat kappaleisiin ja etäisyydet tukipisteestä r yksi ja r kaksi on merkitty. '
               'Ympyrärata: normaalikiihtyvyys on v toiseen jaettuna r:llä. Kuvassa kappale kiertää ympyrärataa, nopeus v on radan tangentin suuntainen ja normaalikiihtyvyys a n osoittaa kohti keskipistettä. '
               'Kulmanopeus annettu: ratanopeus on omega kertaa r. Kuvassa kappale kiertää kulmanopeudella omega etäisyydellä r keskipisteestä ja ratanopeus v on radan tangentin suuntainen. '
               'Mikä voima kaartaa rataa: voimien summa on massa kertaa normaalikiihtyvyys. Kuvassa kappale kiertää narun varassa ja narun voima T kaartaa rataa kohti keskipistettä. '
               'Kaarre tasaisella tiellä: lepokitka kaartaa, ja kitkavoima on m v toiseen per r. Kuvassa auto ajaa kaarretta ylhäältä päin ja kitkavoima F osoittaa kaarteen keskipisteen suuntaan. '
               'Kaksi kappaletta vetää toisiaan: gravitaatiolaki, F g on gamma M m per r toiseen. Kuvassa kaksi kappaletta, massat M ja m, ovat etäisyydellä r toisistaan ja vetävät toisiaan puoleensa. '
               'Putoamiskiihtyvyys kysytään: paino on gravitaatiota, m g on gamma M m per r toiseen. Kuvassa kappale on planeetan pinnalla ja siihen vaikuttaa paino G kohti planeetan keskipistettä. '
               'Satelliitti kiertää: gravitaatio kaartaa rataa, gamma M m per r toiseen on m v toiseen per r. Kuvassa satelliitti kiertää planeettaa M ympyräradalla, nopeus v on radan tangentin suuntainen ja gravitaatio osoittaa planeettaan.')


# coarse coastlines (longitude east, latitude) of the land north of the equator, for the Earth seen from above the North Pole
_LANDS = [
    [(-9, 43), (-9, 37), (0, 38), (10, 44), (16, 38), (24, 37), (28, 41), (36, 36), (35, 30), (44, 13), (58, 22), (56, 27), (67, 25), (77, 8), (88, 22),
     (98, 10), (104, 1), (106, 10), (109, 20), (121, 29), (122, 40), (128, 35), (131, 43), (142, 54), (156, 51), (163, 60), (180, 66), (180, 69), (150, 71), (113, 75), (100, 78), (70, 72),
     (45, 68), (26, 71), (12, 65), (6, 60), (8, 54), (-2, 48)],                                                            # Eurasia
    [(-6, 36), (11, 37), (20, 31), (33, 31), (43, 11), (51, 11), (42, 0), (10, 0), (8, 4), (-8, 4), (-17, 15), (-10, 30)],  # Africa
    [(-168, 66), (-156, 71), (-125, 70), (-95, 72), (-82, 68), (-94, 60), (-82, 53), (-78, 62), (-65, 59), (-56, 52), (-66, 44), (-75, 36), (-81, 26), (-90, 30), (-97, 25),
     (-90, 21), (-83, 10), (-78, 8), (-85, 12), (-105, 20), (-117, 32), (-124, 42), (-130, 55), (-150, 60), (-164, 56)],    # North America
    [(-45, 60), (-54, 68), (-68, 76), (-60, 82), (-30, 83), (-20, 76), (-24, 70), (-38, 65)],                               # Greenland
    [(-77, 8), (-62, 10), (-51, 4), (-50, 0), (-80, 0)],                                                                    # South America
]


def _earth_north(f, pre, cx, cy, r, turn):
    """The Earth seen from far above the North Pole (orthographic): the pole in the middle, the equator at the edge, east anticlockwise;
    the meridian of Greenwich points to the angle `turn` (degrees)."""
    f.defs_add(f'<radialGradient id="{pre}-sea" cx="0.4" cy="0.4" r="0.75"><stop offset="0" stop-color="{H.WATER_LIGHT}"/><stop offset="1" stop-color="{H.WATER}"/></radialGradient>')
    f.circle(cx, cy, r, f"url(#{pre}-sea)")
    P = lambda lo, la: (cx + r * math.cos(math.radians(la)) * math.cos(math.radians(lo + turn)), cy - r * math.cos(math.radians(la)) * math.sin(math.radians(lo + turn)))
    for land in _LANDS:
        pts = []
        for (a, b), (c, d) in zip(land, land[1:] + land[:1]):                 # steps along the edges: a line of latitude is an arc here
            pts += [P(a + (c - a) * k / 6, b + (d - b) * k / 6) for k in range(6)]
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z", SAND_DARK)
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in (P(k * 10, 80 + 2 * math.sin(math.radians(30 * k))) for k in range(36))) + " Z", WHITE)   # the polar ice
    f.circle(cx, cy, r, "none", H.WATER, 1.2)


def geo():
    """The hook to scale, seen from above the North Pole: the Earth (radius 35 units) and the geostationary orbit
    (radius 6,62 times as large, dashed). Both turn anticlockwise in 23 h 56 min. The satellite now, with its velocity
    (blue, along the tangent) and the Earth's gravitational force on it (red, to the centre); the dish's place on the
    Earth and the dashed line of sight to the satellite; 6 h later (a quarter turn) both the dish and the satellite
    have turned by 90°, drawn faint, and the line of sight is the same line turned with them."""
    f = Fig("fy9yl-geo", 600, "Kaavakuva pohjoisnavan suunnasta, säteet mittakaavassa. Keskellä Maa, jonka ympäri kulkee katkoviivalla "
            "geostationaarinen rata. Radan säde r on noin 42 200 km eli noin 6,6 Maan sädettä. Maa pyörii ja satelliitti kiertää "
            "samaan suuntaan, vastapäivään, ja kumpikin tekee kierroksen ajassa T = 23 h 56 min. Satelliitin sininen nopeusnuoli on "
            "radan tangentin suuntainen ja punainen gravitaatiovoiman nuoli osoittaa Maan keskipisteeseen. Maan pinnalla, päiväntasaajan "
            "ja navan välissä, on antennin paikka, josta katkoviiva kulkee satelliittiin. Kuuden tunnin kuluttua antenni ja satelliitti ovat kumpikin kiertyneet "
            "neljänneskierroksen: himmeästi piirretty uusi näkösuora on sama viiva kiertyneenä.", size=26)
    cx, cy, Rg = 300, 318, 232
    Re = Rg * R_E / R_GEO                                                  # 35 units
    f.add(f'<circle cx="{cx}" cy="{cy}" r="{Rg}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="8 7"/>')
    _earth_north(f, "fy9yl-geo", cx, cy, Re, 70 - 25)                       # the dish: 25° E, 60° N, now at the angle 70°
    # the Earth's rotation: a curved arrow outside it
    ra = Re + 18
    a0, a1 = math.radians(200), math.radians(320)
    f.path(f"M{n(cx + ra * math.cos(a0))},{n(cy - ra * math.sin(a0))} A{n(ra)},{n(ra)} 0 0 0 {n(cx + ra * math.cos(a1))},{n(cy - ra * math.sin(a1))}",
           "none", INK, 2.5)
    ex, ey = cx + ra * math.cos(a1), cy - ra * math.sin(a1)
    tx, ty = -math.sin(a1), -math.cos(a1)                                  # anticlockwise tangent in figure coordinates
    f.path(f"M{n(ex + 12 * tx)},{n(ey + 12 * ty)} L{n(ex - 6 * ty)},{n(ey + 6 * tx)} L{n(ex + 6 * ty)},{n(ey - 6 * tx)} Z", INK)

    def place(th, faint=False):
        """The dish (on the Earth at 60° N, at angle th) and the satellite above it (on the orbit, 25° ahead) with their line."""
        op = ' stroke-opacity="0.35"' if faint else ""
        rd = Re * math.cos(math.radians(60))                               # from above the pole: at 60° N half the Earth's radius out
        ax, ay = cx + rd * math.cos(th), cy - rd * math.sin(th)
        ph = th + math.radians(25)
        sx, sy = cx + Rg * math.cos(ph), cy - Rg * math.sin(ph)
        f.add(f'<line x1="{n(ax)}" y1="{n(ay)}" x2="{n(sx)}" y2="{n(sy)}" stroke="{INK}" stroke-width="2" stroke-dasharray="5 6"{op}/>')
        f.add(f'<circle cx="{n(ax)}" cy="{n(ay)}" r="5" fill="{HOT}" stroke="{WHITE}" stroke-width="1.5"{" fill-opacity=\"0.4\"" if faint else ""}/>')
        f.add(f'<rect x="{n(sx - 10)}" y="{n(sy - 10)}" width="20" height="20" rx="3" fill="{SAND_DARK}" stroke="{INK}" stroke-width="2"'
              f'{" fill-opacity=\"0.4\" stroke-opacity=\"0.4\"" if faint else ""}/>')
        return (ax, ay), (sx, sy), ph

    place(math.radians(160), faint=True)
    (ax, ay), (sx, sy), ph = place(math.radians(70))
    # velocity along the tangent (anticlockwise) and the force to the centre
    tx, ty = -math.sin(ph), -math.cos(ph)
    f.arrow(sx + 14 * tx, sy + 14 * ty, sx + 92 * tx, sy + 92 * ty, COLD, 3, 14)
    f.tex(sx + 92 * tx - 4, sy + 92 * ty - 22, r"\overline{v}", "middle", COLD)
    ux, uy = (cx - sx) / Rg, (cy - sy) / Rg
    f.arrow(sx + 10 * ux, sy + 10 * uy, sx + 84 * ux, sy + 84 * uy, HOT, 4, 18)
    f.tex(sx + 84 * ux + 28, sy + 84 * uy, r"\overline{F}", "middle", HOT)
    # labels
    f.line(ax + 5, ay - 3, cx + 58, cy - 48, INK, 1.5); f.tex(cx + 62, cy - 54, r"\text{antenni}", "start", INK)
    f.tex(cx - Rg + 10, cy - 40, r"\text{6 h myöhemmin}", "start", MUTED, bg=True)
    f.line(cx, cy, cx + Rg * math.cos(math.radians(-35)), cy - Rg * math.sin(math.radians(-35)), MUTED, 1.5)
    f.tex(cx + 116, cy + 112, r"r \approx 6{,}6\,R", "start", INK, bg=True)
    f.tex(cx, 26, r"T = 23\,\text{h}\;56\,\text{min}", "middle", INK)
    f.tex(cx, cy + Rg + 30, r"\text{radan säde } r \approx 42\,200\,\text{km}", "middle", MUTED)
    f.tex(cx, cy + 178, r"\text{pohjoisnavan suunnasta}", "middle", MUTED, size=20)
    return f.svg()


def tilanteet():
    """Three force diagrams stacked for a phone, each object a plain rectangle with the forces from their points of
    application, lengths in one panel to scale: a uniform plank at rest on two supports 80 and 40 units from its centre
    (N2 = 2 N1, N1 + N2 = G); a car at the top of a bump (N shorter than G, acceleration down to the centre of the arc
    below); a satellite (only the gravitational force, acceleration to the Earth's centre)."""
    f = Fig("fy9yl-tilanteet", 690, "Kolme voimakuviota allekkain. Ylimpänä tasa-aineinen lankku levossa kahden tuen varassa "
            "suorakulmiona: paino G lähtee keskipisteestä alas, ja tukivoimat N 1 ja N 2 alapinnasta ylös. Tuki 2 on lähempänä "
            "keskipistettä, ja sen tukivoima on kaksi kertaa niin pitkä kuin N 1; yhdessä ne ovat painon pituiset. Ehdot: voimien "
            "summa ja momenttien summa ovat nolla. Keskellä auto nyppylän huipulla suorakulmiona: paino G alas ja tukivoima N "
            "ylös, painoa lyhyempänä. Auton vieressä sininen nopeusnuoli eteenpäin ja oranssi kiihtyvyysnuoli alas kohti kaaren "
            "keskipistettä. Ehto: G miinus N on m v toiseen jaettuna r:llä. Alimpana satelliitti suorakulmiona: ainoa voima on "
            "Maan gravitaatiovoima F alas kohti Maan keskipistettä. Vieressä nopeusnuoli eteenpäin ja kiihtyvyysnuoli alas. "
            "Ehto: gravitaatiovoima on m v toiseen jaettuna r:llä.", width=380, size=20)
    # 1. the plank
    f.tex(12, 20, r"\text{lankku levossa: } \Sigma\overline{F} = \overline{0},\ \Sigma M = 0", "start", INK)
    cx, cy = 190, 112
    d = FBD(f, 1.0, body=(cx, cy, 250, 22), a_dir=(0, 0))
    d.force("G", (0, -84), (cx, cy), "gravity", lab=(-18, 10))
    d.force("N_1", (0, 28), (cx - 80, cy + 11), "normal", surface=0, lab=(0, -18))
    d.force("N_2", (0, 56), (cx + 40, cy + 11), "normal", surface=0, lab=(24, -10))
    d.draw()
    f.line(10, 226, 370, 226, RULE, 1.5, "6 6")
    # 2. the car at the top of a bump
    f.tex(12, 256, r"\text{nyppylän huippu: } G - N = m\dfrac{v^2}{r}", "start", INK)
    cx, cy = 150, 358
    f.path(f"M40,{cy + 64} Q{cx},{cy + 34} 260,{cy + 64}", "none", MUTED, 2, extra='stroke-dasharray="6 6"')
    d = FBD(f, 1.0, body=(cx, cy, 110, 44), a_dir=(0, -1))
    d.force("G", (0, -78), (cx, cy), "gravity", lab=(-20, 6))
    d.force("N", (0, 46), (cx + 26, cy + 22), "normal", surface=0, lab=(0, -18))
    d.motion(r"\overline{v}", (1, 0), (cx + 70, cy - 12), length=64)
    d.motion(r"\overline{a}", (0, -1), (cx + 112, cy + 2), length=56, lab=(22, -6))
    d.draw()
    f.line(10, 458, 370, 458, RULE, 1.5, "6 6")
    # 3. the satellite
    f.tex(12, 490, r"\text{satelliitti: } \gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}", "start", INK)
    cx, cy = 150, 572
    f.path(f"M20,676 Q{cx},646 300,676", "none", MUTED, 3)
    d = FBD(f, 1.0, body=(cx, cy, 60, 36), a_dir=(0, -1))
    d.force("F", (0, -56), (cx, cy), "gravity", lab=(-20, 4))
    d.motion(r"\overline{v}", (1, 0), (cx + 44, cy - 6), length=64)
    d.motion(r"\overline{a}", (0, -1), (cx + 86, cy + 2), length=56, lab=(22, -6))
    d.draw()
    f.tex(328, 646, r"\text{Maa}", "middle", MUTED)
    return f.svg()


def kaarre():
    """The car in a flat curve as a force diagram, seen from behind, the centre of the curve to the left: the weight
    from the centre, the normal force up from the road (apart from the weight), the static friction from the
    bottom-left corner towards the centre; the acceleration beside the body towards the centre, the velocity into the
    page (a circled cross). Schematic, no numbers: N = G, and the friction is the whole net force."""
    f = Fig("fy9yl-kaarre", 280, "Voimakuvio, ei lukuarvoja: auto vaakasuoran tien kaarteessa takaa katsottuna suorakulmiona. "
            "Kaarteen keskipiste on vasemmalla. Paino G lähtee keskipisteestä alas, ja yhtä pitkä tukivoima N lähtee "
            "tien pinnasta ylös. Tien pinta on katkoviiva. Kitkavoima F myy lähtee auton vasemmasta alakulmasta vasemmalle tien suuntaisesti, kohti "
            "kaarteen keskipistettä. Auton vieressä oranssi kiihtyvyysnuoli osoittaa vasemmalle kohti keskipistettä. "
            "Nopeus on poispäin katsojasta, piirretty ympyränä, jonka sisällä on risti.", width=380, size=20)
    cx, cy, w, h, yr = 200, 168, 130, 76, 206
    f.line(16, yr, 364, yr, MUTED, 2, "8 6")                                  # the road, behind the diagram
    f.tex(12, 34, r"\leftarrow \text{kaarteen keskipiste}", "start", MUTED, size=18)
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(-1, 0))
    d.force("G", (0, -80), (cx, cy), "gravity", lab=(-20, 4))
    d.force("N", (0, 80), (cx + 32, yr), "normal", surface=0, lab=(20, -14))
    d.force("F_mu", (-58, 0), (cx - w / 2, yr), "friction", surface=0, lab=(-2, 24))
    d.motion(r"\overline{a}", (-1, 0), (cx - w / 2 - 16, cy - 26), length=70, lab=(-2, -22))
    d.draw()
    vx, vy = cx + w / 2 + 40, cy - 20
    f.circle(vx, vy, 13, WHITE, VELOCITY, 2.5)
    f.line(vx - 9, vy - 9, vx + 9, vy + 9, VELOCITY, 2.5); f.line(vx - 9, vy + 9, vx + 9, vy - 9, VELOCITY, 2.5)
    f.tex(vx + 22, vy, r"\overline{v}", "start", VELOCITY)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "geo": geo, "tilanteet": tilanteet, "kaarre": kaarre}
REUSE = {"kartta": "reveals: the key laws of FY5 equilibrium, circular motion and gravitation",
         "geo": "reveals: the geostationary orbit to scale (r ≈ 6,6 R) and why the dish keeps pointing at the satellite",
         "tilanteet": "reveals: model force diagrams of a plank on two supports, a car at the top of a bump and a satellite",
         "kaarre": "safe: the force diagram of a car in a flat curve (G, N, friction to the centre), no numbers"}
