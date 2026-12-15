"""Concept map of the unit fy9-mittaaminen, Mittaaminen, epävarmuus ja kuvaajat (draft, work queue 95.0)."""
from kasitekartta import *

def _dot(f, x, y, col=COLD): f.circle(x, y, 3.2, col, INK, 1.5)
def _line_nums(f, y=46): f.line(8, y, 86, y, INK, 2.5, cap="round")
def _para(u): return 50 - 40 * u * u

def p_keskiarvo(f):                  # results on a number line, the mean dashed
    _line_nums(f)
    for x in (28, 38, 44, 54, 60): _dot(f, x, 46)
    f.line(45, 24, 45, 46, MUTED, 1.5, "3 3"); t(f, 45, 15, r"\bar{x}")
def p_dx(f):                         # half of the range from the mean to the largest result
    _line_nums(f, 48)
    for x in (24, 35, 46, 58, 68): _dot(f, x, 48)
    for x in (46, 68): f.line(x, 26, x, 48, MUTED, 1.5, "3 3")
    dim_h(f, 46, 68, 26, r"\Delta x", -9)
def p_eps(f):                        # a bar of height x-bar with an error bar of length delta x
    f.rect(26, 22, 30, 32, COLD_LIGHT, COLD, 2, 1); t(f, 41, 40, r"\bar{x}")
    f.line(41, 8, 41, 22, INK, 2); f.line(36, 8, 46, 8, INK, 2); f.line(36, 22, 46, 22, INK, 2)
    t(f, 52, 14, r"\Delta x", INK, "start")
def p_satunnais(f):                  # results on both sides of the true value
    _line_nums(f, 48)
    for x in (28, 38, 44, 54, 60): _dot(f, x, 48)
    f.line(46, 22, 46, 48, MUTED, 1.5, "3 3"); t(f, 46, 13, "x_0")
def p_systemaattinen(f):             # all results on the same side of the true value
    _line_nums(f, 48)
    for x in (56, 62, 68, 74, 80): _dot(f, x, 48)
    f.line(36, 22, 36, 48, MUTED, 1.5, "3 3"); t(f, 36, 13, "x_0")
def p_k(f):                          # a fitted line and its slope triangle
    axes(f, "x", "y", 12, 54)
    f.line(12, 42, 82, 8, INK, 2.5)
    for x, y in ((20, 41), (30, 31), (42, 29), (52, 20), (74, 10)): _dot(f, x, y)
    curve(f, [(24, 36), (64, 36), (64, 17)], INK, 1.5)
    t(f, 44, 46, r"\Delta x"); t(f, 70, 27, r"\Delta y", INK, "start")
def p_b(f):                          # the intercept b on the vertical axis
    axes(f, "x", "y", 18, 54)
    f.line(18, 34, 86, 10, INK, 2.5); _dot(f, 18, 34, WHITE)
    dim_v(f, 28, 34, 54, "b")
def p_dk(f):                         # the steepest and the shallowest line through the points
    vel(f, 14, 54, 88, 54, INK); vel(f, 14, 54, 14, 5, INK); t(f, 20, 11, "y", INK, "start", 12); t(f, 86, 47, "x", INK, "end", 12)
    f.line(30, 48, 56, 22, INK, 2.5); f.line(30, 37, 56, 30.5, INK, 2.5, "5 3")
    for x, y in ((30, 44), (38, 31), (46, 36), (54, 24)): _dot(f, x, y)
    t(f, 59, 10, r"k_\text{max}", INK, "start", 12); t(f, 59, 28, r"k_\text{min}", INK, "start", 12)
def p_st(f):                         # a curved (t, s) graph
    axes(f, "t", "s")
    curve(f, [(12 + 70 * u / 20, _para(u / 20)) for u in range(0, 21)], INK)
def p_t2s(f):                        # a straight (t^2, s) graph through the origin
    axes(f, r"t^2", "s")
    f.line(12, 50, 82, 16, INK, 2.5)
    for x, y in ((24, 44), (38, 36), (52, 32), (66, 22)): _dot(f, x, y)
def p_tangentti(f):                  # a tangent to a (t, s) curve: its slope is the velocity
    axes(f, "t", "s")
    curve(f, [(12 + 70 * u / 20, _para(u / 20)) for u in range(0, 21)], INK)
    f.line(32, 49.3, 76, 19.1, VELOCITY, 2.5, cap="round"); _dot(f, 54, 35.6, VELOCITY); t(f, 68, 42, "v", VELOCITY)
def p_ala(f):                        # the area under a (t, v) line
    f.path("M12,50 L76,14 L76,50 Z", COLD_LIGHT, COLD, 2)
    axes(f, "t", "v"); t(f, 62, 42, "s")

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
