"""Concept map of the unit fy9-mittaaminen, Mittaaminen, epävarmuus ja kuvaajat (work queue 95.0; the teacher's correction
round of 2026-12-15). `python3 render.py fy9-mittaaminen` draws and checks it. Every dashed line, fitted line and
triangle is computed from the points or the function drawn in the same picture."""
from kasitekartta import *
from yhteiset_mittaus import kulmakerroin, vakiotermi, tangentti, sekantti, ala, dot, FIT_FRAME, SEK_FRAME

XS = (20, 30, 36, 54, 66)                      # five repeated results on the scale (01.01, 01.02)
MEAN = sum(XS) / len(XS)


def _asteikko(f, y):                 # a measuring scale: the line of the results
    f.line(6, y, 86, y, INK, 1.6, cap="round")
    for x in range(10, 86, 8): f.line(x, y, x, y + 3.5, INK, 1)


def p_keskiarvo(f):                  # 01.01: the dashed line stands at the mean of the five drawn results
    _asteikko(f, 44)
    f.line(MEAN, 16, MEAN, 47.5, HEAT, 1.8, "4 2.5"); t(f, MEAN, 9, r"\bar{x}", HEAT)
    for x in XS: dot(f, x, 38.5)


def p_puolikas(f):                   # 01.02: the whole range is one dimension; one half of it is the uncertainty
    lo, hi = min(XS), max(XS); mid = (lo + hi) / 2
    _asteikko(f, 39)
    for x in (lo, hi): f.line(x, 14, x, 30, MUTED, 1.1, "3 2.5")
    f.line(lo, 19, hi, 19, INK, 1.2); f.line(mid, 19, hi, 19, HEAT, 2.6)
    for x in (lo, mid, hi): f.line(x, 15.5, x, 22.5, INK, 1.2)
    t(f, (mid + hi) / 2, 10, r"\Delta x")
    for x in XS: dot(f, x, 33.5)
    t(f, lo, 51, r"x_\text{min}", INK, "middle", 12); t(f, hi, 51, r"x_\text{max}", INK, "middle", 12)


def p_suhteellinen(f):               # 01.03: the uncertainty and the result from the same zero, on the same scale: a quarter
    x0, L, part = 12, 72, 0.25
    f.rect(x0, 29, L, 11, COLD_LIGHT, INK, 1.4); f.rect(x0, 11, L * part, 9, HEAT_LIGHT, HEAT, 1.4)
    for i in (1, 2, 3): f.line(x0 + L * i / 4, 29, x0 + L * i / 4, 40, INK, 1, "2 2")
    f.line(x0 + L * part, 20, x0 + L * part, 29, MUTED, 1, "2 2")
    f.line(x0, 7, x0, 45, INK, 1.6, cap="round")
    t(f, x0 + L * part + 4, 15.5, r"\Delta x", INK, "start"); t(f, x0 + L / 2, 48.5, r"|\bar{x}|")


def p_satunnais(f):                  # 01.04: hits scattered round the centre of the target
    target(f, 46, 30, 25, ((-10, -7), (9, -12), (13, 6), (-5, 12), (-15, 5)))


def p_systemaattinen(f):             # 01.05: the same target, as many hits: a tight group moved to one side, the hits apart
    c = (12.2, -9.6); hits = ((8, -13), (13.5, -13.5), (10.5, -8.5), (16, -9), (13, -4))
    target(f, 46, 30, 25, [(c[0] + 1.15 * (x - c[0]), c[1] + 1.15 * (y - c[1])) for x, y in hits])


def p_kulmakerroin(f): kulmakerroin(f)          # 01.06 (shared with 02.05)
def p_vakiotermi(f): vakiotermi(f)              # 01.07 (shared with 02.06)


BARS = [(x, 43 - 0.40 * (x - 12) + d) for x, d in ((24, 1), (40, -1), (56, 0.8), (72, -0.8))]; ERR = 5      # four points with a vertical uncertainty bar (01.08)


def aariviivat():
    """The steepest and the shallowest line that still pass through every bar: of all lines through an upper end of one
    bar and a lower end of another, the ones that cut every bar, with the largest and the smallest slope."""
    ends = [(x, y + s * ERR) for x, y in BARS for s in (1, -1)]; ok = []
    for i, (xa, ya) in enumerate(ends):
        for xb, yb in ends[i + 1:]:
            if xa == xb: continue
            k = (yb - ya) / (xb - xa); b = ya - k * xa
            if all(abs(k * x + b - y) <= ERR + 1e-9 for x, y in BARS): ok.append((k, b))
    return min(ok), max(ok)          # the picture's y grows downward: the smallest k is the steepest rising line


