"""Figures of the FY9 unit fy9-kaasut (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-kaasut`
writes them into content/fi/units/fy9-kaasut/unit.md. The unit is Finnish, so the decimal sign is a comma.

hero        the Why scene: a frosty winter morning; a car has stood outside all night beside a lit, warm garage where
            its tyres were last pumped; a frosted thermometer on the wall (no text, no people)
kartta      the concept map of the review: pressure p = F/A at the top, three branches (liquid, gas, heat engine)
rengas      the hook's answer to scale: the tyre's total pressure = air pressure + gauge reading, at +20 °C and -20 °C
kone        the energy flows of a heat engine to scale: Q1 = 1000 J in, W = 350 J out as work, Q2 = 650 J to the cold
"""
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT_LIGHT, HEAT, HOT, HOT_LIGHT,
                    COLD, COLD_LIGHT, ICE, IRON, ALUMINIUM, METAL_EDGE, GOOD, GOOD_LIGHT, n, fi)
import herolib as H

figlib.set_language({}, ",")

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)

# rengas: the hook (numbers quoted in unit.md and inquiry.json; p0 = 101 kPa, the tyre's volume taken as constant)
P0 = 101.0                                   # kPa, air pressure
GAUGE_WARM = 230.0                           # kPa, the gauge reading in the warm garage
T_WARM, T_COLD = 20 + 273.15, -20 + 273.15   # K
P_WARM = P0 + GAUGE_WARM                     # 331 kPa total
P_COLD = P_WARM * T_COLD / T_WARM            # 285,8 kPa total
GAUGE_COLD = P_COLD - P0                     # 184,8 kPa: the gauge drops by about 45 kPa

# kone: the example heat engine of the theory summary
Q1, W = 1000.0, 350.0
Q2 = Q1 - W                                  # 650 J; eta = W / Q1 = 0,35


