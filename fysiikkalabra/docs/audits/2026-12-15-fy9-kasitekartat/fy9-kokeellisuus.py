"""Concept map of the unit fy9-kokeellisuus, Kokeellinen työ ja sen arviointi (work queue 95.0; the teacher's correction
round of 2026-12-15). `python3 render.py fy9-kokeellisuus` draws and checks it.

One experiment runs through the whole map: the acceleration of free fall from the period of a pendulum (the teacher's
proposal; the unit's own text has no single running experiment, and its opening illustration is a pendulum). The
pictures of one measurement share their numbers: the three timings and their mean (02.01, 02.03), the timing
uncertainty against one and ten periods (02.02, 02.04; in seconds 0,2 s against 1,0 s and 10,0 s), one data set and its fitted line (02.05, 02.06, 02.07)."""
from kasitekartta import *
from yhteiset_mittaus import kulmakerroin, vakiotermi, hajonta, dot, FIT_WIDE

PIT = "l"                            # the pendulum's length as MAFY and the unit fy9-aallot write it (the teacher's list writes ℓ)
CEIL = 8                             # the ceiling the pendulums hang from


def _katto(f, x0, x1):
    f.line(x0, CEIL, x1, CEIL, INK, 2, cap="round")
    for x in range(int(x0) + 3, int(x1) - 1, 6): f.line(x, CEIL - 1, x + 3, CEIL - 4.5, MUTED, 1.1, cap="round")


