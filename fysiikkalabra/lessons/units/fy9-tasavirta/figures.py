"""Figures of the FY9 unit fy9-tasavirta (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-tasavirta`
writes them into content/fi/units/fy9-tasavirta/unit.md. The unit is Finnish, so the decimal sign is a comma.
Circuit diagrams use the IEC symbols of FY6 (lessons/FY6/fy6-5/figures.py): a resistor is a rectangle, a source two
plates (long +, short -), a lamp a circle with a cross; conventional current from + to - as violet arrows (#7048e8).

hero        the Why scene: a red summer cottage by a lake at dusk, one window lit, a solar panel on a stand in the yard
            with its cable to a battery box at the wall, a cool box on the porch steps, spruces, a birch, a jetty
            with a rowing boat and the lit window reflected in the water (no text, no people)
kartta      the recognition chart of the review (Mistä tunnistan, mitä lakia käytän?): task signs -> the law or method
mokki       the hook answered: the 12 V battery with the LED lights (6,0 W) and the cool box (48 W) in parallel;
            the currents 0,50 A and 4,0 A join into 4,5 A
piiri       the source model for "Johda itse": a battery (dashed box) as an emf E and an internal resistance R_s in
            series, its terminals connected to an external resistor R; the current I and the terminal voltage U
napa        the source model as a graph: the terminal voltage falls linearly with the current, from E on the U axis
            to the short-circuit current on the I axis; the slope is -R_s (schematic, no numbers)
"""
import math
import figlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT, HEAT_LIGHT, HOT,
                    COLD, COLD_LIGHT, WATER, WATER_LIGHT, IRON, METAL_EDGE, ALUMINIUM, COPPER, GOOD, n, fi)
import herolib as H

figlib.set_language({}, ",")

CUR = "#7048e8"     # conventional current (FY6: violet)

# the hook (computed here and quoted in unit.md and inquiry.json)
U_BAT = 12.0                 # V
P_LED, P_BOX = 6.0, 48.0     # W
I_LED, I_BOX = P_LED / U_BAT, P_BOX / U_BAT     # 0,50 A and 4,0 A
I_ALL = I_LED + I_BOX                           # 4,5 A
Q_BAT = 100.0                # Ah
T_ALL, T_LED = Q_BAT / I_ALL, Q_BAT / I_LED     # 22,2 h and 200 h


