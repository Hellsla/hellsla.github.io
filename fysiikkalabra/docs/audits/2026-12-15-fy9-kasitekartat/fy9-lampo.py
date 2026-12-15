"""Concept map of the unit fy9-lampo, Lämpö ja olomuodon muutokset (draft, work queue 95.0)."""
from kasitekartta import *
from yhteiset_lampo import *

def hot(f, x1, y1, x2, y2): f.arrow(x1, y1, x2, y2, HEAT, 1.5, 6.5)

def p_paasaanto(f): first_law(f)
def p_lampotila(f): two_scales(f)
def p_cmdt(f):                       # water of mass m warms on a flame: the thermometer rises by dT
    vessel(f, 20, 40, 36, 22, .72); t(f, 31, 32, "m", INK, "middle", 12)
    f.line(14, 41.5, 62, 41.5, INK, 1.8, cap="round"); flame(f, 38, 57, 13)
    thermometer(f, 47, 5, 33, .65, FORCE, 3.6)
    t(f, 70, 13, r"\Delta T", INK); hot(f, 60, 54, 60, 44); t(f, 72, 50, "Q", HEAT)


def _plateau(f, pts, a, b, y, dy):
    axes(f, "Q", "T"); curve(f, pts, INK, 1.9); f.line(a, y, b, y, HEAT, 4.5, cap="round")
    for x in (a, b): f.line(x, y, x, y - dy + 3, MUTED, 1.2, "3 3")
    dim_h(f, a, b, y - dy, "Q", dy=-9)
def p_sulaminen(f):                  # ice melts in water: heat goes in, the temperature stays at 0 degrees
    vessel(f, 36, 52, 40, 30, .62)
    ice(f, 43, 38, 10); ice(f, 57, 36.5, 9)
    hot(f, 6, 40, 30, 40); t(f, 17, 29, "Q", HEAT)
    t(f, 56, 11, r"0\,{}^\circ\text{C}", INK, "middle", 12)


def p_hoyrystys(f):                  # water boils: heat goes in, the temperature stays at 100 degrees
    vessel(f, 12, 40, 36, 20, .6)
    for x, y in ((22, 35), (30, 32), (38, 36)): f.circle(x, y, 1.6, WHITE, WATER, 1)
    f.line(8, 41.5, 52, 41.5, INK, 1.8, cap="round"); flame(f, 30, 57, 13); steam(f, 30, 18, 3, 12)
    hot(f, 52, 54, 52, 44); t(f, 63, 50, "Q", HEAT)
    t(f, 70, 22, r"100\,{}^\circ\text{C}", INK, "middle", 12)


def p_tasapaino(f):                  # a hot piece of metal in cool water in an insulated cup: heat flows until they are as warm
    f.rect(16, 12, 60, 44, "none", MUTED, 1.4, 5, 'stroke-dasharray="4 3"')
    vessel(f, 22, 52, 48, 34, .78)
    f.rect(40, 38, 13, 13, HEAT_LIGHT, HEAT, 1.8, 1.5)
    hot(f, 54, 44.5, 66, 44.5); hot(f, 39, 44.5, 27, 44.5); t(f, 61, 32, "Q", HEAT, size=12)


def p_pituus(f):                     # a rod before and after warming
    f.rect(8, 10, 52, 8, GREY, INK, 1.6, 2); t(f, 34, 26, "l_0")
    f.rect(8, 36, 64, 8, HEAT_LIGHT, INK, 1.6, 2); t(f, 34, 51, "l")
    f.line(60, 12, 60, 46, MUTED, 1.2, "3 3")
    f.line(60, 50, 72, 50, INK, 1.5); f.line(60, 46, 60, 54, INK, 1.5); f.line(72, 46, 72, 54, INK, 1.5)
    t(f, 82, 50, r"\Delta l", size=12)
def p_tilavuus(f):                   # a liquid expands up a narrow tube
    f.circle(34, 46, 10, "#cfe5f5", INK, 1.9); f.rect(30, 8, 8, 36, WHITE, INK, 1.9, 2)
    f.rect(31.5, 20, 5, 26, COLD, None, 0); f.circle(34, 46, 8.5, COLD, None, 0)
    f.line(40, 38, 56, 38, MUTED, 1.2, "3 3"); f.line(40, 20, 56, 20, INK, 1.5)
    t(f, 60, 38, "V_0", anchor="start"); t(f, 60, 20, "V", anchor="start")

MAINS = [
    {"title": ["SISÄENERGIA"], "branches": [
        {"label": [r"\text{muuttuu, kun lämpöä }Q", T("siirtyy tai tehdään työtä")], "boxes": [
            {"k": "law", "n": "lämpöopin 1. pääsääntö", "f": r"\Delta U = Q + W", "pic": p_paasaanto}]},
        {"label": [T("hiukkasten lämpöliikkeen"), T("voimakkuutta kuvaa")], "boxes": [
            {"k": "concept", "n": "lämpötila", "f": r"T = \theta + 273{,}15", "pic": p_lampotila}]},
    ]},
    {"title": ["LÄMPÖMÄÄRÄ"], "branches": [
        {"label": [T("nostaa lämpötilaa, kun"), T("olomuoto ei muutu")], "boxes": [
            {"k": "concept", "n": "siirtynyt lämpömäärä", "f": r"Q = cm\Delta T", "pic": p_cmdt}]},
        {"label": [T("muuttaa olomuotoa, jolloin"), T("lämpötila pysyy vakiona")], "boxes": [
            {"k": "concept", "n": "sulamislämpö", "f": r"Q = sm", "pic": p_sulaminen},
            {"k": "concept", "n": "höyrystymislämpö", "f": r"Q = rm", "pic": p_hoyrystys}]},
        {"label": [T("siirtyy eristetyssä"), T("astiassa, kunnes"), T("lämpötila on sama")], "boxes": [
            {"k": "law", "n": "lämpötasapaino", "f": r"Q_\text{luovutettu} = Q_\text{vastaanotettu}", "pic": p_tasapaino}]},
    ]},
    {"title": ["LÄMPÖ-", "LAAJENEMINEN"], "branches": [
        {"label": [T("lämpötilan muuttuessa"), T("kappaleen pituus muuttuu")], "boxes": [
            {"k": "concept", "n": "pituuden lämpölaajeneminen", "f": r"l = l_0(1 + \alpha\Delta T)", "pic": p_pituus}]},
        {"label": [T("samalla muuttuu"), T("myös tilavuus")], "boxes": [
            {"k": "concept", "n": "tilavuuden lämpölaajeneminen", "f": r"V = V_0(1 + \gamma\Delta T)", "pic": p_tilavuus}]},
    ]},
]
