"""Pictures and symbols that the maps of electricity share (fy9-tasavirta, fy9-sahkokentta, fy9-magnetismi-valo): the same
thing looks the same in every unit, and a shared error is corrected once (teacher 2026-12-15).

    wire, cell, res, dot        the circuit symbols of fy9-tasavirta
    head, turn, angle_arc       an open arrowhead, an arc with an arrowhead (a sense of rotation), the arc of an angle
    brace, sign                 a curly brace over a group, a plus or minus sign drawn with lines (on a plate)
    heating_resistor            a resistor that warms: "vastuksen teho" (11.10) and "siirtojohdon häviöteho" (13.10)
    uq_area                     the (Q, U) graph whose area is the energy: the rectangle of a constant voltage,
                                "sähköenergia" (11.11), and the triangle of a capacitor, "kondensaattorin energia" (12.07)

Angles are in degrees as they look on the page: 0 to the right, 90 up, counter-clockwise positive."""
from kasitekartta import *

LIGHT = HEAT                # a ray of light and a light wave, in every picture of fy9-magnetismi-valo


def wire(f, *pts, w=1.6):
    """A wire through the points."""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]): f.line(x1, y1, x2, y2, INK, w, cap="round")


def cell(f, x, y):
    """A cell on a vertical wire, centred on (x, y): the long plate (+) is the upper one. The wire stops 3 above and under y."""
    f.line(x - 8, y - 3, x + 8, y - 3, INK, 2.2); f.line(x - 4, y + 3, x + 4, y + 3, INK, 2.2)


def res(f, x, y, vertical=False, L=18, Wd=8, fill=WHITE):
    """A resistor centred on (x, y), L long and Wd wide."""
    if vertical: f.rect(x - Wd / 2, y - L / 2, Wd, L, fill, INK, 1.6, 1)
    else: f.rect(x - L / 2, y - Wd / 2, L, Wd, fill, INK, 1.6, 1)


def dot(f, x, y): f.circle(x, y, 2.4, INK)          # a junction: only where a wire really branches


def unit(deg): return math.cos(math.radians(deg)), -math.sin(math.radians(deg))      # the direction deg as (dx, dy) on the page


def head(f, x, y, deg, col=INK, w=1.6, L=5.5):
    """An open arrowhead whose tip is at (x, y) and which points to the direction deg."""
    ux, uy = unit(deg)
    for s in (1, -1): f.line(x, y, x - L * ux - s * 0.53 * L * uy, y - L * uy + s * 0.53 * L * ux, col, w, cap="round")


def arc_pts(cx, cy, r, a0, a1, k=40):
    return [(cx + r * unit(a0 + (a1 - a0) * i / k)[0], cy + r * unit(a0 + (a1 - a0) * i / k)[1]) for i in range(k + 1)]


def turn(f, cx, cy, r, a0, a1, col=MUTED, w=1.5, L=5):
    """An arc round (cx, cy) from the angle a0 to a1 with an arrowhead at a1: a sense of rotation. a1 > a0 runs
    counter-clockwise on the page, a1 < a0 clockwise. The head points along the tangent at the end of the arc."""
    curve(f, arc_pts(cx, cy, r, a0, a1), col, w)
    x, y = arc_pts(cx, cy, r, a0, a1, 1)[-1]
    head(f, x, y, a1 + (90 if a1 > a0 else -90), col, w, L)


def angle_arc(f, cx, cy, r, a0, a1, col=INK, w=1.1):
    """The arc that marks the angle between the directions a0 and a1 at (cx, cy)."""
    curve(f, arc_pts(cx, cy, r, a0, a1), col, w)


def brace(f, x1, x2, y, col=INK, w=1.2, h=3):
    """A curly brace over the stretch x1..x2: its ends at y, its point h * 2 above y."""
    xm = (x1 + x2) / 2
    f.path(f"M{x1},{y} q0,{-h} {h},{-h} H{xm - h} q{h},0 {h},{-h} q0,{h} {h},{h} H{x2 - h} q{h},0 {h},{h}", "none", col, w, 'stroke-linecap="round"')


def sign(f, x, y, plus=True, a=2.5, col=None):
    """A plus or a minus sign drawn with lines (on a plate): red plus, blue minus."""
    col = col or (FORCE if plus else COLD)
    f.line(x - a, y, x + a, y, col, 1.7)
    if plus: f.line(x, y - a, x, y + a, col, 1.7)


def heat_waves(f, xs, y, h=21, col=HEAT):
    """Wavy lines rising from y over the places xs: the component warms and gives heat to its surroundings."""
    q = h / 6
    for x in xs: f.path(f"M{x},{y} q-3,{-q:.2f} 0,{-2 * q:.2f} q3,{-q:.2f} 0,{-2 * q:.2f} q-3,{-q:.2f} 0,{-2 * q:.2f}", "none", col, 1.7, 'stroke-linecap="round"')


def heating_resistor(f):
    """A resistor that warms while the current I flows through it: the resistance R turns electric energy into
    internal energy. The same picture is "vastuksen teho" in fy9-tasavirta and "siirtojohdon häviöteho" in
    fy9-magnetismi-valo (teacher 2026-12-15, 11.10 and 13.10): R inside the component, I an arrow along the wire."""
    wire(f, (5, 42), (30, 42)); wire(f, (62, 42), (87, 42))
    res(f, 46, 42, L=32, Wd=14); t(f, 46, 42, "R")
    heat_waves(f, (37, 46, 55), 31)
    vel(f, 7, 35, 25, 35, INK); t(f, 16, 26, "I")


def uq_area(f, shape):
    """The (Q, U) graph whose area is the energy W. shape "rect": the voltage stays the same while the charge Q passes,
    W = QU (a battery, 11.11). shape "tri": the voltage of a capacitor grows with its charge, W = QU / 2 (12.07).
    The same axes and the same scale in both, so that the two are read as a pair."""
    x0, y0, xq, yu = 12, 50, 66, 22                    # the origin, and the point (Q, U) the graph ends at
    pts = [(x0, y0), (x0, yu), (xq, yu), (xq, y0)] if shape == "rect" else [(x0, y0), (xq, yu), (xq, y0)]
    f.path("M" + " L".join(f"{x},{y}" for x, y in pts) + " Z", HEAT_LIGHT, None, 0)
    f.line(xq, yu, xq, y0, MUTED, 1.2, "3 2.5")        # the end of the area: the charge that has passed
    axes(f, "Q", "U")
    curve(f, [(x0, yu), (xq, yu)] if shape == "rect" else [(x0, y0), (xq, yu)], INK, 2)      # the graph itself
    t(f, 39, 36, "W") if shape == "rect" else t(f, 53, 40, "W")                              # wholly inside the area
