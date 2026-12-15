"""Concept map of the unit fy9-kaasut, Paine, kaasut ja lämpövoimakone (draft, work queue 95.0; correction round of
2026-12-15). `python3 render.py fy9-kaasut` draws and checks it.

One notation for work in the whole map (teacher 2026-12-15): W is the work done ON the gas (the first law), W_k the work
the gas or the engine does; W = -W_k. Every picture and formula of the heat engine uses W_k."""
from kasitekartta import *
from yhteiset_lampo import *

ARIA = ("Käsitekartta: paine on nesteessä hydrostaattinen paine ja kaikkiaan kokonaispaine, kaasun tilan sitoo ideaalikaasun "
        "tilanyhtälö kokonaispaineen ja kelvinlämpötilan avulla, ja kaasun työ on (V, p)-kuvaajan pinta-ala, joka kytkeytyy "
        "lämpöopin 1. pääsääntöön ja lämpövoimakoneen hyötysuhteeseen.")
ETA = 0.4                            # the efficiency the two pictures of the heat engine are drawn with: W_k = ETA * Q_1


def tank(f):
    """An open tank of liquid, a point at the depth h under the free surface, and the liquid's density."""
    f.rect(12, 22, 62, 30, WATER_LIGHT, None, 0)
    f.path("M12,14 V52 H74 V14", "none", INK, 1.9); f.line(12, 22, 74, 22, WATER, 1.6)
    f.circle(34, 41, 2.5, INK, None); dim_v(f, 34, 22, 41, "h", -1)       # from the free surface to the middle of the point; no arrowheads
    t(f, 67, 30, r"\rho")


def p_neste(f):                      # the liquid's own pressure at the depth h
    tank(f); t(f, 40, 42, "p", INK, "start")


def p_kokonais(f):                   # the same tank: the air's pressure p_0 on the surface is added
    tank(f); t(f, 40, 42, r"p_\text{kok}", INK, "start"); t(f, 43, 12, r"p_0")


def p_tila(f):                       # a closed vessel of gas: n with the particles, p at the wall, V inside the vessel, T at a thermometer
    f.rect(10, 15, 46, 26, GLASS, INK, 1.9, 3)
    gas(f, [(15.5, 21), (25, 19.5), (37, 19.5), (29, 36.5), (40, 34), (46.5, 36.5), (51, 31)])
    thermometer(f, 46, 3, 25, .6, FORCE, 3.4); t(f, 54, 8, "T", INK, "start")
    t(f, 33, 26.5, "n"); t(f, 60, 29, "p", INK, "start"); t(f, 18.5, 33.5, "V")


KAKSI = (108, 60)
def p_kaksi(f):                      # the same gas in two states: five particles in both cylinders, the pistons at different heights
    yb = 39
    for x0, top, i, pts in ((12, 26, 1, [(4.5, 31), (10.5, 34.5), (15, 30), (20.5, 34.8), (24, 30.5)]),
                            (68, 11, 2, [(6, 17), (17, 22), (24, 15), (10, 31), (22, 34)])):
        f.rect(x0, top, 28, yb - top, GLASS, None, 0)
        f.path(f"M{x0},4 V{yb} H{x0 + 28} V4", "none", INK, 1.9)
        f.rect(x0 + 1, top - 5, 26, 5, ALUMINIUM, INK, 1.6, 1); gas(f, [(x0 + x, y) for x, y in pts], 2)
        t(f, x0 + 14, yb + 9.5, f"p_{i}, V_{i}, T_{i}", INK, "middle", 12)       # the three quantities of the state
    vel(f, 47, 24, 61, 24, INK, 1.6)


def p_kelvin(f): two_scales(f, kelvin=True)


