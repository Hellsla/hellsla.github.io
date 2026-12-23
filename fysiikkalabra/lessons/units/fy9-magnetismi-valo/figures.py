"""Figures of the FY9 unit fy9-magnetismi-valo (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures
fy9-magnetismi-valo` writes them into content/fi/units/fy9-magnetismi-valo/unit.md. The unit is Finnish, so the
decimal sign is a comma. Colours (FY7 brief): magnetic field #2b8a3e (x into the page), electric field #8a5f22,
current #7048e8; force red, velocity blue (CLAUDE.md); heat loss dark brown-red (orange is acceleration).

hero        the Why scene: an archipelago in cross-section, the mainland's transformer kiosk on the left, a sea
            cable along the seabed, the island's kiosk and two red cottages with lit windows on the right (no text,
            no people)
kartta      the recognition chart of the review (Mistä tunnistan, mitä lakia käytän?): task signs -> the law or method
siirto      the hook to scale: the same 40 kW through a 0,50 ohm cable at 230 V and at 20 kV, the share lost as heat
            drawn to scale (38 % and 0,005 %) with the currents
ympyra      a positive particle in a uniform field into the page: the circular path, the velocity tangent and the
            magnetic force towards the centre at four points (counterclockwise on the page)
rajakulma   the critical angle for "Johda itse": light from a lamp in the denser medium n_1 meets the surface at the
            critical angle, the refracted ray runs along the surface (alpha_2 = 90 degrees); a steeper-angled ray is
            totally reflected (no numbers)
"""
import math
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, SAND_DARK, HEAT, HEAT_LIGHT, HOT,
                    HOT_LIGHT, COLD, COLD_LIGHT, WATER, WATER_LIGHT, ICE, IRON, ALUMINIUM, METAL_EDGE, COPPER, GOOD,
                    GOOD_LIGHT, n, fi)
import herolib as H

figlib.set_language({}, ",")

FIELD, EFIELD, CURRENT, FORCE, VEL = GOOD, "#8a5f22", "#7048e8", HOT, COLD
LAMP = "#ffd43b"
LOSS = "#8f3b1b"        # power lost as heat: a dark brown-red, not the orange of acceleration

