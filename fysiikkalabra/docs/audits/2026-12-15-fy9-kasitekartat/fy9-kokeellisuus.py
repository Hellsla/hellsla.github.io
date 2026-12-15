"""Concept map of the unit fy9-kokeellisuus, Kokeellinen työ ja sen arviointi (draft, work queue 95.0).
`python3 render.py fy9-kokeellisuus` draws and checks it."""
from kasitekartta import *

def numline(f, y=50): vel(f, 6, y, 87, y, INK)
def dots(f, xs, y=40, col=COLD):
    for x in xs: f.circle(x, y, 3.5, col, INK, 1.5)
def pts(f, ps):
    for x, y in ps: f.circle(x, y, 3, WHITE, INK, 1.5)

def p_keskiarvo(f):                  # repeated results on a scale and their mean
    _asteikko(f); _tulokset(f)
    f.line(42, 16, 42, 48, HEAT, 1.8, "4 2.5"); t(f, 42, 8, r"\bar{x}", HEAT)


def p_virhearvio(f):                 # the smallest and the largest result: the error estimate is half of their distance
    _asteikko(f, 40); _tulokset(f, y=33)
    for x in (24, 62): f.line(x, 14, x, 29, MUTED, 1.1, "3 2.5")
    f.line(24, 18, 62, 18, INK, 1.2); f.line(43, 15, 43, 21, INK, 1.2)
    for x in (24, 62): f.line(x, 15, x, 21, INK, 1.2)
    t(f, 33.5, 9, r"\Delta x", INK, "middle", 12); t(f, 52.5, 9, r"\Delta x", INK, "middle", 12)
    t(f, 24, 51, r"x_\text{min}", INK, "middle", 12); t(f, 62, 51, r"x_\text{max}", INK, "middle", 12)


def p_tulos(f):                      # the mean with its error interval on the scale
    _asteikko(f); f.line(24, 34, 60, 34, HEAT, 1.8)
    for x in (24, 60): f.line(x, 29, x, 39, HEAT, 1.8)
    f.circle(42, 34, 4, HEAT, INK, 1.2); t(f, 42, 16, r"\bar{x} \pm \Delta x", INK, "middle", 12)


def p_suhteellinen(f):               # a long bar for the mean, a short piece for the error
    f.rect(8, 32, 74, 15, COLD_LIGHT, INK, 1.6, 2); t(f, 36, 39.5, r"\bar{x}")
    f.line(62, 20, 82, 20, HEAT, 1.9)
    for x in (62, 82): f.line(x, 15, x, 25, HEAT, 1.9)
    t(f, 72, 9, r"\Delta x", HEAT)
def p_kulmakerroin(f):               # slope triangle between two far points
    vel(f, 12, 56, 88, 56, INK); vel(f, 12, 56, 12, 5, INK); t(f, 18, 11, "y", INK, "start", 12)
    f.line(12, 46, 84, 10, COLD, 1.8)
    f.line(28, 38, 66, 38, INK, 1.5, "4 3"); f.line(66, 38, 66, 19, INK, 1.5, "4 3")
    pts(f, ((28, 38), (66, 19)))
    t(f, 47, 46, r"\Delta x"); t(f, 70, 29, r"\Delta y", INK, "start")
def p_leikkauskohta(f):              # the line cuts the vertical axis at b
    axes(f, "x", "y"); f.line(12, 38, 84, 12, COLD, 1.8)
    f.circle(12, 38, 3.5, HEAT, INK, 1.5); t(f, 22, 44, "b", HEAT, "start")
def p_satunnainen(f):                # points scatter on both sides of the line
    axes(f, "x", "y"); f.line(12, 50, 84, 12, COLD, 1.8)
    pts(f, ((24, 40), (36, 36), (48, 35), (60, 24), (72, 22)))
def p_systemaattinen(f):             # all results shifted the same way from the true value
    _asteikko(f); _tulokset(f, (52, 58, 63, 70, 76))
    f.line(22, 18, 22, 48, INK, 1.4, "4 2.5"); t(f, 22, 9, r"x_0")
    vel(f, 25, 28, 48, 28, HEAT)


def _asteikko(f, y=44):              # a measuring scale: the line of the results
    f.line(6, y, 86, y, INK, 1.6, cap="round")
    for x in range(10, 86, 8): f.line(x, y, x, y + 3.5, INK, 1)


def _tulokset(f, xs=(24, 34, 40, 50, 62), y=37):
    for x in xs: f.circle(x, y, 3.2, COLD, INK, 1.2)


MAINS = [
    {"title": ["MITTAUSTULOS"], "branches": [
        {"label": [T("paras arvio on")], "boxes": [
            {"k": "concept", "n": "keskiarvo", "f": r"\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}", "pic": p_keskiarvo}]},
        {"label": [T("vaihtelua mittaa")], "boxes": [
            {"k": "concept", "n": "virhearvio", "f": r"\Delta x = \frac{x_\text{max} - x_\text{min}}{2}", "pic": p_virhearvio}]},
        {"label": [T("ilmoitetaan muodossa")], "boxes": [
            {"k": "concept", "n": "mittaustulos", "f": r"\bar{x} \pm \Delta x", "pic": p_tulos}]},
        {"label": [T("kertoo, onko virhe pieni"), T("tuloksen kokoon nähden")], "boxes": [
            {"k": "concept", "n": "suhteellinen epävarmuus", "f": r"\varepsilon = \frac{\Delta x}{\bar{x}}", "pic": p_suhteellinen}]},
    ]},
    {"title": ["SOVITETTU", "SUORA"], "f": r"y = kx + b", "branches": [
        {"label": [T("jyrkkyys luetaan kahdesta"), T("kaukaisesta pisteestä")], "boxes": [
            {"k": "concept", "n": "kulmakerroin", "f": r"k = \frac{\Delta y}{\Delta x}", "pic": p_kulmakerroin}]},
        {"label": [T("leikkaa pystyakselin"), T("kohdassa")], "boxes": [
            {"k": "concept", "n": "leikkauskohta", "f": r"b", "pic": p_leikkauskohta}]},
    ]},
    {"title": ["VIRHEEN", "LAJIT"], "branches": [
        {"label": [T("näkyy tulosten"), T("hajontana")], "boxes": [
            {"k": "concept", "n": "satunnaisvirhe", "pic": p_satunnainen}]},
        {"label": [T("siirtää kaikkia"), T("tuloksia samaan suuntaan")], "boxes": [
            {"k": "concept", "n": "systemaattinen virhe", "f": r"b \neq 0", "pic": p_systemaattinen}]},
    ]},
]
