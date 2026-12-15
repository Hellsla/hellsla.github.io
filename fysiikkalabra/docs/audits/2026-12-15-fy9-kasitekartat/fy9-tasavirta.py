"""Concept map of the unit fy9-tasavirta, Tasavirtapiirit ja sähköenergia (draft, work queue 95.0).
`python3 render.py fy9-tasavirta` draws and checks it."""
from kasitekartta import *


def w(f, *pts):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]): f.line(x1, y1, x2, y2, INK, 1.6, cap="round")


def cell(f, x, y):                   # a cell on a vertical wire: the long plate (+) up
    f.line(x - 8, y - 3, x + 8, y - 3, INK, 2.2); f.line(x - 4, y + 3, x + 4, y + 3, INK, 2.2)


def res(f, x, y, vertical=False, L=18, Wd=8):
    if vertical: f.rect(x - Wd / 2, y - L / 2, Wd, L, WHITE, INK, 1.6, 1)
    else: f.rect(x - L / 2, y - Wd / 2, L, Wd, WHITE, INK, 1.6, 1)


def dot(f, x, y): f.circle(x, y, 2.6, INK)


def p_virta(f):                      # charges move through a wire; ΔQ passes the cross-section in time Δt
    f.rect(6, 22, 80, 22, GREY, INK, 1.6, 2)
    f.line(46, 17, 46, 49, MUTED, 1.5, "4 3")
    for x, y in ((14, 39), (30, 26), (62, 40), (78, 26)):
        f.circle(x, y, 4, HEAT_LIGHT, FORCE, 1.5)
    vel(f, 38, 33, 72, 33, INK); t(f, 46, 10, r"\Delta Q"); t(f, 56, 51, "I", INK, "middle")
def p_resistanssi(f):                # a wire: length, cross-section area
    f.rect(8, 8, 62, 24, GREY, INK, 1.6, 2)
    f.path("M70,8 A6,12 0 0 1 70,32 A6,12 0 0 1 70,8 Z", "#cfd4da", INK, 1.6)
    dim_h(f, 8, 70, 40, r"\ell", 9); t(f, 80, 20, "A", INK, "start"); t(f, 39, 20, r"\rho")
def p_jannitehavio(f):               # a resistor in a circuit: the voltage over it, the current through it
    w(f, (10, 20), (34, 20)); res(f, 46, 20, L=24); w(f, (58, 20), (78, 20), (78, 52), (10, 52), (10, 39)); w(f, (10, 33), (10, 20))
    cell(f, 10, 36); t(f, 46, 9, "R", INK, "middle", 12)
    dim_h(f, 34, 58, 34, "U", 9); vel(f, 70, 30, 70, 44, INK); t(f, 65, 38, "I", INK, "end")
def p_napa(f):                       # the (I, U) graph of a battery: a falling line from E
    axes(f, "I", "U", x0=20); curve(f, [(20, 22), (76, 50)], INK, 2.2)
    t(f, 17, 22, "E", INK, "end")
def p_sarja(f):                      # two resistors in series: one path, the same current
    w(f, (10, 20), (18, 20)); res(f, 26, 20); w(f, (35, 20), (46, 20)); res(f, 55, 20); w(f, (64, 20), (68, 20), (68, 52), (10, 52), (10, 39)); w(f, (10, 33), (10, 20))
    cell(f, 10, 36); t(f, 25, 9, "R_1", INK, "middle", 12); t(f, 56, 9, "R_2", INK, "middle", 12)
    vel(f, 75, 32, 75, 46, INK); t(f, 84, 39, "I", INK, "middle")
def p_rinnan(f):                     # two resistors in parallel: two paths, the same voltage
    w(f, (10, 12), (62, 12)); w(f, (10, 52), (62, 52)); w(f, (10, 12), (10, 29)); w(f, (10, 35), (10, 52)); cell(f, 10, 32)
    for x in (34, 62):
        w(f, (x, 12), (x, 23)); w(f, (x, 41), (x, 52)); res(f, x, 32, True, 18, 8); dot(f, x, 12); dot(f, x, 52)
    t(f, 43, 32, "R_1", INK, "start", 12); t(f, 71, 32, "R_2", INK, "start", 12)
def p_kirchhoff1(f):                 # a junction: the current in equals the currents out
    w(f, (6, 30), (38, 30)); w(f, (38, 30), (80, 10)); w(f, (38, 30), (80, 50)); dot(f, 38, 30)
    vel(f, 8, 24, 30, 24, INK); t(f, 19, 12, "I_1", INK)
    vel(f, 50, 15, 66, 7, INK); t(f, 46, 12, "I_2", INK, "end")
    vel(f, 50, 41, 66, 49, INK); t(f, 46, 46, "I_3", INK, "end")