# the hook (computed here and in sovella/answers.py "inq-hook-*", quoted in unit.md and inquiry.json)
P_HOOK = 40e3          # W
R_HOOK = 0.50          # ohm, both conductors of the 1,0 km cable together
U_LOW, U_HIGH = 230.0, 20e3

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def hero():
    """An archipelago in cross-section at dusk: the mainland on the left with a lattice pylon line ending at a grey
    transformer kiosk; from it a dark sea cable runs down the rocky shore, along the sandy seabed under the water and
    up to the island on the right, where a second kiosk feeds a red cottage with a lit window, a birch and a spruce
    behind it. Far islands line the horizon; a few fish and stones on the seabed."""
    f = H.hero("fy9mv-hero", "Kuvitus: saaristomaisema poikkileikkauksena iltahämärässä. Vasemmalla mantereen rannalla "
               "voimajohdon pylväs ja harmaa muuntamo. Muuntamosta lähtee tumma merikaapeli, joka laskeutuu kalliorantaa "
               "pitkin meren pohjaan, kulkee hiekkapohjaa pitkin veden alla ja nousee oikealla saareen. Saaressa on toinen "
               "pieni muuntamo ja punainen mökki, jonka ikkunasta loistaa valo. Mökin takana koivu ja kuusi, "
               "taivaanrannassa kaukaisia saaria.")
    H.sky(f, "fy9mv", 360, "#a5c8e8", "#f6e3c8")
    H.sun(f, "fy9mv", 640, 300, 40, rays=False)
    # far islands on the horizon
    for x0, w, h in ((330, 160, 26), (520, 90, 18), (720, 150, 24)):
        f.path(f"M{x0},362 Q{x0 + w * 0.3},{362 - h} {x0 + w / 2},{362 - h} Q{x0 + w * 0.7},{362 - h} {x0 + w},362 Z", "#4c7a5a")
        H.forest(f, 362 - h * 0.7, h * 0.9, 14, "#3d6b4c", seed=x0, x0=x0 + w * 0.2, x1=x0 + w * 0.8, depth=int(h * 0.7))
    # the sea in cross-section
    surf = 362
    f.rect(0, surf, 1200, 238, H.grad(f, "fy9mv-sea", WATER_LIGHT, "#1d4f7f"), None, 0)
    for x in range(300, 900, 46):
        f.path(f"M{x},{surf + 8} q12,-6 24,0", "none", WHITE, 2, extra='stroke-opacity="0.7" stroke-linecap="round"')
    # the seabed
    bed = "M0,600 L0,540 Q200,548 300,560 Q600,580 900,558 Q1000,548 1200,540 V600 Z"
    f.path(bed, H.grad(f, "fy9mv-bed", SAND, "#b08a4a"), INK, 2.5)
    for k, (x, y, r) in enumerate(((420, 574, 9), (455, 578, 6), (760, 572, 11), (800, 575, 7))):
        f.add(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.5}" ry="{r}" fill="{IRON}" stroke="{INK}" stroke-width="2"/>')
    # the mainland: a rocky shore sloping into the sea
    land_l = "M0,330 L230,330 Q262,334 290,362 Q330,420 340,470 Q350,520 300,560 L0,560 Z"
    f.path(land_l, H.grad(f, "fy9mv-rockl", "#9aa3a8", "#6c757d"), INK, 3)
    f.path("M0,330 L230,330 Q246,331 256,338 L0,338 Z", "#5c9a5c", INK, 2)
    # the island
    land_r = "M1200,326 L960,326 Q930,330 905,362 Q868,420 862,470 Q856,520 900,558 L1200,558 Z"
    f.path(land_r, H.grad(f, "fy9mv-rockr", "#9aa3a8", "#6c757d"), INK, 3)
    f.path("M1200,326 L960,326 Q944,327 932,336 L1200,336 Z", "#5c9a5c", INK, 2)
    # the pylon line and the mainland kiosk
    arms = H.pylon(f, 60, 330, 170, 0.9)
    k_x, k_y = 150, 330
    f.rect(k_x, k_y - 70, 70, 70, ALUMINIUM, INK, 3, 3)
    f.path(f"M{k_x - 6},{k_y - 70} L{k_x + 35},{k_y - 88} L{k_x + 76},{k_y - 70} Z", IRON, INK, 3)
    f.rect(k_x + 12, k_y - 54, 22, 54, METAL_EDGE, INK, 2)
    for i in range(3): f.line(k_x + 42, k_y - 52 + 10 * i, k_x + 62, k_y - 52 + 10 * i, INK, 2)
    for a in arms[2:]: H.wire(f, a, (k_x + 35, k_y - 88), 14, INK, 2)
    # the island kiosk and the cottages
    q_x = 975
    f.rect(q_x, 326 - 52, 52, 52, ALUMINIUM, INK, 3, 3)
    f.path(f"M{q_x - 5},{326 - 52} L{q_x + 26},{326 - 66} L{q_x + 57},{326 - 52} Z", IRON, INK, 3)
    for i in range(3): f.line(q_x + 12, 326 - 40 + 9 * i, q_x + 40, 326 - 40 + 9 * i, INK, 2)
    H.spruce(f, 1150, 326, 130)
    H.birch(f, 1060, 326, 120)
    H.red_house(f, 1040, 326, 110, 70)
    # lit windows: the red_house windows painted warm
    for wx in (1070,):
        f.rect(wx, 326 - 70 * 0.72, 40, 70 * 0.4, LAMP, INK, 2)
        f.line(wx + 20, 326 - 70 * 0.72, wx + 20, 326 - 70 * 0.32, WHITE, 3)
    # the cable: underground from the kiosk, down the shore, along the seabed and up to the island kiosk
    cable = (f"M{k_x + 35},{k_y} L{k_x + 35},{k_y + 14} Q{k_x + 60},{k_y + 20} 250,350 Q305,400 318,470 Q330,535 380,552 "
             f"Q600,570 820,552 Q880,540 885,470 Q890,400 930,350 Q960,340 {q_x + 26},340 L{q_x + 26},326")
    f.path(cable, "none", INK, 9, extra='stroke-linecap="round" stroke-linejoin="round"')
    f.path(cable, "none", COPPER, 3, extra='stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="14 10"')
    # fish
    for x, y, s in ((520, 470, 1.0), (580, 500, 0.8), (690, 450, 0.9)):
        f.path(f"M{x},{y} q{18 * s},{-10 * s} {36 * s},0 q{-18 * s},{10 * s} {-36 * s},0 Z", "#8fb0c8", INK, 1.5)
        f.path(f"M{x + 36 * s},{y} l{10 * s},{-7 * s} v{14 * s} Z", "#8fb0c8", INK, 1.5)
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


