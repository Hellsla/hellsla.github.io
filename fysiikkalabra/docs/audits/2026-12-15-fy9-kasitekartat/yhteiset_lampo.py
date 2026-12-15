"""Pictures that the maps of heat and of gases share (fy9-lampo, fy9-kaasut): the same thing looks the same in both."""
from kasitekartta import *


def first_law(f):
    """Lämpöopin 1. pääsääntö, the same picture in every unit: gas in a cylinder, the heat Q in, the work W done on the gas."""
    f.path("M28,24 L28,52 L66,52 L66,24", "none", INK, 1.9)
    f.rect(29, 24, 36, 5, ALUMINIUM, INK, 1.6, 1); f.line(47, 10, 47, 24, INK, 1.9)
    for x, y in ((38, 38), (50, 43), (57, 35), (44, 47)): f.circle(x, y, 2.5, HEAT_LIGHT, HEAT, 1.5)
    force(f, 47, 4, 47, 22); t(f, 58, 11, "W", FORCE)
    f.arrow(4, 44, 24, 44, HEAT, 1.5, 6.5); t(f, 14, 33, "Q", HEAT)


def two_scales(f):
    """A thermometer read in two scales, celsius and kelvin; the same picture in every unit."""
    f.path("M41,8 a5,5 0 0 1 10,0 V38 a9,9 0 1 1 -10,0 Z", WHITE, INK, 1.6)
    f.line(46, 20, 46, 46, FORCE, 4, cap="round"); f.circle(46, 47, 6, FORCE, None)
    for y in (14, 24, 34): f.line(52, y, 58, y, INK, 1.5); f.line(34, y, 40, y, INK, 1.5)
    t(f, 25, 24, r"\theta", INK, "middle", 13); t(f, 68, 24, "T", INK, "middle", 13)

