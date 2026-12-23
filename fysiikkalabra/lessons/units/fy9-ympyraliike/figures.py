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


# ---- the icons of the recognition chart (work queue 67.2; teacher 2026-12-06, B 300 and B 301): scripts/tunnistuskaavio.py ----
# An icon is drawn straight into 64 x 64 units with the kit of tunnistuskaavio.py: four colours (G outlines and letters,
# O the acting quantity (a force, the acceleration the law is about), L the matter (a body, a planet), Q the secondary
# (velocity, an orbit)), symbols only, and every coloured mark has its symbol beside it.
import tunnistuskaavio as K
from tunnistuskaavio import G, O, L, Q, it, iarr, iline, idots, idim


def _circle(f, cx, cy, r, col=Q, w=1.5, dash=None):
    """A circle outline of an icon (the orbit)."""
    iline(f, f"M{n(cx + r)},{n(cy)} a{n(r)},{n(r)} 0 1 0 {n(-2 * r)},0 a{n(r)},{n(r)} 0 1 0 {n(2 * r)},0", col, w, dash)


def _yl_momentit(f):
    f.rect(4, 32, 56, 5, L, G, 1.5, 1)                                           # the plank
    f.path("M32,37 L24,48 L40,48 Z", Q, G, 1.5)                                  # the support point
    f.rect(8, 23, 16, 9, L, G, 1.5, 1.5); f.rect(48, 26, 8, 6, L, G, 1.5, 1.5)
    iarr(f, 16, 27, 16, 46); it(f, 16, 12, r"\overline{G}_1", "middle", 11, 18)
    iarr(f, 52, 29, 52, 44); it(f, 52, 17, r"\overline{G}_2", "middle", 11, 18)
    iline(f, "M16,51 H52 M16,48 v6 M32,48 v6 M52,48 v6", G, 1.2)                 # the lever arms, from the support to each force
    it(f, 24, 59, r"r_1", "middle", 11, 12); it(f, 42, 59, r"r_2", "middle", 11, 12)


def _yl_ympyrarata(f):
    cx, cy, r = 28, 36, 20
    _circle(f, cx, cy, r)
    a = math.radians(-50); px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    f.circle(cx, cy, 1.8, G, None)
    iarr(f, px, py, px + 14 * -math.sin(a), py + 14 * math.cos(a), Q); it(f, 58, 25, r"\overline{v}", "middle", 11, 14)
    iarr(f, px, py, px + 13 * (cx - px) / r, py + 13 * (cy - py) / r, O); it(f, 24, 24, r"\overline{a}_\text{n}", "middle", 11, 20)
    f.circle(px, py, 3.8, L, G, 1.5)


def _yl_kulmanopeus(f):
    cx, cy, r = 26, 36, 20
    _circle(f, cx, cy, r)
    a = math.radians(-30); px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    iline(f, f"M{n(cx)},{n(cy)} L{n(px)},{n(py)}", G, 1.5); f.circle(cx, cy, 1.8, G, None)
    iline(f, f"M{n(cx + 9)},{n(cy)} A9,9 0 0 0 {n(cx + 9 * math.cos(a))},{n(cy + 9 * math.sin(a))}", O, 2)
    it(f, cx + 12, cy + 6, r"\omega", "middle", 11, 10); it(f, cx + 5, cy - 14, r"r", "middle", 11, 8)
    iarr(f, px, py, px + 14 * -math.sin(a), py + 14 * math.cos(a), Q); it(f, 55, 50, r"\overline{v}", "middle", 11, 14)
    f.circle(px, py, 3.8, L, G, 1.5)


def _yl_voima(f):
    cx, cy, r = 38, 30, 20
    _circle(f, cx, cy, r)
    iline(f, f"M{n(cx - r)},{n(cy)} H{n(cx)}", G, 1.2); f.circle(cx, cy, 1.8, G, None)
    iarr(f, 22, 30, 38, 30, O); it(f, 30, 41, r"\overline{T}", "middle", 11, 12)
    iarr(f, 18, 25, 18, 7, Q); it(f, 9, 12, r"\overline{v}", "middle", 11, 14)
    f.circle(18, 30, 3.8, L, G, 1.5)
    it(f, 43, 17.5, r"\Sigma\overline{F}", "middle", 11, 18)


def _yl_kaarre(f):
    cx, cy = 6, 58
    for r in (44, 30):
        a0, a1 = math.radians(-85), math.radians(-10)
        iline(f, f"M{n(cx + r * math.cos(a0))},{n(cy + r * math.sin(a0))} A{r},{r} 0 0 1 {n(cx + r * math.cos(a1))},{n(cy + r * math.sin(a1))}")
    px, py = cx + 37 * math.cos(math.radians(-45)), cy + 37 * math.sin(math.radians(-45))
    f.rect(px - 6, py - 4, 12, 8, L, G, 1.5, 2)
    iarr(f, px - 7, py + 5, px - 17, py + 15, O); it(f, px - 20, py + 5, r"\overline{F}", "middle", 11, 12)
    iarr(f, px + 6, py + 3, px + 15, py + 12, Q); it(f, px + 18, py + 2, r"\overline{v}", "middle", 11, 14)