def hero():
    """A frosty winter dawn in a Finnish yard: a lit garage with its door open (warm inside, a compressor hose on the
    wall), a car that has stood outside all night with frost on its roof, a thermometer on the wall low in its scale."""
    f = H.hero("fy9ka-hero", "Kuvitus: pakkasaamu pihalla. Vasemmalla autotalli, jonka ovi on auki ja jonka sisällä palaa lämmin "
               "valo; seinällä roikkuu paineilmaletku. Pihalla seisoo auto, joka on ollut ulkona koko yön: sen katolla ja "
               "ikkunoissa on huurretta. Autotallin ulkoseinän lämpömittarin punainen pylväs on matalalla. Taustalla "
               "lumiset kuuset ja vaalea aamutaivas.")
    f.rect(0, 0, 1200, 600, H.grad(f, "fy9ka-sky", "#9fc3e0", "#f3e3cf"))
    f.add(f'<circle cx="980" cy="300" r="70" fill="{HEAT_LIGHT}" fill-opacity="0.55"/>')     # the low sun at dawn
    f.add(f'<circle cx="980" cy="300" r="44" fill="#ffd8a8"/>')
    H.forest(f, 330, 46, 34, "#3d5a4a", seed=7, depth=26)
    # snow
    f.path("M0,330 Q300,316 600,326 T1200,322 V600 H0 Z", "#f8fbfd")
    f.path("M0,470 Q320,452 640,466 T1200,462 V600 H0 Z", "#e6eff5")
    for k in range(26):                                   # frost sparkle on the snow
        x, y = 40 + H.rnd(k, 5) * 1120, 350 + H.rnd(k + 70, 5) * 230
        f.line(x - 5, y, x + 5, y, WHITE, 2, cap="round"); f.line(x, y - 5, x, y + 5, WHITE, 2, cap="round")
    # spruces
    for x, h in ((700, 190), (770, 150), (1130, 210), (1185, 160)):
        H.spruce(f, x, 400, h, "#2b6a3e")
        f.path(f"M{n(x - h * 0.3)},{n(400 - h * 0.17)} L{n(x)},{n(400 - h * 0.37)} L{n(x + h * 0.3)},{n(400 - h * 0.17)} "
               f"l-{n(h * 0.06)},-{n(h * 0.02)} L{n(x)},{n(400 - h * 0.31)} Z", WHITE)
    # garage: red wooden wall, open door with warm light inside
    gx, gy, gw, gh = 70, 470, 420, 230
    f.rect(gx, gy - gh, gw, gh, HOT, INK, 3)
    for k in range(1, int(gw / 14)): f.line(gx + k * 14, gy - gh + 3, gx + k * 14, gy - 3, HOT_LIGHT, 1)
    f.rect(gx, gy - gh, 10, gh, WHITE, INK, 2); f.rect(gx + gw - 10, gy - gh, 10, gh, WHITE, INK, 2)
    f.path(f"M{gx - 24},{gy - gh} L{gx + gw / 2},{gy - gh - 96} L{gx + gw + 24},{gy - gh} Z", WHITE, INK, 3)
    f.path(f"M{gx - 24},{gy - gh} L{gx + gw / 2},{gy - gh - 96} L{gx + gw + 24},{gy - gh} l-9,9 L{gx + gw / 2},{gy - gh - 84} L{gx - 15},{gy - gh + 9} Z", ICE)
    dx, dw, dh = gx + 40, 250, 180                        # the open door
    f.rect(dx, gy - dh, dw, dh, H.grad(f, "fy9ka-warm", "#ffe8c2", HEAT_LIGHT), INK, 3)
    f.rect(dx + 6, gy - dh, dw - 12, 10, IRON)            # the rolled-up door
    f.add(f'<circle cx="{dx + dw / 2}" cy="{gy - dh + 30}" r="10" fill="#fff4e0" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<path d="M{dx},{gy} L{dx + dw},{gy} L{dx + dw + 70},{gy + 60} L{dx - 50},{gy + 60} Z" fill="{HEAT_LIGHT}" fill-opacity="0.35"/>')
    # compressor and its hose inside the garage
    f.rect(dx + 24, gy - 64, 64, 64, COLD, INK, 2.5, 6)
    f.circle(dx + 56, gy - 40, 13, WHITE, INK, 2); f.line(dx + 56, gy - 40, dx + 63, gy - 47, INK, 2, cap="round")
    f.path(f"M{dx + 88},{gy - 50} Q{dx + 150},{gy - 140} {dx + 190},{gy - 100} Q{dx + 222},{gy - 66} {dx + 200},{gy - 30}",
           stroke=INK, w=4, extra='stroke-linecap="round"')
    f.rect(dx + 192, gy - 34, 16, 22, ALUMINIUM, INK, 2, 3)
    # shelf with a tyre inside
    f.rect(dx + 140, gy - dh + 52, 96, 8, "#b8622d", INK, 1.5)
    f.circle(dx + 210, gy - 30, 28, INK); f.circle(dx + 210, gy - 30, 12, ALUMINIUM, INK, 2)
    # thermometer on the outer wall, low in its scale (cold)
    H.thermometer(f, gx + gw - 40, gy - 40, 30, HOT, 140)
    f.rect(gx + gw - 49, gy - 180, 18, 140, "none", ICE, 2, 9)
    # the car outside, facing left, frost on the roof and windows
    cy = 520
    f.path(f"M640,{cy} L646,{cy - 40} Q654,{cy - 58} 680,{cy - 62} L728,{cy - 86} Q760,{cy - 98} 812,{cy - 98} L874,{cy - 98} "
           f"Q912,{cy - 96} 938,{cy - 66} L980,{cy - 52} Q1002,{cy - 46} 1004,{cy - 22} L1004,{cy} Z", "#5c7c99", INK, 3)
    f.path(f"M694,{cy - 62} L738,{cy - 82} Q766,{cy - 92} 806,{cy - 92} L806,{cy - 62} Z", GLASS, INK, 2)
    f.path(f"M818,{cy - 92} L870,{cy - 92} Q900,{cy - 88} 922,{cy - 62} L818,{cy - 62} Z", GLASS, INK, 2)
    for k in range(9):                                    # frost on the glass
        x = 712 + k * 23 + 6 * H.rnd(k, 3)
        f.line(x, cy - 66, x + 10, cy - 84 + 8 * H.rnd(k + 9, 3), ICE, 2, cap="round")
    f.path(f"M736,{cy - 92} Q790,{cy - 108} 870,{cy - 102} Q912,{cy - 98} 930,{cy - 76} L922,{cy - 72} Q900,{cy - 92} 868,{cy - 94} "
           f"Q800,{cy - 98} 740,{cy - 86} Z", WHITE)       # snow on the roof
    f.rect(652, cy - 34, 14, 12, "#fff4e0", INK, 1.5, 3)
    for cx in (712, 930):
        f.circle(cx, cy + 2, 30, INK); f.circle(cx, cy + 2, 14, ALUMINIUM, INK, 2)
    f.path(f"M618,{cy + 34} Q820,{cy + 46} 1030,{cy + 34}", stroke="#c9d6e0", w=6, extra='stroke-linecap="round"')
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