def _mv_kentta(f, x0=6, y0=4, x1=138, y1=70):
    """The magnetic field into the page: crosses."""
    for x in range(int(x0) + 8, int(x1), 22):
        for y in range(int(y0) + 8, int(y1), 22):
            f.line(x - 3, y - 3, x + 3, y + 3, MUTED, 1.5, cap="round"); f.line(x - 3, y + 3, x + 3, y - 3, MUTED, 1.5, cap="round")


def _mv_hiukkanen(f):
    _mv_kentta(f)
    f.circle(50, 48, 6, HEAT_LIGHT, FORCE, 2); f.line(47, 48, 53, 48, INK, 2); f.line(50, 45, 50, 51, INK, 2)
    _arr(f, 58, 48, 100, 48, VELOCITY, "motion"); _t(f, 106, 48, r"\overline{v}", VELOCITY, "start")
    _arr(f, 50, 42, 50, 16); _t(f, 56, 24, r"\overline{F}_\text{M}", FORCE, "start", 24)
    _t(f, 113, 23, r"\overline{B}", INK, "middle", 8)


def _mv_johdin(f):
    _mv_kentta(f)
    f.rect(26, 40, 92, 8, "#e9ecef", METAL_EDGE, 2, 2)
    _arr(f, 44, 44, 92, 44, INK, "motion"); _t(f, 98, 44, r"I", INK, "start", 8)
    _arr(f, 72, 40, 72, 14); _t(f, 80, 24, r"\overline{F}_\text{M}", FORCE, "start", 24)
    _t(f, 113, 23, r"\overline{B}", INK, "middle", 8)


def _mv_ympyra(f):
    _mv_kentta(f)
    cx, cy, r = 62, 37, 24
    f.circle(cx, cy, r, "none", COLD, 2)
    px, py = cx, cy + r
    f.circle(px, py, 5, HEAT_LIGHT, FORCE, 2)
    _arr(f, px + 5, py, px + 30, py, VELOCITY, "motion"); _t(f, px + 36, py - 2, r"\overline{v}", VELOCITY, "start")
    _arr(f, px, py - 5, px, py - 20, FORCE); _t(f, px - 8, py - 14, r"\overline{F}_\text{M}", FORCE, "end", 24)
    f.line(cx, cy, cx + r * 0.7, cy - r * 0.7, MUTED, 1.2, "3 3"); _t(f, cx + 18, cy - 10, r"r", INK, "start", 8)


def _mv_induktio(f):
    for k, x in enumerate((92, 102, 112)): f.path(f"M{x},18 Q{x + 8},37 {x},56", "none", INK, 2.2)
    f.rect(14, 28, 22, 18, "#ffd8d8", INK, 2, 2); f.rect(36, 28, 22, 18, "#d8e6ff", INK, 2, 2)
    _t(f, 25, 37, r"N", INK, "middle", 8); _t(f, 47, 37, r"S", INK, "middle", 8)
    _arr(f, 60, 37, 84, 37, VELOCITY, "motion"); _t(f, 72, 24, r"\overline{v}", VELOCITY)
    _t(f, 122, 37, r"e", INK, "start", 8); _t(f, 102, 8, r"\Phi", INK, "middle", 8)