def p_tyo(f):                        # (V, p): constant pressure from V_1 to V_2; the area under the line is the work done by the gas
    x0, y0, v1, v2, y = 16, 38, 32, 70, 18.5
    f.rect(v1, y, v2 - v1, y0 - y, WORK_FILL, None, 0)
    axes(f, "V", "p", x0, y0, 88, 4)
    helper(f, x0, y, v1, y); helper(f, v1, y, v1, y0 + 2.5, INK); helper(f, v2, y, v2, y0 + 2.5, INK)
    f.line(v1, y, v2, y, INK, 1.9); f.circle(v1, y, 2, INK); f.circle(v2, y, 2, INK)
    xm = (v1 + v2) / 2 + 4                                       # the direction of the process: an arrowhead on the line, to the right
    f.path(f"M{xm - 5.5},{y - 3.2} L{xm},{y} L{xm - 5.5},{y + 3.2}", "none", INK, 1.9, 'stroke-linecap="round"')
    t(f, (v1 + v2) / 2, (y + y0) / 2 + 2.2, r"W_\text{k}"); t(f, v1, y0 + 9, "V_1"); t(f, v2, y0 + 9, "V_2")


def p_paasaanto(f): first_law(f)


def p_kone(f):                       # a heat engine between a hot and a cold reservoir: Q_1 in, the work W_k out, Q_2 on to the cold one
    xc, yc, w1 = 34, 42, 7; wk = w1 * ETA; w2 = w1 - wk          # the widths of the flows: Q_1 = W_k + Q_2
    f.rect(8, 3, 52, 13, HEAT_LIGHT, HEAT, 1.5, 2); t(f, xc, 9.5, r"\text{kuuma}", INK, "middle", 12)
    f.rect(8, 68, 52, 13, COLD_LIGHT, COLD, 1.5, 2); t(f, xc, 74.5, r"\text{kylmä}", INK, "middle", 12)
    heat(f, xc, 17, xc, yc - 9, w1); heat(f, xc, yc + 9, xc, 67, w2); work(f, xc + 9, yc, 76, yc, wk)
    f.circle(xc, yc, 8.5, GREY, INK, 1.7)
    t(f, xc - 11, 26.5, "Q_1", INK, "end"); t(f, xc - 9, 58, "Q_2", INK, "end"); t(f, 67, yc - 11, r"W_\text{k}")


def p_kierros(f):                    # the heat Q_1 taken in a cycle splits into the work W_k and the heat Q_2
    x, w, top, bot = 36, 22, 6, 54; ym = top + ETA * (bot - top)
    f.rect(x, top, w, ym - top, WORK_FILL, WORK_EDGE, 1.5); f.rect(x, ym, w, bot - ym, HEAT_LIGHT, HEAT, 1.5)
    dim_v(f, x - 8, top, bot, "Q_1", -1)                         # the ends of the dimension are the top and the bottom of the whole bar
    t(f, x + w + 5, (top + ym) / 2, r"W_\text{k}", INK, "start"); t(f, x + w + 5, (ym + bot) / 2, "Q_2", INK, "start")


POIKKEAMAT = {
    r"T = (\theta + 273{,}15)\,\text{K}": "opettaja 2026-12-15 (toinen tarkistus): θ on celsiuslämpötilan lukuarvo, joten yksikkö K kuuluu koko summalle; sama muoto kuin kartassa 4 (fy9-lampo); jaksossa: T = θ + 273,15 K",
    r"p_\text{kok} = p_0 + \rho g h": "opettaja 2026-12-15: hydrostaattinen paine ja kokonaispaine erotetaan; jakson tekstissä kokonaispaine on lauseke p_0 + ρgh ilman omaa tunnusta",
    r"\eta = \frac{W_\text{k}}{Q_1}": "opettaja 2026-12-15: lämpövoimakoneen työllä sama tunnus kaikissa yhtälöissä ja kuvissa; jakson tekstissä ja MAFY:ssa kaava on η = W/Q_1, ja teksti sanoo, että tämä W on koneen tekemä työ W_k",
}