def _ka_particles(f, x0, y0, x1, y1, k=7, seed=3):
    for i in range(k):
        f.circle(x0 + 8 + ((i * 37 + seed * 11) % int(x1 - x0 - 16)), y0 + 8 + ((i * 23 + seed * 7) % int(y1 - y0 - 16)), 2.8, COLD, None)


def _ka_paine(f):
    f.rect(46, 40, 52, 14, "#adb5bd", INK, 2, 1)
    _arr(f, 72, 8, 72, 38); _t(f, 82, 18, r"\overline{F}", FORCE, "start")
    _t(f, 72, 63, r"A", INK)


def _ka_neste(f, p0=False):
    f.path("M30,14 L30,60 L114,60 L114,14", "none", INK, 2.5)
    f.rect(31, 26, 82, 33, "#cfe5f5", None, 0)
    f.line(30, 26, 114, 26, COLD, 2)
    f.line(122, 26, 122, 52, INK, 1.5); f.line(118, 26, 126, 26, INK, 1.5); f.line(118, 52, 126, 52, INK, 1.5)
    _t(f, 129, 39, r"h", INK, "start", 8)
    f.circle(72, 52, 3, INK); _t(f, 52, 42, r"\rho", INK, "middle", 10)
    if p0:
        for x in (46, 72, 98): _arr(f, x, 2, x, 22, MUTED, "motion")
        _t(f, 14, 12, r"p_0", INK, "middle", 14)


def _ka_kokonais(f): _ka_neste(f, True)


def _ka_tila(f):
    f.rect(22, 12, 66, 50, "none", INK, 2.5, 2)
    _ka_particles(f, 22, 12, 88, 62, 9)
    for t, y in ((r"p", 16), (r"V", 30), (r"T", 44), (r"n", 58)): _t(f, 112, y, t, INK, "start", 8)


def _ka_kaksi_tilaa(f):
    f.rect(8, 22, 44, 38, "none", INK, 2.5, 2); _ka_particles(f, 8, 22, 52, 60, 5)
    _t(f, 30, 10, r"p_1V_1T_1", INK, "middle", 40)
    _arr(f, 58, 41, 82, 41, MUTED, "motion")
    f.rect(92, 28, 44, 32, "none", INK, 2.5, 2); _ka_particles(f, 92, 28, 136, 60, 5, 5)
    _t(f, 114, 16, r"p_2V_2T_2", INK, "middle", 40)


def _ka_kelvin(f):
    f.rect(52, 8, 12, 46, WHITE, INK, 2, 6); f.circle(58, 58, 8, FORCE, INK, 2); f.rect(55, 26, 6, 30, FORCE, None, 0)
    for y in (14, 24, 34, 44): f.line(66, y, 74, y, INK, 1.5)
    _t(f, 44, 22, r"\theta", INK, "end", 8); _t(f, 80, 38, r"T", INK, "start", 8)
    _arr(f, 96, 37, 120, 37, MUTED, "motion")


def _ka_tyo(f):
    f.path("M18,14 L18,60 L100,60 L100,14", "none", INK, 2.5)
    f.rect(18, 22, 82, 5, "#adb5bd", INK, 2, 1)
    f.rect(19, 27, 80, 32, "#e7f0f9", None, 0)
    f.rect(70, 22, 30, 5, "none", MUTED, 1.5, 1, 'stroke-dasharray="3 2"')
    _arr(f, 58, 4, 58, 20, MUTED, "motion"); _t(f, 66, 8, r"p", INK, "start", 8)
    f.line(108, 22, 108, 30, INK, 1.5); _t(f, 116, 26, r"\Delta V", INK, "start", 22)


def _ka_sisaenergia(f):
    f.rect(24, 24, 66, 36, "none", INK, 2.5, 2); _ka_particles(f, 24, 24, 90, 60, 9)
    f.rect(24, 18, 66, 6, "#adb5bd", INK, 2, 1)
    _arr(f, 56, 2, 56, 16); _t(f, 66, 8, r"W", INK, "start", 8)
    _arr(f, 128, 48, 94, 48, HEAT, "force"); _t(f, 118, 36, r"Q", HEAT, "middle", 8)