def p_dk(f):                         # 01.08: the two extreme lines are computed from the drawn bars and differ by line style
    axes(f, "x", "y", 12, 54, 104, 5)
    (k1, b1), (k2, b2) = aariviivat()
    f.line(17, k1 * 17 + b1, 78, k1 * 78 + b1, INK, 1.5); f.line(17, k2 * 17 + b2, 78, k2 * 78 + b2, INK, 1.5, "5 2.5")
    for x, y in BARS:
        f.line(x, y - ERR, x, y + ERR, INK, 1.2)
        for yy in (y - ERR, y + ERR): f.line(x - 2.2, yy, x + 2.2, yy, INK, 1.2)
        dot(f, x, y, 2.2)
    t(f, 80.5, k1 * 78 + b1 - 2.5, r"k_\text{max}", INK, "start", 12); t(f, 80.5, k2 * 78 + b2 + 3.5, r"k_\text{min}", INK, "start", 12)


TS = (1, 2, 3, 4)                    # the same four measurements in 01.09 and 01.10: x is proportional to t^2
_XY = lambda tt: 50 - 2.5 * tt * tt


def p_alkuperainen(f):               # 01.09: the points on the curved (t, x) graph
    axes(f, "t", "x")
    smooth(f, lambda X: _XY((X - 12) / 17), 12, 82, INK, 1.8)
    for tt in TS: dot(f, 12 + 17 * tt, _XY(tt))


def p_t2x(f):                        # 01.10: the same heights, the horizontal places squared: the points fall on a line
    axes(f, r"t^2", "x")
    f.line(12, 50, 12 + 4.25 * 16.6, _XY(16.6 ** 0.5), INK, 1.8, cap="round")
    for tt in TS: dot(f, 12 + 4.25 * tt * tt, _XY(tt))


def p_hetkellinen(f): tangentti(f)   # 01.11 (shared with 06.07)
def p_keskinopeus(f): sekantti(f)    # the secant: the two points' coordinates on the axes (frame SEK_FRAME)
def p_ala(f): ala(f)                 # 01.12


S = lambda s: rf"\text{{{s}}}"
MAINS = [
    {"title": ["MITTAUSTULOS"], "f": r"\bar{x} \pm \Delta x", "branches": [
        {"label": [T("ilmoittaa parhaan arvion,"), T("joka toistoista laskettuna on")], "boxes": [
            {"k": "concept", "n": "keskiarvo", "f": r"\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}", "pic": p_keskiarvo}]},
        {"label": [T("ilmoittaa epävarmuuden,"), T("jonka yksi arvio on")], "boxes": [
            {"k": "concept", "n": "vaihteluvälin puolikas", "f": r"\Delta x = \frac{x_\text{max} - x_\text{min}}{2}",
             "c": [T("karkea arvio muutaman toiston hajonnasta;"), T("ei paljasta systemaattista virhettä")], "pic": p_puolikas}]},
        {"label": [T("ilmoittaa epävarmuuden, joka"), T("tulokseen verrattuna on")], "boxes": [
            {"k": "concept", "n": "suhteellinen epävarmuus", "f": r"\varepsilon = \frac{\Delta x}{|\bar{x}|}",
             "c": [T("vertaa epävarmuutta tuloksen itseisarvoon;"), T("kuvassa neljäsosa eli ") + r"25\,\%"], "see": "fy9-kokeellisuus", "pic": p_suhteellinen}]},
        {"label": [T("poikkeaa oikeasta arvosta,"), T("kun mittauksessa on")], "boxes": [
            {"k": "concept", "n": "satunnaisvirhe", "c": [T("tulokset hajallaan; riippumattomat toistot"), T("pienentävät keskiarvon satunnaisepävarmuutta")], "pic": p_satunnais},
            {"k": "concept", "n": "systemaattinen virhe", "c": [T("kaikki tulokset samaan suuntaan;"), T("toisto ei poista")], "pic": p_systemaattinen}]},
    ]},
    {"title": ["SUORAN", "SOVITUS"], "f": r"y = kx + b", "branches": [
        {"label": [T("antaa suoran,"), T("josta luetaan")], "boxes": [
            {"k": "concept", "n": "kulmakerroin", "f": r"k = \frac{\Delta y}{\Delta x}",
             "c": [T("suoran kahdesta toisistaan kaukana"), T("olevasta pisteestä, ei mittauspisteistä")], "pic": p_kulmakerroin, "frame": FIT_FRAME},
            {"k": "concept", "n": "vakiotermi", "f": r"b = y(0)",
             "c": [r"\text{suoran ja }y\text{-akselin leikkauskohta;}", r"\text{sama yksikkö kuin suureella }y"], "pic": p_vakiotermi, "frame": FIT_FRAME}]},
        {"label": [T("antaa myös jyrkimmän ja loivimman"), T("suoran: yksi tapa arvioida, mikä on")], "boxes": [
            {"k": "concept", "n": "kulmakertoimen epävarmuus", "f": r"\Delta k = \frac{k_\text{max} - k_\text{min}}{2}",
             "c": [T("kumpikin suora kulkee"), T("jokaisen epävarmuusjanan kautta")], "pic": p_dk, "frame": FIT_FRAME}]},
        {"label": [T("onnistuu, kun sopiva muuttujanvaihto"), T("suoristaa kuvaajan; vaiheet ovat")], "boxes": [
            {"k": "concept", "n": "alkuperäinen mittaus", "f": r"x = \frac{a}{2} \cdot t^2",
             "c": [r"\text{kun }a\text{ on vakio ja }x_0 = v_0 = 0\text{;}", r"(t, x)\text{-pisteet kaartuvat: suora ei sovi}"], "pic": p_alkuperainen},
            {"k": "concept", "n": "(t², x)-kuvaaja", "nt": r"(t^2, x)\text{-kuvaaja}", "f": [r"k = \frac{a}{2}", r"a = 2k"], "arrow": True,
             "c": [T("samat pisteet: origon kautta kulkeva suora")],
             "see": "fy9-kokeellisuus", "pic": p_t2x}]},
    ]},
    {"title": ["KUVAAJAN", "TULKINTA"], "branches": [
        {"label": [r"\text{käyttää }(t, x)\text{-käyrän tangenttia,}", T("jonka kulmakerroin on")], "boxes": [
            {"k": "concept", "n": "hetkellinen nopeus", "f": r"v = \frac{\Delta x}{\Delta t}",
             "c": [r"\Delta x \text{ ja } \Delta t \text{ luetaan tangentilta;}", r"(t, v)\text{-käyrän tangentista kiihtyvyys}"], "pic": p_hetkellinen}]},
        {"label": [r"\text{käyttää }(t, x)\text{-käyrän sekanttia,}", T("jonka kulmakerroin on")], "boxes": [
            {"k": "concept", "n": "keskinopeus", "f": r"v_\text{k} = \frac{x_2 - x_1}{t_2 - t_1}",
             "c": [T("koko aikaväliltä, ei yhdeltä hetkeltä")], "pic": p_keskinopeus, "frame": SEK_FRAME}]},
        {"label": [T("antaa uuden suureen, kun"), T("käyrän alta lasketaan")], "boxes": [
            {"k": "concept", "n": "pinta-ala", "f": [r"(t, v)\!:\ \Delta x \qquad (t, F)\!:\ I", r"(s, F_\parallel)\!:\ W \qquad (t, P)\!:\ E"],
             "c": [T("kuvassa siirtymä nopeuskuvaajasta;"), T("yksikkö on akselien yksiköiden tulo")], "see": "fy9-liike", "pic": p_ala}]},
    ]},
]