# --- circuit pieces (as in lessons/FY6/fy6-5/figures.py) ------------------------------------------------------
def wire(f, *pts):
    f.add('<polyline points="' + " ".join(f"{n(x)},{n(y)}" for x, y in pts) + f'" fill="none" stroke="{INK}" '
          'stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def resistor(f, x, y, vertical=False, length=64, width=24):
    w, h = (width, length) if vertical else (length, width)
    f.rect(x - w / 2, y - h / 2, w, h, WHITE, INK, 3)


def lamp(f, x, y, r=20):
    f.circle(x, y, r, WHITE, INK, 3)
    d = r * 0.7071
    f.line(x - d, y - d, x + d, y + d, INK, 3); f.line(x - d, y + d, x + d, y - d, INK, 3)


def source(f, x, y, gap=16):
    f.line(x - 26, y - gap / 2, x + 26, y - gap / 2, INK, 3)
    f.line(x - 13, y + gap / 2, x + 13, y + gap / 2, INK, 7)


def node(f, x, y): f.circle(x, y, 6, INK)


def current_head(f, x, y, d):
    s = 10
    pts = {"r": [(x + s, y), (x - s, y - s * 0.8), (x - s, y + s * 0.8)], "l": [(x - s, y), (x + s, y - s * 0.8), (x + s, y + s * 0.8)],
           "d": [(x, y + s), (x - s * 0.8, y - s), (x + s * 0.8, y - s)], "u": [(x, y - s), (x - s * 0.8, y + s), (x + s * 0.8, y + s)]}[d]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", CUR)


# --- hero -----------------------------------------------------------------------------------------------------
def hero():
    """A red summer cottage by a lake at dusk. The sky fades from deep blue to a warm band at the horizon, a crescent
    moon and a few stars; the far shore is a dark line of spruces. The cottage stands on the near shore, its windows
    lit warm yellow; on a stand in the yard a solar panel faces the last light, its cable running to a grey battery box
    at the wall. A blue cool box sits on the porch steps. A jetty runs into the lake with a rowing boat beside it."""
    f = H.hero("fy9tv-hero", "Kuvitus: punainen kesämökki järven rannalla iltahämärässä. Taivas on ylhäällä tummansininen ja "
               "taivaanrannassa lämpimän oranssi, ja siellä on kuunsirppi ja muutama tähti. Mökin ikkunoista loistaa lämmin "
               "keltainen valo. Pihalla on telineen varassa aurinkopaneeli, jonka johto "
               "kulkee mökin seinällä olevaan harmaaseen akkulaatikkoon. Kuistin portailla on sininen kylmälaukku. Rannassa "
               "on laituri ja soutuvene, taustalla vastarannan kuusimetsä, ja mökin vieressä kasvaa koivu ja kuusia.")
    # the sky and the moon
    f.rect(0, 0, 1200, 380, H.grad(f, "fy9tv-sky", "#2c3a6b", "#f2a65a", y1=0, y2=380))
    for k in range(26):
        x, y = H.rnd(k, 4) * 1200, H.rnd(k + 300, 4) * 170
        f.circle(x, y, 1.2 + 1.4 * H.rnd(k + 700, 4), WHITE)
    f.path("M1021.5,50 A34,34 0 1 0 1021.5,114 A36,36 0 0 1 1021.5,50 Z", "#fff3bf")
    # the far shore and the lake
    H.forest(f, 372, 46, 26, "#26372f", seed=3)
    f.rect(0, 380, 1200, 220, H.grad(f, "fy9tv-lake", "#46618c", "#1e2f48"))
    for k in range(9):
        y = 396 + k * 22
        f.line(60 + 90 * H.rnd(k, 2), y, 260 + 120 * H.rnd(k + 40, 2), y, "#7d93b8", 2, cap="round")
        f.line(820 + 80 * H.rnd(k + 80, 2), y, 1000 + 110 * H.rnd(k + 90, 2), y, "#7d93b8", 2, cap="round")
    # the near shore: a grassy bank under the cottage
    f.path("M0,452 Q180,420 360,428 Q560,436 760,446 Q860,452 920,500 Q960,560 1000,600 L0,600 Z", "#3e6b47")
    f.path("M0,470 Q200,446 420,454 Q760,476 860,520 Q900,560 930,600 L0,600 Z", "#355d3e")
    # the cottage
    x0, yb, w, h = 300, 440, 330, 150
    H.red_house(f, x0, yb, w, h)
    for k in range(int((w - 40) / 70)):
        wx = x0 + 30 + k * 70
        f.rect(wx + 3, yb - h * 0.72 + 3, 34, h * 0.4 - 6, H.grad(f, f"fy9tv-win{k}", "#fff3bf", "#ffc078"))
        f.line(wx + 20, yb - h * 0.72, wx + 20, yb - h * 0.32, WHITE, 3)
        f.rect(wx, yb - h * 0.72, 40, h * 0.4, "none", INK, 2)
    f.add(f'<ellipse cx="{x0 + w / 2}" cy="{yb - h * 0.52}" rx="200" ry="70" fill="#ffd43b" fill-opacity="0.10"/>')
    # porch steps and the cool box
    f.rect(x0 + w - 70, yb, 80, 12, "#c9a46a", INK, 2)
    f.rect(x0 + w - 60, yb + 12, 90, 12, "#c9a46a", INK, 2)
    f.rect(x0 + w - 48, yb - 34, 56, 34, COLD, INK, 2.5, 5)
    f.rect(x0 + w - 52, yb - 42, 64, 12, WHITE, INK, 2.5, 4)
    f.rect(x0 + w - 30, yb - 50, 20, 8, WHITE, INK, 2, 3)
    # the battery box on the wall, left of the windows
    f.rect(x0 + 14, yb - 50, 44, 34, ALUMINIUM, INK, 2.5, 4)
    f.rect(x0 + 20, yb - 58, 8, 8, INK); f.rect(x0 + 44, yb - 58, 8, 8, HOT)
    # the solar panel on its stand in the yard, left of the cottage, and its cable to the battery box
    px, py = 120, 352
    f.line(px + 20, py + 46, px + 10, 448, IRON, 6, cap="round")
    f.line(px + 120, py + 10, px + 136, 446, IRON, 6, cap="round")
    f.path(f"M{px},{py + 52} L{px + 40},{py - 34} L{px + 168},{py - 52} L{px + 140},{py + 28} Z", "#1f3b6e", INK, 3)
    for t in (0.25, 0.5, 0.75):
        a = (px + 40 * t, py + 52 - 86 * t); b = (px + 140 + 28 * t, py + 28 - 80 * t)
        f.line(a[0], a[1], b[0], b[1], "#5c7cb5", 1.5)
    for t in (0.2, 0.4, 0.6, 0.8):
        a = (px + 140 * t, py + 52 - 24 * t); b = (px + 40 + 128 * t, py - 34 - 18 * t)
        f.line(a[0], a[1], b[0], b[1], "#5c7cb5", 1.5)
    f.path(f"M{px + 136},{py + 40} Q{px + 170},{yb - 6} {x0 + 14},{yb - 26}", "none", INK, 3)
    # trees: spruces at the left edge and behind the cottage's right corner, a birch beside the porch
    H.spruce(f, 46, 462, 210, "#2f5d3a")
    H.spruce(f, 690, 452, 230, "#2f5d3a")
    H.birch(f, 790, 470, 170)
    # the jetty and the rowing boat
    f.path("M840,476 L1110,500 L1110,512 L840,490 Z", "#b08850", INK, 2.5)
    for x in (880, 960, 1040, 1100): f.line(x, 480 + (x - 840) * 0.09, x, 540 + (x - 840) * 0.09, "#6b4f2e", 5)
    f.path("M1000,540 Q1060,566 1150,548 L1162,532 Q1080,540 990,528 Z", "#e9e4d8", INK, 2.5)
    f.line(1040, 538, 1110, 536, IRON, 3)
    return f.svg()


# --- the recognition chart ------------------------------------------------------------------------------------------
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


def _w(f, *pts):
    """A wire through the points."""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]): f.line(x1, y1, x2, y2, INK, 2, cap="round")