def _yl_gravitaatio(f):
    f.circle(14, 30, 10, L, G, 1.5); f.circle(52, 30, 5, L, G, 1.5)
    it(f, 14, 30, r"M", "middle", 11, 12); it(f, 52, 42, r"m", "middle", 11, 10)
    iarr(f, 26, 30, 34, 30, O, 2, 4.5); iarr(f, 46, 30, 38, 30, O, 2, 4.5)
    it(f, 32, 19, r"\overline{F}_\text{g}", "middle", 11, 22)
    iline(f, "M14,54 H52 M14,50 v8 M52,50 v8", G, 1.2); it(f, 33, 46, r"r", "middle", 11, 8)


def _yl_paino(f):
    f.circle(32, 49, 14, L, G, 1.5); it(f, 28, 53, r"M", "middle", 11, 12)
    f.rect(26, 10, 12, 8, L, G, 1.5, 1.5); it(f, 32, 4, r"m", "middle", 11, 10)
    iarr(f, 32, 19, 32, 36); it(f, 44, 26, r"\overline{G}", "middle", 11, 14)
    iline(f, "M32,49 H46", Q, 1.5, "3 2.5"); it(f, 40, 42, r"r", "middle", 11, 8)


def _yl_satelliitti(f):
    f.circle(26, 34, 8, L, G, 1.5); it(f, 26, 34, r"M", "middle", 10.5, 12)
    _circle(f, 26, 34, 20)
    f.rect(42, 30, 8, 8, L, G, 1.5, 1)
    iarr(f, 42, 34, 36, 34, O, 2, 4.5); it(f, 54, 50, r"\overline{F}_\text{g}", "middle", 11, 16)
    iarr(f, 46, 28, 46, 10, Q); it(f, 56, 12, r"\overline{v}", "middle", 11, 14)


def kartta(cols=1):
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    row per sign in the task's own words (YO language): its icon, the sign, the choice it leads to and, as the result in
    a pill, the law or method (no list of formulas). A row is (sign, choice, law, pill width, icon). The compact layout
    (work queue 67.2, B 300 and B 301): rows without frames in three layouts from the same rows, one column for a phone
    and print (`kartta`), two for a tablet (`kartta-2`) and three from 1024 px (`kartta-3`); site.css shows one of them."""
    rows = [
        (r"\text{tanko pysyy paikallaan}", r"\to\ \text{myös momentit}", r"\Sigma M = 0", 100, _yl_momentit),
        (r"\text{ympyrärata}", r"\to\ \text{normaalikiihtyvyys}", r"a_\text{n} = v^2/r", 116, _yl_ympyrarata),
        (r"\text{kulmanopeus annettu}", r"\to\ \text{ratanopeus}", r"v = \omega r", 100, _yl_kulmanopeus),
        (r"\text{mikä voima kaartaa rataa?}", r"\to\ \text{voimien summa}", r"\Sigma F = ma_\text{n}", 124, _yl_voima),
        (r"\text{kaarre tasaisella tiellä}", r"\to\ \text{lepokitka kaartaa}", r"F = mv^2/r", 124, _yl_kaarre),
        (r"\text{kaksi kappaletta vetää toisiaan}", r"\to\ \text{gravitaatiolaki}", r"F_\text{g} = \gamma Mm/r^2", 170, _yl_gravitaatio),
        (r"\text{putoamiskiihtyvyys kysytään}", r"\to\ \text{paino on gravitaatiota}", r"mg = \gamma Mm/r^2", 170, _yl_paino),
        (r"\text{satelliitti kiertää}", r"\to\ \text{gravitaatio kaartaa}", r"\gamma Mm/r^2 = mv^2/r", 200, _yl_satelliitti),
    ]
    return K.rivit("fy9yl-kartta", ARIA_KARTTA, r"\textbf{mistä tunnistan lain?}", r"\text{voimakuvio ensin, sitten tunnusmerkki}", rows, cols, mid=True)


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
    f.tex(cx - Rg + 26, cy - 72, r"\text{6 h myöhemmin}", "start", MUTED, size=22)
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


FIGURES = {"hero": hero, "kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3), "geo": geo, "tilanteet": tilanteet, "kaarre": kaarre}
LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}        # the two- and three-column layouts of `kartta` (scripts/tunnistuskaavio.py): one figure in the catalog
REUSE = {"kartta": "reveals: the key laws of FY5 equilibrium, circular motion and gravitation",
         "geo": "reveals: the geostationary orbit to scale (r ≈ 6,6 R) and why the dish keeps pointing at the satellite",
         "tilanteet": "reveals: model force diagrams of a plank on two supports, a car at the top of a bump and a satellite",
         "kaarre": "safe: the force diagram of a car in a flat curve (G, N, friction to the centre), no numbers"}
