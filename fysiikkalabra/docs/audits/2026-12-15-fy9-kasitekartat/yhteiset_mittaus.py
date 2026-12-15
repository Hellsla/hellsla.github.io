"""Pictures that the maps of measuring and of motion share (fy9-mittaaminen, fy9-kokeellisuus, fy9-liike): the same
thing looks the same in each. Every line, tangent and triangle is computed from the drawn points or the drawn function.

    kulmakerroin, vakiotermi, hajonta   one data set and its least-squares line (frame FIT_FRAME, or FIT_WIDE with w=120 when a
                                        label is long): 01.06 / 02.05, 01.07 / 02.06, 02.07
    tangentti, sekantti                 one position curve with its tangent (slope triangle) or a line through two of its points
                                        (their coordinates named on the axes; frame SEK_FRAME): 01.11 / 06.07, keskinopeus
    ala                                 the area between a (t, v) line and the time axis: 01.12 / 06.09
"""
from kasitekartta import *

FIT_FRAME = (108, 60)
FIT_WIDE = (120, 60)           # the same pictures with a longer horizontal axis, for long labels such as \Delta(T^2)


def lsq(pts):
    """The least-squares line y = k x + b through pts, in the picture's own coordinates."""
    m = len(pts); sx = sum(x for x, _ in pts); sy = sum(y for _, y in pts)
    k = (m * sum(x * y for x, y in pts) - sx * sy) / (m * sum(x * x for x, _ in pts) - sx * sx)
    return k, (sy - k * sx) / m


def dot(f, x, y, r=2.4, fill=COLD):
    """A measured point."""
    f.circle(x, y, r, fill, INK, 1.2)


def ring(f, x, y, r=2.6, col=INK):
    """A point read from a line or a curve (not a measured one): an open circle."""
    f.circle(x, y, r, WHITE, col, 1.4)


# ---- one data set and its fitted line (frame 108 x 60 or 120 x 60, origin (12, 54)); the points lie on both sides of the
# line in no regular order, and clear of the slope triangle, its two open points (at least 8 from either) and the labels ----
_X0, _Y0 = 12, 54
_PTS = [(x, 44 - 0.42 * (x - _X0) + d) for x, d in ((32, -3.5), (44, 3.5), (52, 6), (56, -6), (80, -6), (88, 3.5))]
_K, _B = lsq(_PTS)
_Y = lambda x: _K * x + _B
_XA, _XB = 24, 70              # the two points the slope is read from: on the line, far apart, between the measured ones


def _fit(f, xl, yl, x_from=20, w=108):
    axes(f, xl, yl, _X0, _Y0, w - 4, 5)
    f.line(x_from, _Y(x_from), 94, _Y(94), INK, 1.8, cap="round")


def _points(f):
    for x, y in _PTS: dot(f, x, y)


def kulmakerroin(f, xl="x", yl="y", dxl=r"\Delta x", dyl=r"\Delta y", w=108):
    """The slope triangle of the fitted line: its two corners are points of the line (open circles), not measured points."""
    _fit(f, xl, yl, 18, w)
    curve(f, [(_XA, _Y(_XA)), (_XB, _Y(_XA)), (_XB, _Y(_XB))], INK, 1.2, dash="3 2")
    _points(f); ring(f, _XA, _Y(_XA)); ring(f, _XB, _Y(_XB))
    t(f, (_XA + _XB) / 2, _Y(_XA) + 7, dxl); t(f, _XB + 3.5, (_Y(_XA) + _Y(_XB)) / 2, dyl, INK, "start")


def vakiotermi(f, xl="x", yl="y", w=108):
    """The intercept b: the line continued (dashed) to the vertical axis, an open point there and its height from zero."""
    _fit(f, xl, yl, 24, w)
    f.line(_X0, _Y(_X0), 24, _Y(24), INK, 1.5, "3 2")
    f.line(_X0, _Y(_X0), 22, _Y(_X0), MUTED, 1, "2 2")
    dim_v(f, 19, _Y(_X0), _Y0, "b")
    _points(f); ring(f, _X0, _Y(_X0), 3, HEAT)


def hajonta(f, xl="x", yl="y", w=108):
    """The same line and points: each point's distance from the line (a solid stub) shows the scatter."""
    _fit(f, xl, yl, 20, w)
    for x, y in _PTS: f.line(x, y, x, _Y(x), INK, 1.4)
    _points(f)