def _cell(f, x, y):
    """A cell on a vertical wire at (x, y): the long plate (the positive pole) up, the short one down."""
    f.line(x - 9, y - 3, x + 9, y - 3, INK, 3); f.line(x - 5, y + 3, x + 5, y + 3, INK, 3)


def _res(f, x, y, vertical=False):
    f.rect(x - 4.5, y - 11, 9, 22, WHITE, INK, 2, 1) if vertical else f.rect(x - 11, y - 4.5, 22, 9, WHITE, INK, 2, 1)


def _dot(f, x, y): f.circle(x, y, 2.6, INK)


def _lamp(f, x, y):
    f.circle(x, y, 9, WHITE, INK, 2)
    for d in (-6.4, 6.4): f.line(x - 6.4, y + d, x + 6.4, y - d, INK, 1.5)


def _tv_virta(f):
    for x in range(14, 134, 20): pass
    f.rect(8, 18, 128, 32, "#e9ecef", METAL_EDGE, 2, 2)
    f.line(72, 12, 72, 56, MUTED, 1.5, "4 3")
    for x, y in ((24, 30), (44, 40), (58, 28), (88, 36), (108, 28), (122, 42)):
        f.circle(x, y, 5, HEAT_LIGHT, FORCE, 1.5); _t(f, x, y, r"+", FORCE, "middle", 10)
    _arr(f, 84, 61, 118, 61, INK, "motion"); _t(f, 124, 61, r"I", INK, "start")
    _t(f, 72, 8, r"\Delta Q", INK, "middle", 30)


def _loop(f, top=16, bot=58, l=20, r=124):
    _w(f, (l, top), (r, top), (r, bot), (l, bot), (l, top))


def _tv_resistanssi(f):
    _w(f, (20, 14), (61, 14)); _w(f, (83, 14), (124, 14), (124, 58), (20, 58), (20, 42)); _w(f, (20, 32), (20, 14))
    _cell(f, 20, 37) if False else None
    f.line(11, 34, 29, 34, INK, 3); f.line(15, 40, 25, 40, INK, 3)
    _res(f, 72, 14); _t(f, 72, 2, r"R", INK, "middle", 12)
    _dim(f, 61, 83, 28, r"U", INK, 9)
    _arr(f, 124, 28, 124, 46, INK, "motion"); _t(f, 130, 37, r"I", INK, "start")