def _mv_muuntaja(f):
    f.rect(48, 12, 48, 50, "none", "#868e96", 8, 2)
    for y in range(20, 56, 8): f.path(f"M44,{y} q8,4 0,8", "none", INK, 2)
    for y in range(20, 56, 8): f.path(f"M100,{y} q8,4 0,8", "none", INK, 2)
    _t(f, 22, 37, r"N_1", INK, "middle", 18); _t(f, 24, 62, r"U_1", INK, "middle", 18)
    _t(f, 122, 37, r"N_2", INK, "middle", 18); _t(f, 122, 62, r"U_2", INK, "middle", 18)


def _mv_generaattori(f):
    """The coil turns about the dashed axis in its own plane, across the field, so the flux through it changes."""
    _mv_kentta(f, x1=110)
    f.line(28, 45, 134, 45, MUTED, 1.5, "5 3")
    f.rect(47, 23, 44, 44, "none", INK, 3, 2)
    a = [(118 + 5 * math.cos(math.radians(t)), 45 + 13 * math.sin(math.radians(t))) for t in (40, 310)]   # round the axis: a flat ellipse seen from the side
    f.path(f"M{n(a[0][0])},{n(a[0][1])} A5,13 0 1 1 {n(a[1][0])},{n(a[1][1])}", "none", HEAT, 2.2)
    f.path("M124,41 L117.5,36 L125,33 Z", HEAT)
    _t(f, 118, 22, r"\omega", HEAT, "middle", 8)
    _t(f, 69, 34, r"A", INK, "middle", 8); _t(f, 25, 23, r"\overline{B}", INK, "middle", 8)


def _mv_taittuminen(f):
    f.rect(6, 4, 132, 33, "#fbfaf6", None, 0); f.rect(6, 37, 132, 33, "#cfe5f5", None, 0)
    f.line(6, 37, 138, 37, INK, 2)
    f.line(72, 8, 72, 66, MUTED, 1.5, "4 3")
    a, b = math.radians(40), math.radians(25)
    _arr(f, 72 - 40 * math.sin(a), 37 - 40 * math.cos(a), 72, 37, HEAT, "motion")
    _arr(f, 72, 37, 72 + 40 * math.sin(b), 37 + 40 * math.cos(b), HEAT, "motion")
    _t(f, 70, 18, r"\alpha", INK, "end", 8); _t(f, 78, 56, r"\beta", INK, "start", 8)
    _t(f, 118, 12, r"n_1", INK, "start", 8); _t(f, 118, 60, r"n_2", INK, "start", 8)


def _mv_kokonaisheijastus(f):
    f.rect(6, 4, 132, 33, "#fbfaf6", None, 0); f.rect(6, 37, 132, 33, "#cfe5f5", None, 0)
    f.line(6, 37, 138, 37, INK, 2); f.line(72, 8, 72, 66, MUTED, 1.5, "4 3")
    a = math.radians(42)
    _arr(f, 72 - 40 * math.sin(a), 37 + 40 * math.cos(a), 72, 37, HEAT, "motion")
    _arr(f, 72, 37, 72 + 40 * math.sin(a), 37 + 40 * math.cos(a), HEAT, "motion")
    _t(f, 66, 52, r"\alpha_\text{r}", INK, "end", 14)
    _t(f, 118, 12, r"n_2", INK, "start", 8); _t(f, 118, 60, r"n_1", INK, "start", 8)