def _heiluri(f, px, L, deg=0.0, r=4.5, ghost=False):
    """A pendulum hanging from (px, CEIL): its length L is measured to the middle of the bob. Returns the bob's middle."""
    a = math.radians(deg); bx, by = px + L * math.sin(a), CEIL + L * math.cos(a)
    if ghost:
        f.line(px, CEIL, bx, by, MUTED, 1, "3 2")
        f.add(f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="{r:g}" fill="none" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    else:
        f.line(px, CEIL, bx, by, INK, 1.3); ball(f, bx, by, r)
    return bx, by


def _kaari(f, px, R, a0, a1, col=MUTED, w=1.1, dash="3 2", heads=False):
    """An arc of the bob's path about the pivot (px, CEIL), from the angle a0 to a1 (degrees from the vertical)."""
    P = lambda a: (px + R * math.sin(math.radians(a)), CEIL + R * math.cos(math.radians(a)))
    curve(f, [P(a0 + (a1 - a0) * i / 24) for i in range(25)], col, w, dash=dash)
    if heads:
        for a, s in ((a0, 1), (a1, -1)):
            x, y = P(a); tx, ty = s * math.cos(math.radians(a)), -s * math.sin(math.radians(a))       # the direction of travel away from the end
            for q in (1, -1): f.line(x, y, x + 5 * tx - q * 2.6 * ty, y + 5 * ty + q * 2.6 * tx, col, w, cap="round")


def _kaarinuoli(f, px, R, a0, a1, col=INK, w=1.3):
    """An arc arrow along the bob's path about the pivot (px, CEIL): from the angle a0 to a1, its head at a1."""
    P = lambda a: (px + R * math.sin(math.radians(a)), CEIL + R * math.cos(math.radians(a)))
    curve(f, [P(a0 + (a1 - a0) * i / 24) for i in range(25)], col, w)
    s = 1 if a1 > a0 else -1; (x, y) = P(a1); tx, ty = s * math.cos(math.radians(a1)), -s * math.sin(math.radians(a1))      # the direction of travel at the tip
    for q in (1, -1): f.line(x, y, x - 5.5 * tx - q * 2.8 * ty, y - 5.5 * ty + q * 2.8 * tx, col, w, cap="round")


SMALL = 12                           # the small angle the pendulums are drawn at (fy9-aallot draws 8 degrees); the there-and-back picture uses 14


def p_malli(f):                      # the model's quantities: the pendulum's length l and g
    px, L, deg = 48, 36, SMALL; a = math.radians(deg)
    _katto(f, 28, 68); f.line(px, CEIL, px, 50, MUTED, 1, "3 2")
    bx, by = _heiluri(f, px, L, deg)
    t(f, (px + bx) / 2 + 6 * math.cos(a), (CEIL + by) / 2 - 6 * math.sin(a) + 1, PIT)
    acc(f, 20, 18, 20, 38); t(f, 12, 28, "g", ACCEL)


def p_muutettava(f):                 # the same pendulum at three lengths
    _katto(f, 8, 84)
    for i, (px, L) in enumerate(((20, 16), (44, 26), (68, 36))):
        _heiluri(f, px, L, 0, 4); t(f, px + 4, CEIL + (L - 4) / 2 + 1, rf"{PIT}_{i + 1}", INK, "start")


def p_mitattava(f):                  # one whole period, timed with a stopwatch: from one extreme position to the other, and back
    px, L, deg = 30, 28, 18          # the two extreme positions of the bob stay apart
    _katto(f, 10, 50); _heiluri(f, px, L, -deg, 4.5, ghost=True); _heiluri(f, px, L, deg)
    _kaarinuoli(f, px, L + 9.5, deg, -deg)               # there: from the bob's extreme position to the other one (dashed)
    _kaarinuoli(f, px, L + 17, -deg, deg)                # and back: a separate arrow, so that the two halves of the period are told apart
    stopwatch(f, 74, 24, 10); t(f, 74, 45, "T")


def p_vakioitavat(f):                # what stays the same: the small angle of release and the bob
    px, L, deg, R = 38, 36, SMALL, 22; a = math.radians(deg)
    _katto(f, 18, 58); f.line(px, CEIL, px, 50, MUTED, 1, "3 2")
    bx, by = _heiluri(f, px, L, deg, 5)
    _kaari(f, px, R, 0, deg, INK, 1.2, None)
    mx, my = px + (R + 1.5) * math.sin(a / 2), CEIL + (R + 1.5) * math.cos(a / 2)      # the angle is named outside its narrow arc, as in fy9-aallot
    f.line(mx, my, 27.5, 35, MUTED, 1); t(f, 26, 36, r"\theta", INK, "end"); t(f, bx + 9, by, "m", INK, "start")


TIMES = (24, 52, 62)                 # three timings of the same pendulum on one time axis (02.01, 02.03)
T_MEAN = sum(TIMES) / 3; T_ERR = (max(TIMES) - min(TIMES)) / 2


def _aika_akseli(f, y):
    vel(f, 6, y, 88, y, INK, 1.4); t(f, 86, y - 9, "T", INK, "end", 12)
    for x in range(12, 80, 8): f.line(x, y, x, y + 3.5, INK, 1)


def p_keskiarvo(f):                  # 02.01: the dashed line stands at the mean of the three drawn timings
    _aika_akseli(f, 44)
    f.line(T_MEAN, 16, T_MEAN, 47.5, HEAT, 1.8, "4 2.5"); t(f, T_MEAN, 9, r"\bar{T}", HEAT)
    for x in TIMES: dot(f, x, 38.5)


def p_tulos(f):                      # 02.03: the mean with its two-sided bar; one half of the bar is the uncertainty
    _aika_akseli(f, 50)
    f.line(T_MEAN - T_ERR, 22, T_MEAN + T_ERR, 22, HEAT, 1.8)
    for x in (T_MEAN - T_ERR, T_MEAN + T_ERR): f.line(x, 17.5, x, 26.5, HEAT, 1.8)
    f.circle(T_MEAN, 22, 3, HEAT, INK, 1.2); t(f, T_MEAN, 10, r"\bar{T}")
    dim_h(f, T_MEAN, T_MEAN + T_ERR, 31, r"\Delta T", 9)


T1, N, REL = 7.8, 10, 0.2            # one period on the time scale of 02.02, the periods timed at once, and the timing uncertainty as a part of one period
DT = REL * T1
T_S = 1.0; DT_S = REL * T_S          # the same in seconds (the teacher's example, second check): a period of 1,0 s, timed to within 0,2 s
PARANNUS_FRAME = (112, 60)


def p_parannus(f):                   # 02.02: the same timing uncertainty beside one period and beside ten, on one time scale
    x0, ya = 28, 45
    vel(f, x0, ya, 110, ya, INK, 1.4); t(f, 101, ya + 7, "t", INK, "end", 12); f.line(x0, 6, x0, ya, INK, 1.4, cap="round")
    for y, k, name in ((15, 1, "T"), (34, N, rf"{N}T")):
        xe = x0 + k * T1
        f.rect(x0, y - 4, k * T1, 8, COLD_LIGHT, INK, 1.3)
        f.rect(xe - DT, y - 4, 2 * DT, 8, HEAT)          # the timing uncertainty: a block 2 Δt wide round the bar's end, the same in both rows
        t(f, x0 - 4, y, name, INK, "end", 12)
    t(f, x0 + T1 + DT + 3, 15, r"\pm\Delta t", INK, "start", 12); t(f, x0 + N * T1 + DT, 23.5, r"\pm\Delta t", INK, "end", 12)


SUHT_FRAME = (104, 60)
def p_suhteellinen(f):               # 02.04: the two relative uncertainties of 02.02 as percent bars from one zero, on one scale; each row is named by the time measured
    x0, unit = 40, 1.4               # the picture's width of one per cent, the same for both bars
    f.line(x0, 8, x0, 52, INK, 1.4, cap="round")
    for y, k in ((20, 1), (40, N)):
        pct = 100 * DT_S / (k * T_S); w = pct * unit
        f.rect(x0, y - 5, w, 10, HEAT_LIGHT, HEAT, 1.4)
        t(f, x0 - 4, y, rf"{figlib.fi(k * T_S, 1)}\,\text{{s}}", INK, "end"); t(f, x0 + w + 3.5, y, rf"{figlib.fi(round(pct, 6))}\,\%", INK, "start")


def p_kulmakerroin(f): kulmakerroin(f, PIT, "T^2", rf"\Delta {PIT}", r"\Delta(T^2)", FIT_WIDE[0])       # 02.05 (shared with 01.06)
def p_vakiotermi(f): vakiotermi(f, PIT, "T^2", FIT_WIDE[0])                                             # 02.06 (shared with 01.07)
def p_satunnais(f): hajonta(f, PIT, "T^2", FIT_WIDE[0])                                                 # 02.07: the same line and points


def p_tulkinta(f):                   # the result with its uncertainty on the g axis, and the table value inside the interval
    y = 42; xm, e, ref = 42, 17, 51
    vel(f, 6, y, 88, y, INK, 1.4); t(f, 79, y - 11, "g", INK, "end", 12)
    f.line(ref, 15, ref, y, INK, 1.3, "3 2"); t(f, ref, 8.5, r"9{,}81\,\text{m/s}^2", INK, "middle", 12)
    f.line(xm - e, 30, xm + e, 30, HEAT, 1.8)
    for x in (xm - e, xm + e): f.line(x, 25.5, x, 34.5, HEAT, 1.8)
    f.circle(xm, 30, 3, HEAT, INK, 1.2); t(f, xm, 51.5, r"g \pm \Delta g", INK, "middle", 12)


def p_systemaattinen(f):             # 02.08: two parallel dimensions from the pivot: to the bob's middle and to its surface
    px, L, r = 36, 36, 8
    _katto(f, 20, 52); bx, by = _heiluri(f, px, L, 0, r); f.circle(bx, by, 1.2, INK)
    f.line(16, by, px, by, MUTED, 1, "2 2"); dim_v(f, 16, CEIL, by, PIT, -1)
    f.line(px, by - r, 55, by - r, MUTED, 1, "2 2"); dim_v(f, 55, CEIL, by - r, rf"{PIT} - r")


MAINS = [
    {"title": ["KOKEEN", "SUUNNITTELU"], "branches": [
        {"label": [r"\text{alkaa kysymyksestä (mikä on }g\text{?)}", T("ja mallista, jonka antaa")], "boxes": [
            {"k": "concept", "n": "matemaattisen heilurin jaksonaika", "f": [rf"T = 2\pi\sqrt{{\frac{{{PIT}}}{{g}}}}", rf"T^2 = \frac{{4\pi^2}}{{g}}\,{PIT}"],
             "c": [T("pieni heilahduskulma; mallin mukaan"), rf"({PIT}, T^2)\text{{-kuvaaja on suora origon kautta}}"],
             "see": "fy9-aallot", "pic": p_malli}]},
        {"label": [T("vaatii, että nimetään")], "boxes": [
            {"k": "concept", "n": "muutettava suure", "c": [rf"\text{{heilurin pituus }}{PIT}\text{{:}}", T("monta arvoa laajalta väliltä")], "pic": p_muutettava},
            {"k": "concept", "n": "mitattava suure", "c": [r"\text{jaksonaika }T\text{ on yhden edestakaisen}", T("heilahduksen kesto")], "pic": p_mitattava},
            {"k": "concept", "n": "vakioitavat suureet", "c": [r"\text{heilahduskulma }\theta\text{ ja punnus }m\text{ samoina:}", T("vain yksi suure muuttuu kerrallaan")],
             "pic": p_vakioitavat}]},
    ]},
    {"title": ["MITTAAMINEN JA", "TULOSTEN KÄSITTELY"], "branches": [
        {"label": [T("alkaa toistoista,"), T("joista saadaan")], "boxes": [
            {"k": "concept", "n": "keskiarvo", "f": r"\bar{T} = \frac{T_1 + T_2 + T_3}{3}", "c": [T("sama pituus, kolme ajanottoa")], "pic": p_keskiarvo},
            {"k": "concept", "n": "mittaustulos", "f": r"\bar{T} \pm \Delta T", "c": [r"\Delta T\text{: esimerkiksi vaihteluvälin puolikas}"],
             "see": "fy9-mittaaminen", "arrow": True, "pic": p_tulos}]},
        {"label": [T("jatkuu sovituksella,"), T("josta luetaan")], "boxes": [
            {"k": "concept", "n": "kulmakerroin", "f": rf"k = \frac{{\Delta(T^2)}}{{\Delta {PIT}}}", "c": [T("suoran kahdesta toisistaan kaukana"), T("olevasta pisteestä, ei mittauspisteistä")],
             "pic": p_kulmakerroin, "frame": FIT_WIDE},
            {"k": "concept", "n": "vakiotermi", "f": rf"T^2 = k\,{PIT} + b",
             "c": [r"b\text{: }T^2\text{-akselin leikkauskohta; mallissa }b = 0", r"b \neq 0\text{ ei yksin todista mittausvirhettä}"],
             "pic": p_vakiotermi, "frame": FIT_WIDE}]},
        {"label": [T("päättyy, kun kulmakertoimelle"), T("annetaan")], "boxes": [
            {"k": "concept", "n": "fysikaalinen tulkinta", "f": [r"k = \frac{4\pi^2}{g}", r"g = \frac{4\pi^2}{k}"],
             "c": [r"\text{vertailuarvo }9{,}81\,\text{m/s}^2\text{ on mittaustuloksen}", r"\text{epävarmuusvälillä }g \pm \Delta g"],
             "see": "fy9-mittaaminen", "pic": p_tulkinta}]},
    ]},
    {"title": ["TULOSTEN", "LUOTETTAVUUDEN", "ARVIOINTI"], "branches": [
        {"label": [T("päättelee hajonnasta,"), T("kuinka suuri on")], "boxes": [
            {"k": "concept", "n": "satunnaisvirhe", "c": [T("pisteet suoran molemmin puolin;"), T("toistot ja sovitus pienentävät vaikutusta")],
             "pic": p_satunnais, "frame": FIT_WIDE}]},
        {"label": [T("kysyy, vääristääkö"), T("kaikkia tuloksia")], "boxes": [
            {"k": "concept", "n": "systemaattinen virhe", "c": [rf"\text{{jos jokainen }}{PIT}\text{{ on säteen }}r\text{{ verran lyhyt,}}", r"\text{suora siirtyy (}b = kr\text{), mutta }k\text{ säilyy}"],
             "pic": p_systemaattinen}]},
        {"label": [T("laskee, kuinka suuri on")], "boxes": [
            {"k": "concept", "n": "suhteellinen epävarmuus", "f": r"\varepsilon = \frac{\Delta x}{|\bar{x}|}",
             "c": [r"\text{sama ajanoton epävarmuus }{\pm}0{,}2\,\text{s:}", r"\text{ajasta }1{,}0\,\text{s se on }20\,\%\text{, ajasta }10{,}0\,\text{s }2\,\%"],
             "pic": p_suhteellinen, "frame": SUHT_FRAME}]},
        {"label": [T("päättyy perusteltuun"), T("ehdotukseen:")], "boxes": [
            {"k": "concept", "n": "mittausmenetelmän parantaminen", "f": r"T = \frac{t_{10}}{10}",
             "c": [T("kohdistuu suurimpaan virhelähteeseen:"), r"\text{sama }\Delta t\text{ jakautuu kymmenelle jaksolle}"], "pic": p_parannus, "frame": PARANNUS_FRAME}]},
    ]},
]

_HEILURI = "Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä."
POIKKEAMAT = {
    rf"T = 2\pi\sqrt{{\frac{{{PIT}}}{{g}}}}": _HEILURI + " MAFY: matemaattisen heilurin jaksonaika, jaksossa fy9-aallot.",
    rf"T^2 = \frac{{4\pi^2}}{{g}}\,{PIT}": _HEILURI + " Edellinen neliöitynä: linearisoitu malli.",
    r"\bar{T} = \frac{T_1 + T_2 + T_3}{3}": _HEILURI + " Jakson kaava (MAFY: keskiarvo) kolmelle ajanotolle.",
    r"\bar{T} \pm \Delta T": _HEILURI + " Jakson merkintä x̄ ± Δx jaksonajalle (kuvaohje 02.03).",
    rf"k = \frac{{\Delta(T^2)}}{{\Delta {PIT}}}": _HEILURI + " Jakson kaava k = Δy/Δx akseleilla l ja T² (kuvaohje 02.05).",
    r"k = \frac{4\pi^2}{g}": _HEILURI + " Linearisoidun mallin kulmakerroin.",
    rf"T^2 = k\,{PIT} + b": _HEILURI + " Jakson sovitussuora y = kx + b akseleilla l ja T² (kuvaohje 02.06: nimeä vakiotermi b:ksi).",
    r"g = \frac{4\pi^2}{k}": _HEILURI + " Kulmakertoimesta ratkaistu putoamiskiihtyvyys.",
    r"\varepsilon = \frac{\Delta x}{|\bar{x}|}": "Opettaja 2026-12-15: merkintä yhtenäiseksi kartan 1 kanssa; kuvaohje 01.03 käyttää itseisarvoa. Jaksossa ilman itseisarvoa.",
    r"T = \frac{t_{10}}{10}": _HEILURI + " Jaksossa fy9-mittaaminen muodossa T = t₁₀/10; tässä jaksossa sanoin (aika mitataan kymmenestä heilahduksesta).",
}

ARIA = ("Käsitekartta kokeellisesta työstä, esimerkkinä putoamiskiihtyvyyden määrittäminen heilurilla: kokeen suunnittelussa "
        "valitaan malli ja nimetään muutettava, mitattava ja vakioitavat suureet, mittaustulokset käsitellään keskiarvoksi, "
        "sovitteeksi ja putoamiskiihtyvyydeksi, ja lopuksi arvioidaan virheet ja parannetaan menetelmää.")
