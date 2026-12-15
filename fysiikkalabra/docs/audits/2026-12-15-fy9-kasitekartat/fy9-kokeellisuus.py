"""Concept map of the unit fy9-kokeellisuus, Kokeellinen työ ja sen arviointi (draft, work queue 95.0).
`python3 render.py fy9-kokeellisuus` draws and checks it."""
from kasitekartta import *

def numline(f, y=50): vel(f, 6, y, 87, y, INK)
def dots(f, xs, y=40, col=COLD):
    for x in xs: f.circle(x, y, 3.5, col, INK, 1.5)
def pts(f, ps):
    for x, y in ps: f.circle(x, y, 3, WHITE, INK, 1.8)

def p_keskiarvo(f):                  # results on a number line, the mean dashed
    numline(f, 50); dots(f, (20, 32, 38, 46, 56, 70), 40)
    xm = 43.7; f.line(xm, 16, xm, 54, HEAT, 2, "4 3"); t(f, xm, 9, r"\bar{x}", HEAT)
def p_virhearvio(f):                 # smallest and largest result span 2 delta x
    numline(f, 50); dots(f, (20, 32, 38, 46, 56, 72), 40)
    for x in (20, 72): f.line(x, 22, x, 35, MUTED, 1.5, "3 3")
    f.line(20, 20, 72, 20, INK, 1.5)
    for x in (20, 72): f.line(x, 15, x, 25, INK, 1.5)
    t(f, 46, 9, r"2\Delta x")
def p_tulos(f):                      # mean with its error interval
    numline(f, 50); f.line(24, 34, 68, 34, HEAT, 2.5)
    for x in (24, 68): f.line(x, 28, x, 40, HEAT, 2.5)
    f.circle(46, 34, 4.5, HEAT, INK, 1.5); t(f, 46, 17, r"\bar{x} \pm \Delta x", INK, "middle", 12)
def p_suhteellinen(f):               # a long bar for the mean, a short piece for the error
    f.rect(8, 32, 74, 15, COLD_LIGHT, INK, 2, 2); t(f, 36, 39.5, r"\bar{x}")
    f.line(62, 20, 82, 20, HEAT, 2.5)
    for x in (62, 82): f.line(x, 15, x, 25, HEAT, 2.5)
    t(f, 72, 9, r"\Delta x", HEAT)
def p_kulmakerroin(f):               # slope triangle between two far points
    vel(f, 12, 56, 88, 56, INK); vel(f, 12, 56, 12, 5, INK); t(f, 18, 11, "y", INK, "start", 12)
    f.line(12, 56, 82, 14, COLD, 2.2)
    f.line(26, 47.6, 62, 47.6, INK, 1.5, "4 3"); f.line(62, 47.6, 62, 26, INK, 1.5, "4 3")
    pts(f, ((26, 47.6), (62, 26)))
    t(f, 53, 40.5, r"\Delta x"); t(f, 67, 37, r"\Delta y", INK, "start")
def p_leikkauskohta(f):              # the line cuts the vertical axis at b
    axes(f, "x", "y"); f.line(12, 38, 84, 12, COLD, 2.2)
    f.circle(12, 38, 3.5, HEAT, INK, 1.5); t(f, 22, 44, "b", HEAT, "start")
def p_satunnainen(f):                # points scatter on both sides of the line
    axes(f, "x", "y"); f.line(12, 50, 84, 12, COLD, 2.2)
    pts(f, ((24, 40), (36, 36), (48, 35), (60, 24), (72, 22)))
def p_systemaattinen(f):             # all results shifted the same way from the true value
    numline(f, 52); dots(f, (52, 58, 64, 72, 78), 42)
    f.line(24, 20, 24, 56, INK, 2, "4 3"); t(f, 24, 10, r"x_0")
    vel(f, 27, 31, 50, 31, HEAT)

MAINS = [
    {"title": ["MITTAUSTULOS"], "branches": [
        {"label": [T("paras arvio on")], "boxes": [
            {"k": "concept", "n": "keskiarvo", "f": r"\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}", "pic": p_keskiarvo}]},
        {"label": [T("vaihtelua mittaa")], "boxes": [
            {"k": "concept", "n": "virhearvio", "f": r"\Delta x = \frac{x_\text{max} - x_\text{min}}{2}", "pic": p_virhearvio}]},
        {"label": [T("ilmoitetaan muodossa")], "boxes": [
            {"k": "concept", "n": "mittaustulos", "f": r"\bar{x} \pm \Delta x", "pic": p_tulos}]},
        {"label": [T("kertoo, onko virhe"), T("tuloksen kokoon nähden"), T("pieni")], "boxes": [
            {"k": "concept", "n": "suhteellinen epävarmuus", "f": r"\varepsilon = \frac{\Delta x}{\bar{x}}", "pic": p_suhteellinen}]},
    ]},
    {"title": ["SOVITETTU", "SUORA"], "f": r"y = kx + b", "branches": [
        {"label": [T("luetaan kahdesta"), T("kaukaisesta pisteestä")], "boxes": [
            {"k": "concept", "n": "kulmakerroin", "f": r"k = \frac{\Delta y}{\Delta x}", "pic": p_kulmakerroin}]},
        {"label": [T("on suoran ja"), T("pystyakselin")], "boxes": [
            {"k": "concept", "n": "leikkauskohta", "f": r"b", "pic": p_leikkauskohta}]},
    ]},
    {"title": ["VIRHEEN", "LAJIT"], "branches": [
        {"label": [T("näkyy tulosten"), T("hajontana")], "boxes": [
            {"k": "concept", "n": "satunnaisvirhe", "pic": p_satunnainen}]},
        {"label": [T("siirtää kaikkia"), T("tuloksia samaan suuntaan")], "boxes": [
            {"k": "concept", "n": "systemaattinen virhe", "f": r"b \neq 0", "pic": p_systemaattinen}]},
    ]},
]