def _tv_johdin(f):
    f.rect(14, 24, 96, 26, "#e9ecef", METAL_EDGE, 2, 2)
    f.path("M110,24 A7,13 0 0 1 110,50 A7,13 0 0 1 110,24 Z", "#cfd4da", METAL_EDGE, 2)
    _t(f, 62, 37, r"\rho", INK)
    _dim(f, 14, 110, 60, r"\ell", INK, 0)
    _t(f, 130, 37, r"A", INK, "start")
    _arr(f, 128, 29, 116, 34, INK, "motion")


def _tv_sarja(f):
    _w(f, (20, 14), (41, 14)); _w(f, (63, 14), (81, 14)); _w(f, (103, 14), (124, 14), (124, 58), (20, 58), (20, 42)); _w(f, (20, 32), (20, 14))
    f.line(11, 34, 29, 34, INK, 3); f.line(15, 40, 25, 40, INK, 3)
    _res(f, 52, 14); _res(f, 92, 14)
    _t(f, 52, 2, r"R_1", INK, "middle", 18); _t(f, 92, 2, r"R_2", INK, "middle", 18)
    _arr(f, 124, 28, 124, 46, INK, "motion"); _t(f, 130, 37, r"I", INK, "start")


def _tv_rinnan(f):
    _w(f, (20, 14), (110, 14)); _w(f, (20, 58), (110, 58)); _w(f, (20, 14), (20, 32)); _w(f, (20, 42), (20, 58))
    f.line(11, 34, 29, 34, INK, 3); f.line(15, 40, 25, 40, INK, 3)
    for x in (70, 110):
        _w(f, (x, 14), (x, 26)); _w(f, (x, 48), (x, 58)); _res(f, x, 37, True); _dot(f, x, 14); _dot(f, x, 58)
    _t(f, 78, 37, r"R_1", INK, "start", 18); _t(f, 118, 37, r"R_2", INK, "start", 18)
    _dim(f, 28, 28, 14, r"", INK, 0) if False else None


def _tv_haara(f):
    _w(f, (8, 37), (60, 37)); _w(f, (60, 37), (104, 14)); _w(f, (60, 37), (104, 60)); _dot(f, 60, 37)
    _arr(f, 14, 26, 42, 26, INK, "motion"); _t(f, 28, 14, r"I_1", INK)
    _arr(f, 78, 20, 98, 10, INK, "motion"); _t(f, 114, 12, r"I_2", INK)
    _arr(f, 78, 54, 98, 64, INK, "motion"); _t(f, 114, 62, r"I_3", INK)


def _tv_silmukka(f):
    _w(f, (20, 14), (41, 14)); _w(f, (63, 14), (81, 14)); _w(f, (103, 14), (124, 14), (124, 58), (20, 58), (20, 42)); _w(f, (20, 32), (20, 14))
    f.line(11, 34, 29, 34, INK, 3); f.line(15, 40, 25, 40, INK, 3)
    _res(f, 52, 14); _res(f, 92, 14)
    f.path("M72,24 A14,14 0 1 1 58,38", "none", MUTED, 2); f.path("M58,32 L54,40 L62,40 Z", MUTED)
    _t(f, 4, 37, r"\varepsilon", INK, "start", 16); _t(f, 52, 2, r"\Delta V_1", INK, "middle", 26); _t(f, 92, 2, r"\Delta V_2", INK, "middle", 26)


def _tv_teho(f):
    _w(f, (20, 14), (62, 14)); _w(f, (82, 14), (124, 14), (124, 58), (20, 58), (20, 42)); _w(f, (20, 32), (20, 14))
    f.line(11, 34, 29, 34, INK, 3); f.line(15, 40, 25, 40, INK, 3)
    _lamp(f, 72, 14)
    for a in (-50, 0, 50):
        sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a))
        f.line(72 + 13 * sa, 14 - 13 * ca, 72 + 18 * sa, 14 - 18 * ca, HEAT, 2, cap="round")
    _dim(f, 58, 86, 30, r"U", INK, 9)
    _arr(f, 124, 28, 124, 46, INK, "motion"); _t(f, 130, 37, r"I", INK, "start")