# ---- one position curve (frame 92 x 60, origin (12, 54)): x(t) = x0 + c t^2 ----
_U = lambda X: (X - 12) / 60
_XT = lambda X: 42 - 34 * _U(X) ** 2                    # the curve, in picture coordinates
_DXT = lambda X: -68 * _U(X) / 60                       # its slope dY/dX


def _kayra(f, pos, dx=0):
    """The axes and the curve, moved dx to the right (room for labels left of the vertical axis)."""
    axes(f, "t", pos, 12 + dx, 54)
    smooth(f, lambda X: _XT(X - dx), 12 + dx, 72 + dx, INK, 2)


def _kolmio(f, xa, ya, xb, yb, pos):
    curve(f, [(xa, ya), (xb, ya), (xb, yb)], INK, 1.2, dash="3 2")
    t(f, (xa + xb) / 2, ya + 6.5, r"\Delta t"); t(f, xb + 3, (ya + yb) / 2, rf"\Delta {pos}", INK, "start")


def tangentti(f, pos="x"):
    """The tangent to the position curve at one instant, computed from the curve at the point of contact and drawn well
    past it both ways; its slope triangle has both corners on the tangent. The curve stays above its tangent."""
    _kayra(f, pos)
    xc = 48; yc, k = _XT(xc), _DXT(xc); Y = lambda X: yc + k * (X - xc)
    _kolmio(f, 32, Y(32), 60, Y(60), pos)
    f.line(24, Y(24), 74, Y(74), VELOCITY, 1.7, cap="round"); ring(f, xc, yc, 2.4)


SEK_FRAME = (92, 70)           # the secant picture: room under the time axis for the two instants
_SEK_DX = 8                    # and left of the position axis for the two positions


def sekantti(f, pos="x"):
    """The line through two points of the same curve: its slope is the mean velocity between them. The two points'
    coordinates are named on the axes (t_1, t_2 and x_1, x_2), so the picture reads as (x_2 - x_1) / (t_2 - t_1) and is
    told apart from the tangent's slope triangle. Frame SEK_FRAME; the curve is the tangent picture's, moved _SEK_DX right."""
    dx = _SEK_DX; ox, oy = 12 + dx, 54
    xa, xb = 26, 58; ya, yb = _XT(xa), _XT(xb); k = (yb - ya) / (xb - xa); Y = lambda X: ya + k * (X - xa)
    for i, (x, y) in enumerate(((xa, ya), (xb, yb)), 1):
        curve(f, [(x + dx, oy), (x + dx, y), (ox, y)], MUTED, 1.1, dash="2 2")
        t(f, x + dx, oy + 7.5, f"t_{i}", INK, "middle", 12); t(f, ox - 3.5, y, f"{pos}_{i}", INK, "end", 12)
    _kayra(f, pos, dx)
    f.line(18 + dx, Y(18), 68 + dx, Y(68), VELOCITY, 1.7, "5 2.5", cap="round")
    for x, y in ((xa, ya), (xb, yb)): f.circle(x + dx, y, 2.5, INK, WHITE, 1)


# ---- the area between a (t, v) line and the time axis (frame 92 x 60) ----
def ala(f, v0=0.0, slope=0.5, x_end=74, alue=r"\Delta x", t_end="t_1", v0_label=None, v_label=None):
    """The filled area under a rising velocity line from the start to the instant t_end (marked on the time axis);
    v0 is the line's height at the start, slope its rise per unit. The axes are drawn on top of the fill."""
    x0, y0 = (20 if v0_label else 12), 42               # the axis stands high enough for the instant's name under it
    ya, yb = y0 - v0, y0 - v0 - slope * (x_end - x0)
    f.path(f"M{x0},{y0} L{x0},{ya:.2f} L{x_end},{yb:.2f} L{x_end},{y0} Z", COLD_LIGHT)
    f.line(x_end, yb, x_end, y0, INK, 1.2, "3 2")                       # the limit ends at the axis: it must not run into the instant's name
    f.line(x0, ya, x_end + 7, yb - slope * 7, VELOCITY, 1.9, cap="round")
    axes(f, "t", "v", x0, y0)
    t(f, x_end, y0 + 9.5, t_end, INK, "middle", 12)
    t(f, x0 + (x_end - x0) * (0.62 if not v0 else 0.5), y0 - max(7, (v0 + slope * (x_end - x0) * 0.5) / 2.4), alue)
    if v0_label: t(f, x0 - 9, ya, v0_label, INK, "middle", 12)
    if v_label: t(f, x_end + 3.5, yb + 8, v_label, INK, "start", 12)