def p_kirchhoff2(f):                 # a loop travelled once: the potential rises and falls, the sum is zero
    w(f, (12, 14), (22, 14)); res(f, 31, 14, L=18); w(f, (40, 14), (52, 14)); res(f, 61, 14, L=18); w(f, (70, 14), (78, 14), (78, 52), (12, 52), (12, 36)); w(f, (12, 30), (12, 14))
    cell(f, 12, 33)
    f.path("M35.5,30.5 A11,11 0 1 1 35.5,41.5", "none", MUTED, 1.6); f.path("M33,46 L38,44.5 L33.5,40 Z", MUTED)
    t(f, 46, 36, r"\Sigma", INK, "middle", 12)
def p_teho(f):                       # a lamp lit by a cell: the voltage over it and the current through it
    w(f, (10, 18), (30, 18)); f.circle(42, 18, 9, WHITE, INK, 1.6)
    for d in (-6.4, 6.4): f.line(42 - 6.4, 18 + d, 42 + 6.4, 18 - d, INK, 1.5)
    w(f, (51, 18), (70, 18), (70, 52), (10, 52), (10, 35)); w(f, (10, 29), (10, 18)); cell(f, 10, 32)
    for a in (-50, 0, 50):
        sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a))
        f.line(42 + 13 * sa, 18 - 13 * ca, 42 + 18 * sa, 18 - 18 * ca, HEAT, 1.6, cap="round")
    dim_h(f, 33, 51, 36, "U", 9); vel(f, 75, 30, 75, 44, INK); t(f, 85, 37, "I", INK, "middle")
def p_vastus(f):                     # a resistor heats while the current I flows through it
    w(f, (6, 40), (30, 40)); res(f, 46, 40, L=32, Wd=14); w(f, (62, 40), (86, 40))
    t(f, 46, 40, "R", INK, "middle", 12)
    for x in (38, 46, 54): f.line(x, 30, x, 18, HEAT, 1.9, cap="round")
    vel(f, 8, 28, 30, 28, INK); t(f, 19, 17, "I", INK)
def p_akku(f):                       # a battery stores the energy W = UQ
    f.rect(14, 18, 54, 30, GREY, INK, 1.9, 4); f.rect(68, 27, 6, 12, INK, INK, 1, 1)
    t(f, 24, 33, "+", INK, "middle", 16); t(f, 58, 33, "−", INK, "middle", 16)
    t(f, 41, 33, "Q", INK); t(f, 41, 8, "U", INK)

MAINS = [
    {"title": ["VIRTA JA", "JÄNNITE"], "branches": [
        {"label": [r"\text{varaus }\Delta Q\text{ kulkee}", r"\text{ajassa }\Delta t"], "boxes": [
            {"k": "concept", "n": "sähkövirta", "f": r"I = \frac{\Delta Q}{\Delta t}", "pic": p_virta}]},
        {"label": [T("resistanssi riippuu"), T("johtimen mitoista"), T("ja aineesta")], "boxes": [
            {"k": "concept", "n": "johtimen resistanssi", "f": r"R = \rho\,\frac{\ell}{A}", "pic": p_resistanssi},
            {"k": "concept", "n": "jännitehäviö johtimessa", "f": r"U = RI", "arrow": True, "pic": p_jannitehavio}]},
        {"label": [T("lähteen napajännite"), T("pienenee, kun"), T("virta kasvaa")], "boxes": [
            {"k": "concept", "n": "napajännite", "f": r"U = E - R_\text{s}I", "pic": p_napa}]},
    ]},
    {"title": ["KYTKENNÄT"], "branches": [
        {"label": [T("kokonaisresistanssi on")], "boxes": [
            {"k": "concept", "n": "sarjaan kytketyt vastukset", "f": r"R_\text{kok} = \Sigma R", "pic": p_sarja},
            {"k": "concept", "n": "rinnan kytketyt vastukset", "f": r"\frac{1}{R_\text{kok}} = \Sigma\frac{1}{R}", "pic": p_rinnan}]},
        {"label": [T("haarapisteessä ja"), T("silmukassa pätevät")], "boxes": [
            {"k": "law", "n": "Kirchhoffin 1. laki", "f": r"\Sigma I_\text{t} = \Sigma I_\text{l}", "pic": p_kirchhoff1},
            {"k": "law", "n": "Kirchhoffin 2. laki", "f": r"\Sigma \Delta V = 0", "pic": p_kirchhoff2}]},
    ]},
    {"title": ["TEHO JA", "ENERGIA"], "f": r"P = \frac{W}{\Delta t}", "branches": [
        {"label": [T("komponentissa teho on")], "boxes": [
            {"k": "concept", "n": "tehonkulutus johtimessa", "f": r"P = UI", "pic": p_teho},
            {"k": "concept", "n": "vastuksen teho", "f": r"P = RI^2", "arrow": True, "pic": p_vastus}]},
        {"label": [T("akun energia on")], "boxes": [
            {"k": "concept", "n": "sähköenergia", "f": r"W = UQ", "pic": p_akku}]},
    ]},
]