def _mv_hila(f):
    f.line(40, 4, 40, 70, INK, 4)
    for y in (18, 30, 42, 54): f.line(40, y - 3, 40, y + 3, "#fbfaf6", 5)
    _arr(f, 6, 37, 36, 37, COLD, "motion")
    a = math.radians(30)
    _arr(f, 44, 37, 44 + 78 * math.cos(a), 37 - 78 * math.sin(a) * 0.5, HEAT, "motion")
    _arr(f, 44, 37, 124, 37, HEAT, "motion")
    f.path(f"M70,37 A26,26 0 0 0 {n(44 + 26 * math.cos(a))},{n(37 - 26 * math.sin(a) * 0.5)}", "none", INK, 1.5)
    _t(f, 78, 30, r"\alpha", INK, "start", 8)
    f.line(32, 18, 32, 30, INK, 1.5); f.line(29, 18, 35, 18, INK, 1.5); f.line(29, 30, 35, 30, INK, 1.5); _t(f, 26, 24, r"d", INK, "end", 8)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign
    (work queue 44.7, teacher 2026-12-03; the magnetic field into the page is drawn as crosses). A row is (sign, choice
    lines, law, pill width, picture, law on a row of its own). Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{hiukkanen liikkuu kentässä}", [r"\to\ \text{voima}"], r"F_\text{M} = QvB_\perp", 130, _mv_hiukkanen, False),
        (r"\text{virtajohdin kentässä}", [r"\to\ \text{voima}"], r"F_\text{M} = I\ell B_\perp", 130, _mv_johdin, False),
        (r"\text{hiukkanen kiertää ympyrää}", [r"\to\ \text{keskeisvoima}"], r"r = mv/(QB)", 130, _mv_ympyra, False),
        (r"\text{magneettivuo muuttuu}", [r"\to\ \text{induktio}"], r"e = -N\Delta\Phi/\Delta t", 170, _mv_induktio, True),
        (r"\text{muuntaja}", [r"\to\ \text{kierrokset ja jännite}"], r"N_1/N_2 = U_1/U_2", 150, _mv_muuntaja, True),
        (r"\text{generaattori pyörii}", [r"\to\ \text{huippujännite}"], r"u_0 = NAB\,2\pi f", 150, _mv_generaattori, False),
        (r"\text{valo kulkee aineesta toiseen}", [r"\to\ \text{taittuminen}"], r"\text{Snellin laki}", 130, _mv_taittuminen, True),
        (r"\text{valo ei pääse ulos aineesta}", [r"\to\ \text{kokonaisheijastus}"], r"\sin\alpha_\text{r} = n_2/n_1", 170, _mv_kokonaisheijastus, True),
        (r"\text{valo osuu hilaan}", [r"\to\ \text{interferenssi}"], r"d\sin\alpha = n\lambda", 150, _mv_hila, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9mv-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{kuva ja suunnat ensin, sitten tunnusmerkki}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Tee ensin kuva ja merkitse suunnat, ja katso sitten, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. '
               'Hiukkanen liikkuu kentässä: magneettinen voima on varaus kertaa nopeus kertaa kohtisuora magneettivuon tiheys. Kuvassa positiivinen hiukkanen liikkuu nopeudella v kentässä B ja voima F M on kohtisuorassa nopeutta vastaan. '
               'Virtajohdin kentässä: voima on virta kertaa johtimen pituus kertaa kohtisuora magneettivuon tiheys. Kuvassa johtimessa kulkee virta I kentässä B ja voima F M on kohtisuorassa johdinta vastaan. '
               'Hiukkanen kiertää ympyrää: magneettinen voima on keskeisvoima, ja säde on massa kertaa nopeus jaettuna varauksen ja magneettivuon tiheyden tulolla. Kuvassa hiukkanen kiertää kentässä ympyrärataa, nopeus v on tangentin suuntainen ja voima F M osoittaa keskipisteeseen. '
               'Magneettivuo muuttuu: käämiin indusoituva jännite on miinus kierrosluku kertaa vuon muutos jaettuna ajalla. Kuvassa magneetti liikkuu nopeudella v kohti käämiä ja käämin läpi menevä vuo Φ muuttuu, jolloin indusoituu jännite e. '
               'Muuntaja: kierroslukujen suhde on jännitteiden suhde. Kuvassa on rautasydän ja sen ympärillä kaksi käämiä, kierrosluvut N yksi ja N kaksi ja jännitteet U yksi ja U kaksi. '
               'Generaattori pyörii: indusoituvan jännitteen huippuarvo on kierrosluku kertaa pinta-ala kertaa magneettivuon tiheys kertaa kaksi pii kertaa taajuus. Kuvassa suorakulmainen kela, pinta-ala A, pyörii magneettikentässä B kulmanopeudella omega kelan tasossa olevan, kenttää B vastaan kohtisuoran akselin ympäri. '
               'Valo kulkee aineesta toiseen: taittumisessa käytetään Snellin lakia. Kuvassa valo tulee aineesta n yksi aineeseen n kaksi tulokulmalla alfa ja taittuu kulmaan beeta pinnan normaaliin nähden. '
               'Valo ei pääse ulos aineesta: kokonaisheijastuksen rajakulman sini on taitekertoimien suhde. Kuvassa valo osuu aineesta n yksi rajapintaan rajakulmalla alfa r ja heijastuu takaisin. '
               'Valo osuu hilaan: hilayhtälö on rakovälin ja kulman sinin tulo yhtä suuri kuin kertaluku kertaa aallonpituus. Kuvassa valo osuu hilaan, jonka rakoväli on d, ja taipuu suuntaan, jonka kulma on alfa.')


