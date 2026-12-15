"""Concept map of the unit fy9-kaasut, Paine, kaasut ja lämpövoimakone (draft, work queue 95.0)."""
from kasitekartta import *
from yhteiset_lampo import *


def tank(f, label=True):
    f.rect(12, 22, 62, 30, WATER_LIGHT, None, 0)
    f.path("M12,14 V52 H74 V14", "none", INK, 1.9)
    f.line(12, 22, 74, 22, WATER, 1.6)


def p_neste(f):                      # depth h in a liquid of density rho
    tank(f); f.circle(34, 44, 2.5, INK, None); dim_v(f, 34, 22, 44, "h", -1)
    t(f, 58, 38, r"\rho")


def p_kokonais(f):                   # air presses on the surface: p_0 plus the liquid's pressure
    tank(f); f.line(12, 22, 74, 22, WATER, 1.6)
    for x in (30, 54): force(f, x, 3, x, 19)
    t(f, 42, 10, r"p_0", FORCE, "middle", 12)
    f.circle(34, 44, 2.5, INK, None); dim_v(f, 34, 22, 44, "h", -1)


def dots(f, pts, col=INK):
    for x, y in pts: f.circle(x, y, 2.2, col, None)


def p_tila(f):                       # a closed vessel of gas: pressure p, volume V, amount n, temperature T
    f.rect(12, 8, 44, 30, WHITE, INK, 1.9, 3)
    dots(f, [(20, 14), (34, 14), (48, 18), (22, 30), (40, 30), (50, 32), (24, 22)])
    t(f, 34, 49, "V"); t(f, 70, 15, "p"); t(f, 70, 32, "T", HEAT); t(f, 34, 22, "n", INK, "middle", 12)     # all four quantities of pV = nRT


def p_kaksi(f):                      # a gas goes from state 1 to state 2 in a cylinder with a piston
    for x0, top, lab, vx in ((6, 30, "V_1", 18), (52, 16, "V_2", 64)):
        f.rect(x0, top, 30, 44 - top, SAND_LIGHT, None, 0)
        f.path(f"M{x0},8 V44 H{x0 + 30} V8", "none", INK, 1.9)
        f.rect(x0, top - 5, 30, 5, GREY, INK, 1.6)
        t(f, vx, 51, lab, INK, "middle", 12)
    vel(f, 38, 33, 50, 33, INK, 1.6)


def p_kelvin(f): two_scales(f)


def p_tyo(f):                        # (V, p) graph: constant pressure, the area under it is the work
    f.path("M30,22 H68 V50 H30 Z", FORCE_LIGHT, FORCE, 1.6)
    axes(f, "V", "p"); t(f, 49, 38, r"W_\text{k}")
    f.line(12, 22, 30, 22, MUTED, 1.2, "3 3")


def p_paasaanto(f): first_law(f)


def p_kone(f):                       # a heat engine between a hot and a cold reservoir: Q1 in, work out, Q2 out
    f.rect(4, 8, 7, 34, HEAT_LIGHT, HEAT, 1.4, 2); f.rect(81, 8, 7, 34, COLD_LIGHT, COLD, 1.4, 2)
    vel(f, 11, 25, 37, 25, ACCEL, 1.5); t(f, 24, 14, r"Q_1", ACCEL, "middle", 12)
    vel(f, 55, 25, 80.5, 25, ACCEL, 1.5); t(f, 68, 14, r"Q_2", ACCEL, "middle", 12)
    f.circle(46, 25, 8, GREY, INK, 1.6)
    force(f, 46, 33.5, 46, 55); t(f, 57, 47, "W", FORCE)


def p_kierros(f):                    # the heat Q1 splits into the work W and the heat Q2
    f.rect(30, 6, 22, 18, FORCE_LIGHT, FORCE, 1.6)
    f.rect(30, 24, 22, 30, COLD_LIGHT, COLD, 1.6)
    dim_v(f, 24, 6, 54, r"Q_1", -1)
    t(f, 56, 15, r"W_\text{k}", FORCE, "start"); t(f, 56, 39, r"Q_2", COLD, "start", 12)


MAINS = [
    {"title": ["PAINE"], "f": r"p = \frac{F}{A}", "branches": [
        {"label": [T("kasvaa nesteessä"), T("syvyyden mukana")], "boxes": [
            {"k": "concept", "n": "hydrostaattinen paine", "f": r"p = \rho g h", "pic": p_neste}]},
        {"label": [T("pinnalla on lisäksi"), r"\text{ilmanpaine }p_0"], "boxes": [
            {"k": "concept", "n": "kokonaispaine", "f": r"p_0 + \rho g h", "pic": p_kokonais}]},
    ]},
    {"title": ["KAASUN", "TILA"], "branches": [
        {"label": [T("kuvaa kaasun, kun"), T("ainemäärä tunnetaan")], "boxes": [
            {"k": "law", "n": "ideaalikaasun tilanyhtälö", "f": r"pV = nRT", "pic": p_tila}]},
        {"label": [T("tilanmuutoksessa, kun"), T("ainemäärä pysyy samana")], "boxes": [
            {"k": "law", "n": "tilanyhtälö vakioainemäärälle", "f": r"\frac{pV}{T} = \text{vakio}", "pic": p_kaksi}]},
        {"label": [T("vaatii lämpötilan"), T("kelvineinä")], "boxes": [
            {"k": "concept", "n": "kelvinlämpötila", "f": r"T = \theta + 273{,}15\,\text{K}", "pic": p_kelvin}]},
    ]},
    {"title": ["KAASUN TYÖ"], "branches": [
        {"label": [T("vakiopaineessa laajeneva"), T("kaasu tekee työn")], "boxes": [
            {"k": "concept", "n": "kaasun tekemä laajenemistyö", "f": r"W_\text{k} = p\Delta V", "pic": p_tyo}]},
        {"label": [T("sisäenergiaa muuttavat"), T("lämpö ja kaasuun"), r"\text{tehty työ }W"], "boxes": [
            {"k": "law", "n": "lämpöopin 1. pääsääntö", "f": r"\Delta U = Q + W", "pic": p_paasaanto}]},
        {"label": [T("lämpövoimakoneessa työn"), T("osuus otetusta lämmöstä on")], "boxes": [
            {"k": "concept", "n": "lämpövoimakoneen hyötysuhde", "f": r"\eta = \frac{W}{Q_1}", "pic": p_kone}]},
        {"label": [T("koneen kierroksessa"), r"\Delta U = 0\text{, joten}"], "boxes": [
            {"k": "concept", "n": "koneen tekemä työ", "f": r"W_\text{k} = Q_1 - Q_2", "pic": p_kierros}]},
    ]},
]
