"""Concept map of the unit fy9-mittaaminen, Mittaaminen, epävarmuus ja kuvaajat (draft, work queue 95.0)."""
from kasitekartta import *

def _dot(f, x, y, col=COLD): f.circle(x, y, 3.2, col, INK, 1.5)
def _line_nums(f, y=46): f.line(8, y, 86, y, INK, 1.9, cap="round")
def _para(u): return 50 - 40 * u * u

def p_keskiarvo(f):                  # repeated results on a scale and their mean
    _asteikko(f); _tulokset(f)
    f.line(42, 16, 42, 48, HEAT, 1.8, "4 2.5"); t(f, 42, 8, r"\bar{x}", HEAT)


def p_dx(f):                         # the smallest and the largest result: the uncertainty is half of their distance
    _asteikko(f, 40); _tulokset(f, y=33)
    for x in (24, 62): f.line(x, 14, x, 29, MUTED, 1.1, "3 2.5")
    f.line(24, 18, 62, 18, INK, 1.2); f.line(43, 15, 43, 21, INK, 1.2)
    for x in (24, 62): f.line(x, 15, x, 21, INK, 1.2)
    t(f, 33.5, 9, r"\Delta x", INK, "middle", 12); t(f, 52.5, 9, r"\Delta x", INK, "middle", 12)
    t(f, 24, 51, r"x_\text{min}", INK, "middle", 12); t(f, 62, 51, r"x_\text{max}", INK, "middle", 12)


def p_eps(f):                        # a long bar for the mean, a short piece for the uncertainty
    f.rect(8, 32, 74, 14, COLD_LIGHT, INK, 1.4, 2); t(f, 36, 39, r"\bar{x}")
    f.line(62, 20, 82, 20, HEAT, 1.8)
    for x in (62, 82): f.line(x, 16, x, 24, HEAT, 1.8)
    t(f, 72, 10, r"\Delta x", HEAT)


def p_satunnais(f):                  # hits scattered round the centre of a target
    target(f, 46, 30, 25, ((-9, -6), (8, -11), (11, 7), (-5, 10), (-14, 4), (4, 1)))


def p_systemaattinen(f):             # hits close together, all to the same side of the centre
    target(f, 46, 30, 25, ((10, -10), (14, -6), (9, -5), (13, -12), (15, -9)))


def p_k(f):                          # a fitted line and its slope triangle
    axes(f, "x", "y", 12, 54)
    f.line(12, 42, 82, 8, INK, 1.9)
    for x, y in ((20, 41), (30, 31), (42, 29), (52, 20), (74, 10)): _dot(f, x, y)
    curve(f, [(24, 36), (64, 36), (64, 17)], INK, 1.5)
    t(f, 44, 46, r"\Delta x"); t(f, 70, 27, r"\Delta y", INK, "start")
def p_b(f):                          # the intercept b on the vertical axis
    axes(f, "x", "y", 18, 54)
    f.line(18, 34, 86, 10, INK, 1.9); _dot(f, 18, 34, WHITE)
    dim_v(f, 28, 34, 54, "b")
def p_dk(f):                         # the steepest and the shallowest line that still fit the points
    axes(f, "x", "y", 12, 52, 88, 4)
    f.line(22, 48, 62, 10, INK, 1.6); f.line(20, 39, 64, 23.2, INK, 1.6, "4 2.5")
    for x, y in ((26, 41), (36, 32), (46, 31), (56, 20)): _dot(f, x, y)
    t(f, 66, 8, r"k_\text{max}", INK, "start", 12); t(f, 67, 25, r"k_\text{min}", INK, "start", 12)


def p_st(f):                         # a curved (t, s) graph
    axes(f, "t", "s")
    curve(f, [(12 + 70 * u / 20, _para(u / 20)) for u in range(0, 21)], INK)
def p_t2s(f):                        # a straight (t^2, s) graph through the origin
    axes(f, r"t^2", "s")
    f.line(12, 50, 82, 16, INK, 1.9)
    for x, y in ((24, 44), (38, 36), (52, 32), (66, 22)): _dot(f, x, y)