POIKKEAMAT = {
    r"\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}": "MAFY: keskiarvo. Jakson tekstissä on vain tunnus; kaava on jaksossa fy9-kokeellisuus.",
    r"\varepsilon = \frac{\Delta x}{|\bar{x}|}": "Opettaja 2026-12-15: merkintä yhtenäiseksi kartan 2 kanssa; kuvaohje 01.03 käyttää itseisarvoa. Jaksossa lisäksi kerroin 100 %.",
    r"x = \frac{a}{2} \cdot t^2": "Opettaja 2026-12-15 (01.09–01.12): sama paikan tunnus x kaikissa kuvissa; jakson tekstissä s.",
    r"v = \frac{\Delta x}{\Delta t}": "Jakson tekstissä tunnuksella s; tässä kartassa paikan tunnus on x (opettaja 01.09–01.12).",
    r"v_\text{k} = \frac{x_2 - x_1}{t_2 - t_1}": "Opettaja 2026-12-15: erota hetkellinen nopeus ja keskinopeus. Sekantin kahden pisteen koordinaatein; jaksossa fy9-liike muodossa v_k = Δx/Δt, missä Δx = x_2 − x_1.",
    r"b = y(0)": "Jaksossa sanoin: vakiotermi b on y:n arvo, kun x = 0.",
    r"(t, v)\!:\ \Delta x \qquad (t, F)\!:\ I": "Ei kaava: mitä pinta-ala tarkoittaa eri akseleilla (opettaja 2026-12-15).",
    r"(s, F_\parallel)\!:\ W \qquad (t, P)\!:\ E": "Ei kaava: mitä pinta-ala tarkoittaa eri akseleilla (opettaja 2026-12-15). Opettaja 2026-12-15 (toinen tarkistus): työ on siirtymän suuntaisen voimakomponentin F∥ kuvaajan ala; jaksossa: F(x)-kuvaajasta työ W.",
}

ARIA = ("Käsitekartta: mittaustulos on keskiarvo ja sen epävarmuus, suoran sovitus antaa kulmakertoimen ja vakiotermin, "
        "ja kuvaajan tulkinnassa tangentin kulmakerroin, sekantin eli kahden pisteen kautta kulkevan suoran kulmakerroin ja pinta-ala antavat kukin oman suureensa.")