MAINS = [
    {"title": ["PAINE"], "f": r"p = \frac{F}{A}", "branches": [
        {"label": [T("syntyy nesteessä yläpuolisen"), T("nesteen painosta: se on")], "boxes": [
            {"k": "concept", "n": "hydrostaattinen paine", "f": r"p = \rho g h",
             "c": [r"\text{kun }g\text{ on vakio, paine-ero pintaan riippuu}", T("syvyydestä ja nesteen tiheydestä")], "pic": p_neste}]},
        {"label": [T("on kaikkiaan pinnan paineen"), T("ja nesteen paineen summa eli")], "boxes": [
            {"k": "concept", "n": "kokonaispaine", "f": r"p_\text{kok} = p_0 + \rho g h",
             "c": [T("kokonaispaine = absoluuttinen paine"), T("kaasulakeihin tarvitaan kokonaispaine")], "pic": p_kokonais}]},
    ]},
    {"title": ["KAASUN", "TILA"], "branches": [
        {"label": [r"\text{ilmoitetaan suureilla }p,\ V,\ n", r"\text{ja }T\text{, jotka sitoo yhteen}"], "boxes": [
            {"k": "law", "n": "ideaalikaasun tilanyhtälö", "f": r"pV = nRT",
             "c": [r"p\text{ on kokonaispaine, }T\text{ kelvinlämpötila}", T("pätee harvalle kaasulle")], "pic": p_tila}]},
        {"label": [T("muuttuu, ja kun kaasun määrä"), T("pysyy samana, pätee")], "boxes": [
            {"k": "law", "n": "tilanyhtälö vakioainemäärälle", "f": [r"\frac{pV}{T} = \text{vakio}", r"\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}"],
             "c": [T("ainemäärä ei muutu: kaasua ei"), T("lisätä eikä päästetä pois")], "pic": p_kaksi, "frame": KAKSI}]},
        {"label": [T("riippuu lämpötilasta, joka"), T("kaasulaeissa on aina")], "boxes": [
            {"k": "concept", "n": "kelvinlämpötila", "f": r"T = (\theta + 273{,}15)\,\text{K}",
             "c": [r"\theta\text{ on celsiuslämpötilan lukuarvo}", T("lämpötilojen suhteet vain kelvineinä")], "pic": p_kelvin, "frame": SCALES_FRAME}]},
    ]},
    {"title": ["KAASUN TYÖ"], "branches": [
        {"label": [T("on etumerkillinen pinta-ala"), r"(V, p)\text{-kuvaajan alla, vakiopaineessa}"], "boxes": [
            {"k": "concept", "n": "kaasun tekemä laajenemistyö", "f": r"W_\text{k} = p\Delta V",
             "c": [r"\text{nuoli oikealle: kaasu laajenee, }W_\text{k} > 0", r"\Delta V = V_2 - V_1\text{; puristuksessa }W_\text{k} < 0"], "see": "fy9-mittaaminen", "pic": p_tyo}]},
        {"label": [T("muuttaa lämmön ohella"), T("kaasun sisäenergiaa: pätee")], "boxes": [
            {"k": "law", "n": "lämpöopin 1. pääsääntö", "f": [r"\Delta U = Q + W", r"W = -W_\text{k}"],
             "c": [r"W\text{ on kaasuun tehty työ,}", r"W_\text{k}\text{ kaasun tekemä työ}"], "see": "fy9-lampo", "pic": p_paasaanto}]},
        {"label": [T("on koneen kierroksessa"), T("lämpöjen erotus eli")], "boxes": [
            {"k": "concept", "n": "koneen tekemä työ", "f": r"W_\text{k} = Q_1 - Q_2",
             "c": [r"\text{kierroksessa kaasun }\Delta U = 0"], "pic": p_kierros}]},
        {"label": [T("jaettuna koneen ottamalla"), T("lämmöllä on")], "boxes": [
            {"k": "concept", "n": "lämpövoimakoneen hyötysuhde", "f": r"\eta = \frac{W_\text{k}}{Q_1}",
             "c": [r"W_\text{k}\text{ on koneen tekemä työ}", r"\text{MAFY-taulukossa sen tunnus on }W"], "see": "fy9-energia", "pic": p_kone, "frame": (92, 84)}]},
    ]},
]