def p_tangentti(f):                  # a tangent to a (t, s) curve: its slope is the velocity
    axes(f, "t", "s")
    curve(f, [(12 + 70 * u / 20, _para(u / 20)) for u in range(0, 21)], INK)
    f.line(32, 49.3, 76, 19.1, VELOCITY, 1.9, cap="round"); _dot(f, 54, 35.6, VELOCITY); t(f, 68, 42, "v", VELOCITY)
def p_ala(f):                        # the area under a (t, v) line
    f.path("M12,50 L76,14 L76,50 Z", COLD_LIGHT, COLD, 1.6)
    axes(f, "t", "v"); t(f, 62, 42, "s")

def _asteikko(f, y=44):              # a measuring scale: the line of the results
    f.line(6, y, 86, y, INK, 1.6, cap="round")
    for x in range(10, 86, 8): f.line(x, y, x, y + 3.5, INK, 1)


def _tulokset(f, xs=(24, 34, 40, 50, 62), y=37):
    for x in xs: f.circle(x, y, 3.2, COLD, INK, 1.2)


MAINS = [
    {"title": ["MITTAUSTULOS"], "f": r"\bar{x} \pm \Delta x", "branches": [
        {"label": [T("toistetun mittauksen"), T("paras arvio ja hajonta")], "boxes": [
            {"k": "concept", "n": "keskiarvo", "f": r"\bar{x}", "pic": p_keskiarvo},
            {"k": "concept", "n": "mittausepävarmuus", "f": r"\Delta x = \frac{x_\text{max} - x_\text{min}}{2}", "arrow": True, "pic": p_dx}]},
        {"label": [T("epävarmuuden suuruus"), T("keskiarvoon verrattuna")], "boxes": [
            {"k": "concept", "n": "suhteellinen epävarmuus", "f": r"\varepsilon = \frac{\Delta x}{\bar{x}} \cdot 100\,\%", "pic": p_eps}]},
        {"label": [T("mittausvirheen lajit")], "boxes": [
            {"k": "concept", "n": "satunnaisvirhe", "pic": p_satunnais},
            {"k": "concept", "n": "systemaattinen virhe", "pic": p_systemaattinen}]},
    ]},
    {"title": ["SUORAN", "SOVITUS"], "f": r"y = kx + b", "branches": [
        {"label": [T("pisteiden lomaan"), T("sovitettu suora antaa")], "boxes": [
            {"k": "concept", "n": "kulmakerroin", "f": r"k = \frac{\Delta y}{\Delta x}", "pic": p_k},
            {"k": "concept", "n": "vakiotermi", "f": r"b", "pic": p_b}]},
        {"label": [T("epävarmuus saadaan"), T("ääriviivoista")], "boxes": [
            {"k": "concept", "n": "kulmakertoimen epävarmuus", "f": r"\Delta k = \frac{k_\text{max} - k_\text{min}}{2}", "pic": p_dk}]},
    ]},
    {"title": ["KUVAAJAN", "TULKINTA"], "branches": [
        {"label": [T("kun malli ei ole suora,"), T("akselit valitaan niin,"), T("että kuvaaja on suora")], "boxes": [
            {"k": "concept", "n": "linearisointi", "f": r"s = \tfrac{a}{2} \cdot t^2", "pic": p_st},
            {"k": "concept", "n": "(t², s)-kuvaaja", "nt": r"(t^2, s)\text{-kuvaaja}", "f": r"k = \tfrac{a}{2}", "arrow": True, "pic": p_t2s}]},
        {"label": [T("käyrän jyrkkyys"), T("tietyllä hetkellä")], "boxes": [
            {"k": "concept", "n": "tangentin kulmakerroin", "f": r"v = \tfrac{\Delta s}{\Delta t}", "pic": p_tangentti}]},
        {"label": [T("käyrän ja vaaka-akselin"), T("välistä luetaan")], "boxes": [
            {"k": "concept", "n": "pinta-ala", "pic": p_ala}]},
    ]},
]