def _tv_sisainen(f):
    f.rect(10, 6, 46, 62, "none", MUTED, 1.5, 6, 'stroke-dasharray="4 3"')
    _w(f, (30, 14), (61, 14)); _w(f, (83, 14), (124, 14), (124, 58), (30, 58), (30, 54)); _w(f, (30, 14), (30, 16)); _w(f, (30, 37), (30, 42))
    _res(f, 30, 26, True)
    f.line(21, 45, 39, 45, INK, 3); f.line(25, 51, 35, 51, INK, 3)
    _res(f, 72, 14); _t(f, 72, 2, r"R", INK, "middle", 12)
    _t(f, 42, 48, r"\varepsilon", INK, "start", 12); _t(f, 38, 26, r"r", INK, "start", 10)
    _arr(f, 124, 28, 124, 46, INK, "motion"); _t(f, 130, 37, r"I", INK, "start")


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a circuit picture of the sign
    (work queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{varausta kulkee ajassa}", [r"\to\ \text{virta}"], r"I = \Delta Q/\Delta t", 130, _tv_virta, False),
        (r"\text{jännite ja virta tunnetaan}", [r"\to\ \text{resistanssi}"], r"U = RI", 100, _tv_resistanssi, False),
        (r"\text{johtimen mitat ja aine}", [r"\to\ \text{resistanssi}"], r"R = \rho\ell/A", 120, _tv_johdin, False),
        (r"\text{sarjaan kytketyt}", [r"\to\ \text{sama virta}"], r"R_\text{kok} = \Sigma R", 140, _tv_sarja, False),
        (r"\text{rinnan kytketyt}", [r"\to\ \text{sama jännite}"], r"1/R_\text{kok} = \Sigma 1/R", 150, _tv_rinnan, False),
        (r"\text{virta haarautuu}", [r"\to\ \text{haarapiste}"], r"\Sigma I_\text{t} = \Sigma I_\text{l}", 150, _tv_haara, False),
        (r"\text{suljettu silmukka}", [r"\to\ \text{jännitteet}"], r"\Sigma\Delta V = 0", 130, _tv_silmukka, False),
        (r"\text{laitteen teho tai energia}", [r"\to\ \text{teho}"], r"P = UI", 100, _tv_teho, False),
        (r"\text{paristolla on sisäinen vastus}", [r"\to\ \text{johda silmukalla}"], r"\Sigma\Delta V = 0", 130, _tv_sisainen, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9tv-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{piirrä kytkentä ensin, sitten tunnusmerkki}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä kytkentäkaavio ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on piirikuva. '
               'Varausta kulkee ajassa: virta on varaus jaettuna ajalla. Kuvassa johtimen poikkileikkauksen läpi kulkee positiivisia varauksia, varaus delta Q, ja virta I osoittaa oikealle. '
               'Jännite ja virta tunnetaan: resistanssi saadaan Ohmin laista, jännite on resistanssi kertaa virta. Kuvassa on paristo ja vastus R, jonka yli on jännite U ja jonka läpi kulkee virta I. '
               'Johtimen mitat ja aine: resistanssi on resistiivisyys kertaa pituus jaettuna poikkipinta-alalla. Kuvassa on johdin, jonka pituus on ell, poikkipinta-ala A ja aineen resistiivisyys rho. '
               'Sarjaan kytketyt: virta on sama ja kokonaisresistanssi on resistanssien summa. Kuvassa paristo ja kaksi vastusta R yksi ja R kaksi ovat peräkkäin samassa virtapiirissä, virta I. '
               'Rinnan kytketyt: jännite on sama ja kokonaisresistanssin käänteisluku on käänteislukujen summa. Kuvassa kaksi vastusta R yksi ja R kaksi on kytketty rinnan pariston yli. '
               'Virta haarautuu: haarapisteeseen tulevien virtojen summa on yhtä suuri kuin lähtevien. Kuvassa virta I yksi tulee haarapisteeseen ja jakautuu virroiksi I kaksi ja I kolme. '
               'Suljettu silmukka: jännitteiden summa on nolla. Kuvassa silmukassa ovat lähdejännite epsilon ja vastusten jännitteet delta V yksi ja delta V kaksi, ja nuoli kiertää silmukan. '
               'Laitteen teho tai energia: teho on jännite kertaa virta. Kuvassa lamppu on pariston yli, lampun jännite on U ja virta I. '
               'Paristolla on sisäinen vastus: napajännite johdetaan kiertämällä piiri, jännitteiden summa on nolla. Kuvassa pariston sisään on merkitty lähdejännite epsilon ja sisäinen vastus r katkoviivalla, ja ulkoinen vastus R on piirissä.')


# --- the hook answered ----------------------------------------------------------------------------------------
def mokki():
    """The cottage circuit: the 12 V battery on the left, the LED lights (a lamp) and the cool box (a resistor) in
    parallel; violet currents 4,5 A in the main wire, 0,50 A and 4,0 A in the branches. Not to scale."""
    f = Fig("fy9tv-mokki", 356, "Kytkentäkaavio, ei mittakaavassa. Vasemmalla 12 voltin akku, plusnapa ylhäällä. Akkuun on kytketty "
            "rinnan kaksi haaraa: LED-valot, joiden teho on 6,0 wattia, ja kylmälaukku, jonka teho on 48 wattia. Violetit "
            "virtanuolet: akun plusnavasta lähtee 4,5 ampeerin virta, joka jakautuu haarautumispisteessä 0,50 ampeerin virraksi "
            "LED-valoihin ja 4,0 ampeerin virraksi kylmälaukkuun. Haarojen virrat yhtyvät alajohtimessa ja palaavat akun "
            "miinusnapaan.", size=24)
    xb, x1, x2, yt, ybt, yc = 60, 250, 410, 70, 320, 195
    wire(f, (xb, yc - 8), (xb, yt), (x2, yt), (x2, yc - 32))
    wire(f, (x2, yc + 32), (x2, ybt), (xb, ybt), (xb, yc + 8))
    wire(f, (x1, yt), (x1, yc - 20)); wire(f, (x1, yc + 20), (x1, ybt))
    source(f, xb, yc)
    f.tex(xb + 34, yc - 22, r"+", "start", INK, size=24)
    f.tex(xb + 36, yc + 18, r"12\,\text{V}", "start", INK)
    node(f, x1, yt); node(f, x1, ybt)
    lamp(f, x1, yc)
    resistor(f, x2, yc, vertical=True)
    f.tex(x1 + 32, yc - 16, r"\text{LED}", "start", INK)
    f.tex(x1 + 32, yc + 18, r"6{,}0\,\text{W}", "start", INK)
    f.tex(x2 + 26, yc - 16, r"\text{kylmälaukku}", "start", INK)
    f.tex(x2 + 26, yc + 18, r"48\,\text{W}", "start", INK)
    current_head(f, (xb + x1) / 2, yt, "r")
    f.tex((xb + x1) / 2, yt - 30, r"4{,}5\,\text{A}", "middle", CUR)
    current_head(f, x1, yc + 72, "d")
    f.tex(x1 - 14, yc + 72, r"0{,}50\,\text{A}", "end", CUR)
    current_head(f, x2, yc + 72, "d")
    f.tex(x2 - 14, yc + 72, r"4{,}0\,\text{A}", "end", CUR)
    current_head(f, (xb + x1) / 2, ybt, "l")
    f.tex((xb + x1) / 2, ybt + 24, r"4{,}5\,\text{A}", "middle", CUR)
    return f.svg()


# --- the source model, for "Johda itse" ------------------------------------------------------------------------
def piiri():
    """The battery as a model: inside a dashed box the emf E (a source symbol) and the internal resistance R_s in
    series, the terminals + and - on the box's right edge, the voltage U between them; the external resistor R is
    connected to the terminals, and the violet current I runs from + through R back to -. No numbers."""
    f = Fig("fy9tv-piiri", 330, "Kytkentäkaavio, ei lukuarvoja. Vasemmalla katkoviivalaatikko, paristo. Sen sisällä on "
            "sarjassa lähdejännite E, piirretty jännitelähteen merkillä, ja sisäinen resistanssi R s, piirretty vastuksena. "
            "Laatikon oikeassa reunassa ovat pariston navat, plusnapa ylhäällä ja miinusnapa alhaalla, ja niiden välissä "
            "napajännite U. Napoihin on kytketty ulkoinen vastus R. Violetti virta I kulkee plusnavasta vastuksen R kautta "
            "takaisin miinusnapaan.", size=24)
    xs, xt, xR, yt, yb = 150, 310, 470, 60, 290
    f.rect(50, 28, xt - 50, 254, "none", MUTED, 2.5, 12, extra='stroke-dasharray="9 7"')
    f.tex(64, 262, r"\text{paristo}", "start", MUTED, size=18)
    wire(f, (xs, 142), (xs, yt), (xt, yt), (xR, yt), (xR, 140))
    wire(f, (xs, 158), (xs, 177))                                          # from the source to R_s: one unbroken series circuit
    wire(f, (xR, 220), (xR, yb - 30), (xt, yb - 30), (xs, yb - 30), (xs, 233))
    source(f, xs, 150)
    f.tex(xs + 34, 134, r"+", "start", INK, size=22)
    f.tex(xs - 34, 150, r"E", "end", INK)
    resistor(f, xs, 205, vertical=True, length=56)
    f.tex(xs - 26, 205, r"R_\text{s}", "end", INK)
    node(f, xt, yt); node(f, xt, yb - 30)
    f.tex(xt + 14, yt + 24, r"+", "start", INK, size=22)
    f.tex(xt + 14, yb - 30 - 24, r"-", "start", INK, size=22)
    f.arrow(xt - 30, yb - 44, xt - 30, yt + 14, MUTED, 2.5, 12)
    f.tex(xt - 42, (yt + yb - 30) / 2, r"U", "end", MUTED)
    resistor(f, xR, 180, vertical=True, length=80)
    f.tex(xR + 24, 180, r"R", "start", INK)
    current_head(f, (xt + xR) / 2, yt, "r")
    f.tex((xt + xR) / 2, yt - 26, r"I", "middle", CUR)
    current_head(f, (xt + xR) / 2, yb - 30, "l")
    return f.svg()


# --- the source as a graph ------------------------------------------------------------------------------------
def napa():
    """The terminal voltage against the current: a falling straight line from E on the U axis to I_k on the I axis,
    with a slope triangle Delta I, Delta U. Schematic: no numbers on the axes."""
    f = Fig("fy9tv-napa", 380, "Kaavakuva, ei lukuarvoja: pariston napajännite U virran I funktiona. Laskeva suora alkaa "
            "pystyakselilta lähdejännitteen E kohdalta ja leikkaa vaaka-akselin oikosulkuvirran I k kohdalla. Suoralle on "
            "piirretty kulmakertoimen kolmio, jonka vaakasivu on delta I ja pystysivu delta U; kulmakerroin on miinus R s. "
            "Suoran yläpäässä, pienillä virroilla, napajännite on lähes E.", size=24)
    ax = Axes(f, (80, 320), (470, 60), x=(0, 10), y=(0, 6), xticks=[], yticks=[], xlabel=r"I", ylabel=r"U", grid=False,
              origin_label=True)
    E, Ik = 5.0, 9.0
    line = lambda i: E - E / Ik * i
    ax.line([(0, E), (Ik, 0)], INK, 3)
    f.circle(ax.X(0), ax.Y(E), 6, COLD); f.tex(ax.X(0) - 12, ax.Y(E), r"E", "end", COLD)
    f.circle(ax.X(Ik), ax.Y(0), 6, HOT); f.tex(ax.X(Ik), ax.Y(0) + 26, r"I_\text{k}", "middle", HOT)
    a, b = 2.5, 6.0
    f.line(ax.X(a), ax.Y(line(a)), ax.X(b), ax.Y(line(a)), MUTED, 2, "6 5")
    f.line(ax.X(b), ax.Y(line(a)), ax.X(b), ax.Y(line(b)), MUTED, 2, "6 5")
    f.tex((ax.X(a) + ax.X(b)) / 2, ax.Y(line(a)) - 20, r"\Delta I", "middle", MUTED)
    f.tex(ax.X(b) + 12, (ax.Y(line(a)) + ax.Y(line(b))) / 2, r"\Delta U", "start", MUTED)
    f.tex(ax.X(5.6), ax.Y(4.6), r"\text{kulmakerroin } {-R_\text{s}}", "start", INK)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "mokki": mokki, "piiri": piiri, "napa": napa}
REUSE = {"kartta": "reveals: the key laws of FY6 direct-current circuits, power and sources",
         "mokki": "reveals: 0,50 A + 4,0 A = 4,5 A from a 12 V battery to 6,0 W and 48 W in parallel",
         "piiri": "safe: the source model E and R_s in series with an external R, no numbers",
         "napa": "safe: the (I, U) line of a source with E, I_k and the slope -R_s, no numbers"}
