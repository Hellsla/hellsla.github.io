"""Concept map of the unit fy9-sahkokentta, Sähkökenttä ja kondensaattori (draft, work queue 95.0).
`python3 render.py fy9-sahkokentta` draws and checks it."""
from kasitekartta import *

def plus(f, x, y, col=FORCE):        # a small + or - drawn with lines (a sign on a plate)
    f.line(x - 3, y, x + 3, y, col, 1.8)
    if col == FORCE: f.line(x, y - 3, x, y + 3, col, 1.8)
def p_varaus(f):                     # a charged ball (extra electrons) next to one electron: Q = n e
    f.circle(32, 27, 17, COLD_LIGHT, VELOCITY, 2)
    for x, y in ((25, 22), (39, 22), (25, 34), (39, 34)): plus(f, x, y, VELOCITY)
    t(f, 32, 50, "Q")
    f.circle(72, 30, 7, COLD_LIGHT, VELOCITY, 2); plus(f, 72, 30, VELOCITY); t(f, 72, 46, "e")
def p_coulomb(f):                    # two like charges push each other apart
    for x in (24, 68):
        f.circle(x, 30, 8, HEAT_LIGHT, FORCE, 2); plus(f, x, 30)
    force(f, 16, 30, 4, 30); force(f, 76, 30, 88, 30)
    t(f, 24, 48, "Q_1", size=12); t(f, 68, 48, "Q_2", size=12)
    f.line(32, 30, 60, 30, MUTED, 1.5, "4 3"); t(f, 46, 20, "r")
def p_homogeeninen(f):               # two plates, a homogeneous field between them, distance d
    f.line(14, 10, 70, 10, INK, 4, cap="round"); f.line(14, 52, 70, 52, INK, 4, cap="round")
    for x in (22, 36, 50, 62): plus(f, x, 5); plus(f, x, 57, VELOCITY)
    for x in (30, 46, 62): vel(f, x, 18, x, 44, INK, 1.8)
    f.line(76, 10, 76, 52, INK, 1.5); f.line(72, 10, 80, 10, INK, 1.5); f.line(72, 52, 80, 52, INK, 1.5); t(f, 85, 31, "d")
    t(f, 21, 31, r"\overline{E}", INK, "middle")
def p_potentiaali(f):                # the potential falls along the field: a (x, V) graph
    axes(f, "x", "V"); curve(f, [(20, 20), (84, 46)], FORCE)
    for x, y in ((32, 24.9), (68, 39.5)): f.circle(x, y, 3, WHITE, INK, 2)
    f.line(32, 24.9, 32, 50, MUTED, 1.2, "3 3"); f.line(68, 39.5, 68, 50, MUTED, 1.2, "3 3")
    t(f, 40, 18, "A", size=12); t(f, 62, 29, "B", size=12)
def p_tyo(f):                        # the field pushes a positive charge from the + plate towards the - plate
    f.line(10, 6, 10, 54, INK, 4, cap="round"); f.line(82, 6, 82, 54, INK, 4, cap="round")
    for y in (14, 30, 46): plus(f, 3, y) if False else None
    f.circle(26, 24, 7, HEAT_LIGHT, FORCE, 2); plus(f, 26, 24)
    force(f, 34, 24, 62, 24); t(f, 48, 12, r"\overline{F}_E", FORCE)
    dim_h(f, 10, 82, 42, "U", 8)
def p_kapasitanssi(f):               # plate area A, gap d, insulator between
    f.rect(14, 16, 64, 6, "#9aa5b1", INK, 1.5, 1); f.rect(14, 44, 64, 6, "#9aa5b1", INK, 1.5, 1)
    f.rect(14, 22, 64, 22, "#e7f0f9", None, 0)
    t(f, 46, 33, r"\varepsilon_\text{r}"); t(f, 46, 7, "A")
    f.line(82, 22, 82, 44, INK, 1.5); f.line(78, 22, 86, 22, INK, 1.5); f.line(78, 44, 86, 44, INK, 1.5)
    t(f, 82, 51, "d")
def p_energia(f):                    # the (Q, U) graph is a straight line: the area is the energy W
    axes(f, "Q", "U"); f.path("M12,50 L70,14 L70,50 Z", HEAT_LIGHT, HEAT, 2); t(f, 58, 40, "W")
def p_lapilyonti(f):                 # a spark jumps across the gap
    f.line(14, 8, 78, 8, INK, 4, cap="round"); f.line(14, 52, 78, 52, INK, 4, cap="round")
    curve(f, [(46, 10), (38, 22), (50, 28), (40, 40), (46, 50)], HOT, 3)
    f.line(85, 8, 85, 52, INK, 1.5); f.line(81, 8, 89, 8, INK, 1.5); f.line(81, 52, 89, 52, INK, 1.5)
    t(f, 51, 30, r"U_\text{max}", INK, "start", 12)

MAINS = [
    {"title": ["SÄHKÖKENTTÄ"], "f": r"E = \frac{F_E}{Q}", "branches": [
        {"label": [T("syntyy varauksesta")], "boxes": [
            {"k": "concept", "n": "varaus", "f": r"Q = ne", "pic": p_varaus}]},
        {"label": [T("kohdistaa varauksiin"), T("voiman")], "boxes": [
            {"k": "law", "n": "Coulombin voiman suuruus", "f": r"F_E = k\,\frac{Q_1 Q_2}{r^2}", "pic": p_coulomb}]},
        {"label": [T("levyjen välillä tasainen:"), T("antaa jännitteen")], "boxes": [
            {"k": "concept", "n": "jännite", "f": r"U = Ed", "pic": p_homogeeninen}]},
        {"label": [T("tekee työtä, kun"), T("varaus siirtyy")], "boxes": [
            {"k": "concept", "n": "potentiaali", "f": r"V = \frac{E_\text{p}}{Q}", "pic": p_potentiaali},
            {"k": "concept", "n": "kentän tekemä työ", "f": r"W = QU", "arrow": True, "pic": p_tyo}]},
    ]},
    {"title": ["KONDEN-", "SAATTORI"], "f": r"Q = CU", "branches": [
        {"label": [T("kapasitanssi riippuu"), T("levyistä ja eristeestä")], "boxes": [
            {"k": "concept", "n": "levykondensaattori", "f": r"C = \varepsilon_0\varepsilon_\text{r}\,\frac{A}{d}", "pic": p_kapasitanssi}]},
        {"label": [T("varastoi energiaa")], "boxes": [
            {"k": "concept", "n": "varastoitu energia", "f": r"W = \tfrac12 CU^2", "pic": p_energia}]},
        {"label": [T("läpilyönti, kun"), r"E = E_\text{max}"], "boxes": [
            {"k": "concept", "n": "suurin jännite", "f": r"U_\text{max} = E_\text{max}d", "pic": p_lapilyonti}]},
    ]},
]
