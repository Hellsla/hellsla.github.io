"""Pictures that the maps of heat and of gases share (fy9-lampo, fy9-kaasut): the same thing looks the same in both.

An energy transfer is never a force arrow (teacher 2026-12-15): heat is the engine's flow() in orange (heat()), and work
as an energy transfer is the same wide outlined arrow in a neutral grey with a dark edge (work()), so the two are told
apart without colour too. An area or a bar that stands for work has the same grey (WORK_FILL)."""
from kasitekartta import *

WORK_EDGE, WORK_FILL = INK, GREY          # work as an energy transfer: dark edge, neutral fill
FAINT = "#aab1ba"                         # an earlier position (a thin dashed outline, no fill); the same grey as in yhteiset_mekaniikka.py
SCALES_FRAME = (108, 60)                  # the frame two_scales() is drawn in: the reading 273,15 K needs the width


def heat(f, x1, y1, x2, y2, w=5):
    """Heat Q: an energy transfer, orange."""
    flow(f, x1, y1, x2, y2, HEAT, HEAT_LIGHT, w)


def work(f, x1, y1, x2, y2, w=5):
    """Work as an energy transfer (W done on a gas, W_k done by it): grey with a dark edge, never the red force arrow."""
    flow(f, x1, y1, x2, y2, WORK_EDGE, WORK_FILL, w)


def helper(f, x1, y1, x2, y2, col=MUTED):
    """A helper line: thinner than everything else and dashed."""
    f.line(x1, y1, x2, y2, col, 1, "2 2.2")


def gas(f, pts, r=2.2):
    """The particles of a gas."""
    for x, y in pts: f.circle(x, y, r, INK, None)


def first_law(f):
    """Lämpöopin 1. pääsääntö, the same picture in every unit: gas in a cylinder is the system. The piston has been
    pushed down from its first position (thin dashed outline) to the lower one (solid): the work W is done ON the gas,
    drawn as an energy transfer into it, and the heat Q crosses the wall of the cylinder into the gas."""
    xl, xr, yb = 36, 72, 54; y_old, y_new, hp = 15, 28, 5
    f.rect(xl + 1, y_new + hp, xr - xl - 2, yb - y_new - hp - 1, GLASS, None, 0)                # the gas: the system
    f.rect(xl + 1, y_old, xr - xl - 2, hp, "none", FAINT, 1.3, 1, 'stroke-dasharray="3 2.5"')    # the piston's first position
    f.path(f"M{xl},6 V{yb} H{xr} V6", "none", INK, 1.9, 'stroke-linecap="round"')
    f.rect(xl + 1, y_new, xr - xl - 2, hp, ALUMINIUM, INK, 1.6, 1)                                # the piston now
    gas(f, [(56, 38), (65, 43), (59, 48), (66, 36), (51, 44)])
    work(f, 47, 4, 47, y_new - 1.5, 5); t(f, 61, 9, "W")
    heat(f, 6, 44, 47, 44, 5); t(f, 17, 33, "Q")


def two_scales(f, kelvin=False):
    """One thermometer, one column of liquid, and one pair of readings on the same line: 0 degrees Celsius is 273,15 K.
    The names of the two scales (theta, T) stand over them. kelvin=True stresses the kelvin side (fy9-kaasut): its reading is underlined and
    the Celsius side is grey; the T itself is plain.
    Drawn in SCALES_FRAME."""
    xc, yl = 43, 27                                         # the thermometer's axis and the level of the liquid
    f.path(f"M{xc - 4.5},9 a4.5,4.5 0 0 1 9,0 V39 a8.5,8.5 0 1 1 -9,0 Z", WHITE, INK, 1.6)
    f.line(xc, yl, xc, 46, FORCE, 3.6); f.circle(xc, 46.2, 5.8, FORCE, None)
    dim = MUTED if kelvin else INK                          # the Celsius side steps back when the kelvin side is stressed
    f.line(xc - 11, yl, xc - 4.5, yl, dim, 1.4); f.line(xc + 4.5, yl, xc + 11, yl, INK, 2.4 if kelvin else 1.4)      # the one line both readings are on
    t(f, xc - 13, yl, r"0\,{}^\circ\text{C}", dim, "end"); t(f, xc - 22, 10, r"\theta", dim)
    t(f, xc + 13, yl, r"273{,}15\,\text{K}", INK, "start"); t(f, xc + 33, 10, "T", INK)
    if kelvin: f.line(xc + 13, yl + 8.5, xc + 62, yl + 8.5, INK, 1.4)          # the kelvin reading is underlined