def _ka_kone(f):
    f.rect(46, 24, 44, 28, WHITE, INK, 2.5, 4)
    f.block_arrow(68, 4, 68, 22, HEAT, 12, 18, 10); _t(f, 94, 12, r"Q_1", INK, "start", 14)
    f.block_arrow(90, 38, 128, 38, "#2f9e44", 12, 18, 10); _t(f, 118, 26, r"W", INK, "middle", 8)
    f.block_arrow(68, 54, 68, 72, "#d0d5da", 10, 14, 8); _t(f, 94, 64, r"Q_2", INK, "start", 14)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign
    (work queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{voima jakautuu pinta-alalle}", [r"\to\ \text{paine}"], r"p = F/A", 124, _ka_paine, False),
        (r"\text{syvyys nesteessä}", [r"\to\ \text{nesteen paine}"], r"p = \rho g h", 124, _ka_neste, False),
        (r"\text{syvyys ja ilmanpaine}", [r"\to\ \text{kokonaispaine}"], r"p = p_0 + \rho g h", 170, _ka_kokonais, True),
        (r"\text{ainemäärä (mol) tiedossa}", [r"\to\ \text{tilanyhtälö}"], r"pV = nRT", 124, _ka_tila, False),
        (r"\text{tila muuttuu, ainemäärä ei}", [r"\to\ \text{kaksi tilaa}"], r"p_1V_1/T_1 = p_2V_2/T_2", 180, _ka_kaksi_tilaa, True),
        (r"\text{lämpötila celsiusasteina}", [r"\to\ \text{muunna kelvineiksi}"], r"T = \theta + 273{,}15\,\text{K}", 190, _ka_kelvin, True),
        (r"\text{paine vakio, tilavuus muuttuu}", [r"\to\ \text{työn suuruus}"], r"W = p\Delta V", 130, _ka_tyo, False),
        (r"\text{sisäenergia muuttuu}", [r"\to\ \text{1. pääsääntö}"], r"\Delta U = Q + W", 130, _ka_sisaenergia, False),
        (r"\text{kone ottaa lämmön, tekee työn}", [r"\to\ \text{hyötysuhde}"], r"\eta = W/Q_1", 124, _ka_kone, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9ka-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{tilanne ensin, sitten tunnusmerkki}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita tilanteesta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. '
               'Voima jakautuu pinta-alalle: paine on voima jaettuna pinta-alalla. Kuvassa levyä, jonka pinta-ala on A, painaa voima F alas. '
               'Syvyys nesteessä: nesteen paine on tiheys kertaa putoamiskiihtyvyys kertaa syvyys. Kuvassa on nestesäiliö, jonka nesteen tiheys on rho ja syvyys pinnasta h. '
               'Syvyys ja ilmanpaine: kokonaispaine on pinnan paine, yleensä ilmanpaine, plus nesteen paine. Kuvassa nesteen pintaa painaa ilmanpaine p nolla ja syvyys on h. '
               'Ainemäärä tiedossa: käytä tilanyhtälöä, paine kertaa tilavuus on ainemäärä kertaa kaasuvakio kertaa lämpötila. Kuvassa on astia, jossa on kaasua, ja kaasun suureet p, V, T ja n. '
               'Tila muuttuu, ainemäärä ei: kirjoita kaksi tilaa, paineen ja tilavuuden tulo jaettuna lämpötilalla on sama alussa ja lopussa. Kuvassa kaasu siirtyy tilasta yksi tilaan kaksi, ja kummallakin on p, V ja T. '
               'Lämpötila celsiusasteina: muunna kelvineiksi lisäämällä 273,15. Kuvassa on lämpömittari, jonka lukema theta on celsiusasteina ja josta saadaan lämpötila T kelvineinä. '
               'Paine vakio, tilavuus muuttuu: työn suuruus on paine kertaa tilavuuden muutoksen suuruus. Kuvassa kaasun mäntä siirtyy ja tilavuus muuttuu määrän delta V vakiopaineessa p. '
               'Sisäenergia muuttuu: lämpöopin ensimmäinen pääsääntö, sisäenergian muutos on lämpö plus työ. Kuvassa kaasuun tuodaan lämpöä Q ja mäntä tekee siihen työtä W. '
               'Kone ottaa lämmön ja tekee työn: lämpövoimakoneen hyötysuhde on työ jaettuna otetulla lämmöllä. Kuvassa kone ottaa lämmön Q yksi, tekee työn W ja luovuttaa lämmön Q kaksi.')


def rengas():
    """Two horizontal bars to scale (1 px = 1 kPa): the tyre's total pressure split into the air pressure 101 kPa and
    the gauge reading, in the warm garage (+20 °C) and after the frosty night (-20 °C)."""
    f = Fig("fy9ka-rengas", 330, f"Pylväskuvio mittakaavassa: renkaan ilman kokonaispaine kahdessa lämpötilassa. Kumpikin vaakapylväs on "
            f"jaettu kahteen osaan: ilmanpaine 101 kPa ja mittarin näyttämä ylipaine. Lämpimässä autotallissa, +20 °C, "
            f"ylipaine on 230 kPa ja kokonaispaine 331 kPa. Pakkasyön jälkeen, −20 °C, kokonaispaine on 286 kPa ja "
            f"ylipaine 185 kPa. Kokonaispaine on pienentynyt kelvinlämpötilan suhteessa, mutta mittarin lukema on "
            f"pienentynyt 45 kPa eli noin viidenneksen.", width=480, size=20)
    s, x0 = 1.0, 40                           # px per kPa
    X = lambda p: x0 + s * p
    rows = [(60, r"+20\,{}^\circ\text{C}", GAUGE_WARM, P_WARM, HOT_LIGHT, HOT), (172, r"-20\,{}^\circ\text{C}", GAUGE_COLD, P_COLD, COLD_LIGHT, COLD)]
    ybase = 268
    for t in (100, 200, 300):
        f.line(X(t), 40, X(t), ybase, RULE_LIGHT, 1.5)
    for y, label, gauge, total, light, dark in rows:
        f.tex(x0 + 10, y - 22, label, "start", dark)
        f.rect(X(0), y, s * P0, 46, SAND_LIGHT, INK, 2)
        f.rect(X(P0), y, s * gauge, 46, light, INK, 2)
        f.tex(X(P0 / 2), y + 23, r"p_0", "middle", INK)
        f.tex(X(P0 + gauge / 2), y + 23, fr"\Delta p = {fi(round(gauge))}", "middle", INK)
        f.tex(X(total) + 8, y + 23, fi(round(total)) + r"\,\text{kPa}", "start", INK)
    f.arrow(x0 - 1, ybase, 404, ybase, INK, 2.5, 13)
    f.line(x0, ybase + 1, x0, 40, INK, 2.5)
    for t in (100, 200, 300):
        f.line(X(t), ybase, X(t), ybase + 7, INK, 2)
        f.tex(X(t), ybase + 24, fi(t), "middle", MUTED)
    f.tex(x0 - 6, ybase + 24, "0", "end", MUTED)
    f.tex(410, ybase, r"p\ (\text{kPa})", "start")
    return f.svg()


def kone():
    """The energy flows of a heat engine, arrow widths to scale (0,1 px per joule): Q1 = 1000 J from the hot source
    into the engine, W = 350 J out to the right as work, Q2 = 650 J down to the colder surroundings."""
    f = Fig("fy9ka-kone", 470, "Lämpövoimakoneen energiavirrat yhden kierroksen aikana, nuolten leveydet mittakaavassa. Ylhäällä "
            "kuuma lähde, jonka lämpötila on T1. Siitä tulee alas koneeseen leveä lämpönuoli Q1 = 1000 J. Koneesta lähtee "
            "oikealle kapea vihreä nuoli, työ W_k = 350 J, ja alas kylmempään ympäristöön, jonka lämpötila on T2, lämpönuoli "
            "Q2 = 650 J. Lähtevät nuolet ovat yhteensä yhtä leveät kuin tuleva nuoli.", width=420, size=20)
    s = 0.1
    cx = 150
    f.rect(16, 12, 388, 62, HOT_LIGHT, HOT, 2.5, 12)
    f.tex(210, 43, r"\text{kuuma lähde } T_1", "middle", INK)
    ex, ey, ew, eh = cx - 70, 196, 140, 84             # the engine
    f.block_arrow(cx, 74, cx, ey, HEAT_LIGHT, shaft=s * Q1, head=s * Q1 + 26, headlen=24)
    f.tex(cx + s * Q1 / 2 + 22, 132, r"Q_1 = 1000\,\text{J}", "start", HEAT)
    f.rect(ex, ey, ew, eh, ALUMINIUM, INK, 3, 14)
    f.tex(cx, ey + eh / 2, r"\text{kone}", "middle", INK)
    xq2 = cx - s * W / 2                                 # Q2 leaves the left part of the engine's base, W its right side
    f.block_arrow(xq2, ey + eh, xq2, 392, HEAT_LIGHT, shaft=s * Q2, head=s * Q2 + 26, headlen=24)
    f.tex(xq2 + s * Q2 / 2 + 22, 340, r"Q_2 = 650\,\text{J}", "start", HEAT)
    f.block_arrow(ex + ew, ey + eh / 2, 330, ey + eh / 2, GOOD, shaft=s * W, head=s * W + 22, headlen=22)
    f.tex(ex + ew + 10, ey + eh / 2 - 38, r"W_\text{k} = 350\,\text{J}", "start", GOOD)
    f.rect(16, 394, 388, 62, COLD_LIGHT, COLD, 2.5, 12)
    f.tex(210, 425, r"\text{kylmempi ympäristö } T_2", "middle", INK)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "rengas": rengas, "kone": kone}
