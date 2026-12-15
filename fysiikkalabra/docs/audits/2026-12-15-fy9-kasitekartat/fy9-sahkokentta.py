"""Concept map of the unit fy9-sahkokentta, Sähkökenttä ja kondensaattori (draft, work queue 95.0).
`python3 render.py fy9-sahkokentta` draws and checks it."""
from kasitekartta import *

def plus(f, x, y, col=FORCE):        # a small + or - drawn with lines (a sign on a plate)
    f.line(x - 3, y, x + 3, y, col, 1.8)
    if col == FORCE: f.line(x, y - 3, x, y + 3, col, 1.8)
def p_varaus(f):                     # a charged ball (extra electrons) next to one electron: Q = n e
    f.circle(32, 27, 17, COLD_LIGHT, VELOCITY, 1.6)
    for x, y in ((25, 22), (39, 22), (25, 34), (39, 34)): plus(f, x, y, VELOCITY)
    t(f, 32, 50, "Q")
    f.circle(72, 30, 7, COLD_LIGHT, VELOCITY, 1.6); plus(f, 72, 30, VELOCITY); t(f, 72, 46, "e")
def p_coulomb(f):                    # two like charges push each other apart
    for x in (24, 68):
        f.circle(x, 30, 8, HEAT_LIGHT, FORCE, 1.6); plus(f, x, 30)
    force(f, 16, 30, 4, 30); force(f, 76, 30, 88, 30)
    t(f, 24, 48, "Q_1", size=12); t(f, 68, 48, "Q_2", size=12)
    f.line(32, 30, 60, 30, MUTED, 1.5, "4 3"); t(f, 46, 20, "r")
def p_homogeeninen(f):               # two plates, a homogeneous field between them, distance d
    f.line(14, 10, 70, 10, INK, 4, cap="round"); f.line(14, 52, 70, 52, INK, 4, cap="round")
    for x in (22, 36, 50, 62): plus(f, x, 5); plus(f, x, 57, VELOCITY)
    for x in (30, 46, 62): vel(f, x, 18, x, 44, INK, 1.5)
    f.line(76, 10, 76, 52, INK, 1.5); f.line(72, 10, 80, 10, INK, 1.5); f.line(72, 52, 80, 52, INK, 1.5); t(f, 85, 31, "d")
    t(f, 21, 31, r"\overline{E}", INK, "middle")
def p_potentiaali(f):                # the potential falls along the field: a (x, V) graph
    axes(f, "x", "V"); curve(f, [(18, 18), (74, 44)], FORCE)
    for x, y in ((30, 23.6), (62, 38.4)): f.circle(x, y, 3, WHITE, INK, 1.6)
    f.line(30, 23.6, 30, 50, MUTED, 1.2, "3 3"); f.line(62, 38.4, 62, 50, MUTED, 1.2, "3 3")
    t(f, 38, 16, "A", size=12); t(f, 69, 30, "B", size=12)


def p_tyo(f):                        # the field pushes a positive charge from the + plate towards the - plate
    f.line(10, 6, 10, 54, INK, 4, cap="round"); f.line(82, 6, 82, 54, INK, 4, cap="round")
    for y in (14, 30, 46): plus(f, 3, y) if False else None
    f.circle(26, 24, 7, HEAT_LIGHT, FORCE, 1.6); plus(f, 26, 24)
    force(f, 34, 24, 62, 24); t(f, 48, 12, r"\overline{F}_E", FORCE)
    dim_h(f, 10, 82, 42, "U", 8)
def p_kapasitanssi(f):               # plate area A, gap d, insulator between
    f.rect(10, 16, 60, 6, "#9aa5b1", INK, 1.5, 1); f.rect(10, 42, 60, 6, "#9aa5b1", INK, 1.5, 1)
    f.rect(10, 22, 60, 20, "#e7f0f9", None, 0)
    t(f, 40, 32, r"\varepsilon_\text{r}"); t(f, 40, 8, "A")
    dim_v(f, 76, 22, 42, "d")


def p_energia(f):                    # the (Q, U) graph is a straight line: the area is the energy W
    axes(f, "Q", "U"); f.path("M12,50 L70,14 L70,50 Z", HEAT_LIGHT, HEAT, 1.6); t(f, 58, 40, "W")
def p_lapilyonti(f):                 # a spark jumps across the gap
    f.line(14, 8, 78, 8, INK, 4, cap="round"); f.line(14, 52, 78, 52, INK, 4, cap="round")
    curve(f, [(46, 10), (38, 22), (50, 28), (40, 40), (46, 50)], HOT, 2.2)
    f.line(85, 8, 85, 52, INK, 1.5); f.line(81, 8, 89, 8, INK, 1.5); f.line(81, 52, 89, 52, INK, 1.5)
    t(f, 57, 30, r"U_\text{max}", INK, "start", 12)

MAINS = [
    {"title": ["SÄHKÖKENTTÄ"], "f": r"E = \frac{F_E}{Q}", "branches": [
        {"label": [T("syntyy varauksesta")], "boxes": [
            {"k": "concept", "n": "varaus", "f": r"Q = ne", "pic": p_varaus}]},
        {"label": [T("kohdistaa varauksiin"), T("voiman")], "boxes": [
            {"k": "law", "n": "Coulombin voiman suuruus", "f": r"F_E = k\,\frac{Q_1 Q_2}{r^2}", "pic": p_coulomb}]},
        {"label": [T("on levyjen välissä"), T("homogeeninen, jolloin")], "boxes": [
            {"k": "concept", "n": "jännite homogeenisessa sähkökentässä", "f": r"U = Ed", "pic": p_homogeeninen}]},
        {"label": [T("tekee työtä, kun"), T("varaus siirtyy")], "boxes": [
            {"k": "concept", "n": "sähkökentän potentiaali", "f": r"V = \frac{E_\text{p}}{Q}", "pic": p_potentiaali},
            {"k": "concept", "n": "sähkökentän tekemä työ", "f": r"W = QU", "arrow": True, "pic": p_tyo}]},
    ]},
    {"title": ["KONDEN-", "SAATTORI"], "f": r"Q = CU", "branches": [
        {"label": [T("kapasitanssi riippuu"), T("levyistä ja eristeestä")], "boxes": [
            {"k": "concept", "n": "levykondensaattorin kapasitanssi", "f": r"C = \varepsilon_0\varepsilon_\text{r}\,\frac{A}{d}", "pic": p_kapasitanssi}]},
        {"label": [T("varastoi energiaa")], "boxes": [
            {"k": "concept", "n": "kondensaattorin energia", "f": r"W = \tfrac12 CU^2", "pic": p_energia}]},
        {"label": [T("kestää, kunnes"), r"E = E_\text{max}"], "boxes": [
            {"k": "concept", "n": "suurin jännite", "f": r"U_\text{max} = E_\text{max}d", "pic": p_lapilyonti}]},
    ]},
]