def siirto():
    """The hook to scale: one bar of 40 kW per transmission voltage. The brown-red part is what the cable turns into
    internal energy (R I^2), drawn to scale: 37,8 % at 230 V, 0,005 % at 20 kV (a hair line, labelled). The current
    in each case is written in the current's violet."""
    f = Fig("fy9mv-siirto", 360, "Kaavakuva mittakaavassa: sama 40 kilowatin teho siirretään kaapelilla, jonka resistanssi "
            "on 0,50 ohmia. Ylempi palkki: jännitteellä 230 volttia virta on 174 ampeeria, ja palkin ruskeanpunainen osa, "
            "kaapelin sisäenergiaksi muuttuva teho 15 kilowattia, on 38 prosenttia koko palkista. Alempi palkki: "
            "jännitteellä 20 kilovolttia virta on 2,0 ampeeria, ja sisäenergiaksi muuttuu vain 2,0 wattia, 0,005 prosenttia, "
            "mikä on palkissa ohuempi kuin viiva.", size=24)
    x0, W, hbar = 24, 552, 46
    f.tex(300, 22, r"P = 40\,\text{kW},\ R = 0{,}50\,\Omega", "middle", INK)
    rows = []
    for U in (U_LOW, U_HIGH):
        I = P_HOOK / U
        rows.append((U, I, R_HOOK * I ** 2))
    for k, (U, I, Ph) in enumerate(rows):
        y = 74 + k * 140
        f.tex(x0, y, (r"U = 230\,\text{V}" if k == 0 else r"U = 20\,\text{kV}"), "start", INK)
        f.tex(x0 + W, y, (r"I \approx 174\,\text{A}" if k == 0 else r"I = 2{,}0\,\text{A}"), "end", CURRENT)
        yb = y + 26
        share = Ph / P_HOOK
        wl = max(W * share, 2)
        f.rect(x0, yb, W, hbar, GLASS, INK, 2.5, 4)
        f.rect(x0 + W - wl, yb, wl, hbar, LOSS, None, 0)
        f.rect(x0, yb, W, hbar, "none", INK, 2.5, 4)
        if k == 0:
            f.tex(x0 + 12, yb + hbar / 2, r"\text{perille } 25\,\text{kW}", "start", INK, size=24)
            f.tex(x0 + W - 12, yb + hbar / 2, r"15\,\text{kW}", "end", WHITE, size=24)
            f.tex(x0 + W, yb + hbar + 24, r"\text{häviö } 38\,\%", "end", LOSS, size=24)
        else:
            f.tex(x0 + 12, yb + hbar / 2, r"\text{perille lähes } 40\,\text{kW}", "start", INK, size=24)
            f.tex(x0 + W, yb + hbar + 24, r"\text{häviö } 2{,}0\,\text{W} = 0{,}005\,\%", "end", LOSS, size=24)
    return f.svg()


def _cross(f, x, y, a=7):
    f.line(x - a, y - a, x + a, y + a, FIELD, 2.4)
    f.line(x - a, y + a, x + a, y - a, FIELD, 2.4)


def ympyra():
    """A positive particle in a uniform magnetic field into the page (green crosses). The dashed circle is its path,
    counterclockwise on the page. At the bottom, right, top and left points the velocity (blue) is tangent and the
    magnetic force (red) points to the centre; one of each is labelled, and the radius r is marked."""
    f = Fig("fy9mv-ympyra", 420, "Kaavakuva: positiivinen hiukkanen homogeenisessa magneettikentässä, joka osoittaa "
            "paperiin sisään (vihreät ristit). Hiukkasen rata on katkoviivalla piirretty ympyrä, jota se kiertää "
            "vastapäivään. Neljässä radan kohdassa sininen nopeusnuoli on radan suuntainen ja punainen magneettisen "
            "voiman nuoli osoittaa ympyrän keskipisteeseen, kohtisuoraan nopeutta vastaan. Säde r on merkitty "
            "keskipisteestä rataan.", size=24)
    cx, cy, R = 250, 214, 140
    for i in range(8):
        for j in range(6):
            x, y = 40 + 62 * i, 34 + 72 * j
            if abs(math.hypot(x - cx, y - cy) - R) < 34 or math.hypot(x - cx, y - cy) < 26: continue
            if x > 470: continue
            _cross(f, x, y)
    f.circle(cx, cy, R, "none", INK, 2.5)
    f.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GLASS}" stroke-width="2.5" stroke-dasharray="10 8"/>')
    f.circle(cx, cy, 5, INK)
    f.line(cx, cy, cx + R * math.cos(math.radians(-40)), cy + R * math.sin(math.radians(-40)), INK, 2, "6 5")
    f.tex(cx + 62, cy - 30, r"r", "middle", INK)
    # four points: (angle on the page, velocity direction) for counterclockwise motion on the page
    for deg in (90, 0, 270, 180):        # bottom, right, top, left (SVG angle: y down)
        a = math.radians(deg)
        px, py = cx + R * math.cos(a), cy + R * math.sin(a)
        tx, ty = math.sin(a), -math.cos(a)          # tangent for counterclockwise on screen
        f.arrow(px, py, px + 78 * tx, py + 78 * ty, VEL, 4, 15)
        f.arrow(px, py, px - 62 * math.cos(a), py - 62 * math.sin(a), FORCE, 4, 15)
        f.circle(px, py, 12, HOT_LIGHT, INK, 2)
        f.tex(px, py, r"+", "middle", INK, size=20)
    bx, by = cx, cy + R
    f.tex(bx + 84, by + 4, r"\overline{v}", "start", VEL)
    f.tex(bx + 14, by - 40, r"\overline{F}_\text{M}", "start", FORCE)
    f.tex(590, 402, r"\overline{B}\ \text{paperiin}", "end", FIELD, bg=True)
    return f.svg()


# --- light rays (as in lessons/FY7/fy7-12/figures.py: rays #e64980, normals dashed grey, water gradient) ---------
RAY = "#e64980"


def _ray(f, pts, w=3, opacity=1.0, arrow_at=None):
    """A light ray along the points; a small filled arrowhead in the middle of segment arrow_at shows its direction."""
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts)
    op = f' stroke-opacity="{opacity:g}"' if opacity < 1 else ""
    f.add(f'<path d="{d}" fill="none" stroke="{RAY}" stroke-width="{w:g}" stroke-linejoin="round" stroke-linecap="round"{op}/>')
    if arrow_at is not None:
        (x1, y1), (x2, y2) = pts[arrow_at], pts[arrow_at + 1]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2 + ux * 6, (y1 + y2) / 2 + uy * 6
        h, hw = 13, 6
        fo = f' fill-opacity="{opacity:g}"' if opacity < 1 else ""
        f.add(f'<path d="M{n(mx)},{n(my)} L{n(mx - ux * h - uy * hw)},{n(my - uy * h + ux * hw)} '
              f'L{n(mx - ux * h + uy * hw)},{n(my - uy * h - ux * hw)} Z" fill="{RAY}"{fo}/>')


def _arc(f, cx, cy, r, a1, a2, color=INK, w=1.5):
    """An angle arc around (cx, cy) from direction a1 to a2 (degrees, 0 = right, 90 = down, SVG y down)."""
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 1 if a2 > a1 else 0
    f.path(f"M{n(p1[0])},{n(p1[1])} A{r},{r} 0 {large},{sweep} {n(p2[0])},{n(p2[1])}", stroke=color, w=w)


def rajakulma():
    """The critical angle, no numbers: a lamp at the bottom of the denser medium n_1 (water, below) sends two rays to
    the surface. The first meets it at the critical angle alpha_r from the dashed normal; its refracted ray runs along
    the surface into the medium n_2, alpha_2 = 90 degrees, and a weak part reflects. The second, at a larger angle,
    is totally reflected back into n_1. Drawn with n_1 = 1,33 for the geometry."""
    f = Fig("fy9mv-rajakulma", 330, "Kaavakuva, ei lukuarvoja. Alhaalla on aine, jonka taitekerroin n 1 on suurempi, ja ylhäällä "
            "aine, jonka taitekerroin n 2 on pienempi. Pohjalla oleva lamppu lähettää kaksi valonsädettä rajapintaan. "
            "Osumakohtiin on piirretty pinnan normaali katkoviivana. Vasemman säteen tulokulma on rajakulma alfa r: "
            "taittunut säde kulkee pitkin rajapintaa, eli taitekulma alfa 2 on 90 astetta, ja heikko osa heijastuu "
            "takaisin. Oikean säteen tulokulma on rajakulmaa suurempi: valo ei taitu ylempään aineeseen, vaan koko säde "
            "heijastuu takaisin, eli tapahtuu kokonaisheijastuminen.", size=24)
    ys, lx, ly = 150, 110, 300
    f.rect(12, ys, 576, 318 - ys, H.grad(f, "fy9mv-rk-water", WATER_LIGHT, WATER))
    f.line(12, ys, 588, ys, INK, 2)
    crit = math.degrees(math.asin(1 / 1.33))
    hits = [(lx + (ly - 10 - ys) * math.tan(math.radians(d)), d) for d in (crit, 66.0)]
    for hx, d in hits:
        f.line(hx, 56, hx, 236, MUTED, 1.5, "6 5")
        _ray(f, [(lx, ly - 10), (hx, ys)], arrow_at=0)
    (h1, d1), (h2, d2) = hits
    # 1: at the critical angle the refracted ray runs along the surface; a weak part reflects
    _ray(f, [(h1, ys - 3), (h1 + 125, ys - 3)], arrow_at=0)
    _ray(f, [(h1, ys), (h1 + 60 * math.sin(math.radians(d1)), ys + 60 * math.cos(math.radians(d1)))], w=2.5, opacity=0.6)
    _arc(f, h1, ys, 40, 90 + d1, 90)
    a = math.radians(90 + d1 / 2)
    f.tex(h1 + 66 * math.cos(a), ys + 66 * math.sin(a), r"\alpha_\text{r}", "middle")
    _arc(f, h1, ys, 34, 270, 360)
    f.tex(h1 + 40, ys - 54, r"\alpha_2 = 90^\circ", "start")
    # 2: total internal reflection
    L2 = (584 - h2) / math.sin(math.radians(d2))
    _ray(f, [(h2, ys), (h2 + L2 * math.sin(math.radians(d2)), ys + L2 * math.cos(math.radians(d2)))], arrow_at=0)
    _arc(f, h2, ys, 34, 90 + d2, 90)
    f.tex(h2, 34, r"\alpha_1 > \alpha_\text{r}", "middle")
    # the lamp
    f.rect(lx - 16, ly - 12, 32, 18, IRON, INK, 2, 3)
    f.circle(lx, ly - 14, 11, HEAT_LIGHT, INK, 2)
    f.tex(24, 100, r"n_2", "start")
    f.tex(24, 186, r"n_1", "start")
    f.tex(584, 290, r"\text{kokonaisheijastuminen}", "end", WHITE)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "siirto": siirto, "ympyra": ympyra, "rajakulma": rajakulma}
REUSE = {"kartta": "reveals: the key laws of FY7 magnetism, induction and light",
         "siirto": "reveals: 40 kW through 0,50 ohm loses 38 % at 230 V and 0,005 % at 20 kV",
         "ympyra": "reveals: the magnetic force on a positive charge points to the centre, counterclockwise in B into the page",
         "rajakulma": "safe: the critical angle with the refracted ray along the surface and a totally reflected ray, no numbers"}
