"""Concept map of the unit fy9-moderni, Kvantti-ilmiöt, ydin ja säteily (draft, work queue 95.0).
`python3 render.py fy9-moderni` draws and checks it."""
from kasitekartta import *


def wave(f, x0, x1, y, amp=4, period=12, col=COLD, w=2.2):
    """A sine wave from x0 to x1 about the line y."""
    pts = [(x0 + (x1 - x0) * i / 60, y - amp * math.sin(2 * math.pi * (x1 - x0) * i / 60 / period)) for i in range(61)]
    curve(f, pts, col, w)


def p_valosahko(f):                  # light hits a metal plate and an electron leaves it
    f.rect(6, 46, 80, 8, ALUMINIUM, INK, 1.6, 1)
    group(f, 8, 6, 40); wave(f, 0, 36, 0, 3.5, 12); f.path("M44,0 l-9,-4.5 l0,9 z", COLD); end(f)
    t(f, 40, 13, "hf", COLD, "start")
    ball(f, 66, 38, 4, COLD_LIGHT); f.line(64, 38, 68, 38, INK, 1.5)
    vel(f, 66, 31, 66, 10); t(f, 72, 20, r"E_\text{k}", VELOCITY, "start")
def p_kvanttihyppy(f):               # two energy levels and a photon leaving in a downward transition
    for y, lab in ((12, r"E_\text{y}"), (50, r"E_\text{a}")):
        f.line(30, y, 86, y, INK, 2.2, cap="round"); t(f, 27, y, lab, INK, "end")
    f.arrow(42, 15, 42, 47, MUTED, 1.5, 6.5)
    f.path("M64,15 Q71,23 64,31 Q57,39 64,47", "none", HEAT, 1.9); f.path("M64,47 l-4,-8 l8,0 z", HEAT)
    t(f, 72, 31, "hf", HEAT, "start")
def p_aktiivisuus(f):                # many nuclei, radiation leaves them: how many decays per second
    for x, y in ((12, 17), (22, 11), (30, 19), (16, 26), (26, 29), (34, 9), (36, 28), (20, 37), (31, 39)):
        f.circle(x, y, 4, COLD_LIGHT, VELOCITY, 1.5)
    f.arrow(46, 24, 80, 8, HEAT, 1.5, 6.5); f.arrow(46, 38, 80, 54, HEAT, 1.5, 6.5)
    t(f, 24, 49, "N", INK); t(f, 74, 31, "A", HEAT)
def p_hajoamisvakio(f):              # N(t) falls to half in the half-life
    x0, y0 = 12, 40
    vel(f, x0, y0, 88, y0, INK); vel(f, x0, y0, x0, 5, INK)
    t(f, 86, y0 - 10, "t", INK, "end", 12); t(f, x0 + 7, 8, "N", INK, "start", 12)
    pts = [(x0 + 72 * i / 40, y0 - 26 * math.exp(-0.0289 * 72 * i / 40)) for i in range(41)]
    curve(f, [(x0 + 4, 10)] + pts[1:] if False else pts, COLD, 1.9)
    xh = x0 + 24; yh = y0 - 13
    f.line(x0, yh, xh, yh, MUTED, 1.2, "3 3"); f.line(xh, yh, xh, y0, MUTED, 1.2, "3 3")
    f.line(x0, 46, xh, 46, INK, 1.2); f.line(x0, 43, x0, 49, INK, 1.2); f.line(xh, 43, xh, 49, INK, 1.2)
    t(f, xh + 4, 47, r"T_{1/2}", INK, "start", 12)
def p_massaero(f):                   # a nucleus splits: the products weigh less by Δm and the energy E is released
    nucleus(f, 15, 30, 3.2)
    vel(f, 28, 30, 42, 30, INK); t(f, 35, 41, r"\Delta m", INK, "middle", 12)
    nucleus(f, 54, 18, 2.1); nucleus(f, 54, 42, 2.1)
    f.arrow(62, 30, 77, 30, HEAT, 1.8, 6.5); t(f, 84, 30, "E", HEAT, "middle", 13)


def p_ekviv(f):                      # alpha, beta and gamma radiation reach a person: the same dose harms differently
    person(f, 80, 56, 34)
    f.arrow(22, 10, 62, 10, HEAT, 4, 8); t(f, 12, 10, r"\alpha", HEAT, "middle", 12)
    f.arrow(22, 30, 66, 30, VELOCITY, 1.8, 6.5); t(f, 12, 29, r"\beta", VELOCITY, "middle", 12)
    wave(f, 22, 62, 49, 3.5, 10, COLD, 1.6); f.path("M68,49 l-7,-3.5 l0,7 z", COLD); t(f, 12, 49, r"\gamma", COLD, "middle", 12)


def p_heikeneminen(f):               # a wide beam in, a weaker one out of a layer of thickness x
    f.rect(34, 4, 24, 32, GREY, INK, 1.6, 2)
    f.arrow(6, 20, 33, 20, COLD, 6, 10); f.arrow(59, 20, 86, 20, COLD, 1.5, 6.5)
    t(f, 18, 10, r"I_0", COLD); t(f, 74, 12, "I", COLD); dim_h(f, 34, 58, 42, "x", dy=7)
def p_pistemainen(f):                # a point source radiates in all directions; spheres of radius r and 2r
    f.circle(10, 30, 4, HEAT, INK, 1.5)
    for ang in (-20, 0, 20):
        a = math.radians(ang); f.line(10 + 6 * math.cos(a), 30 + 6 * math.sin(a), 10 + 68 * math.cos(a), 30 + 68 * math.sin(a), HEAT, 1.5)
    for r in (30, 60):
        a = math.radians(24)
        f.path(f"M{n(10 + r * math.cos(-a))},{n(30 - r * math.sin(a))} A{r},{r} 0 0 1 {n(10 + r * math.cos(a))},{n(30 + r * math.sin(a))}", "none", INK, 1.6)
    t(f, 25, 16, r"r_1"); t(f, 50, 51, r"r_2")


MAINS = [
    {"title": ["FOTONIN", "ENERGIA"], "f": r"E = hf = \frac{hc}{\lambda}", "branches": [
        {"label": [T("irrottaa metallista"), r"\text{elektronin, kun }hf \geq W"], "boxes": [
            {"k": "concept", "n": "valosähköinen ilmiö", "f": r"hf = W + E_\text{k,max}", "pic": p_valosahko}]},
        {"label": [T("siirtää atomin"), T("energiatilalta toiselle")], "boxes": [
            {"k": "concept", "n": "kvanttihyppy", "f": r"hf = E_\text{y} - E_\text{a}", "pic": p_kvanttihyppy}]},
    ]},
    {"title": ["YTIMEN", "HAJOAMINEN"], "f": r"N = N_0 e^{-\lambda t}", "branches": [
        {"label": [T("aktiivisuus riippuu"), T("ytimien määrästä")], "boxes": [
            {"k": "concept", "n": "aktiivisuus", "f": r"A = \lambda N", "pic": p_aktiivisuus}]},
        {"label": [T("nopeus riippuu"), T("puoliintumisajasta")], "boxes": [
            {"k": "concept", "n": "hajoamisvakio", "f": r"\lambda = \frac{\ln 2}{T_{1/2}}", "pic": p_hajoamisvakio}]},
        {"label": [T("vapauttaa energiaa,"), T("koska massa pienenee")], "boxes": [
            {"k": "concept", "n": "ydinreaktiossa vapautuva energia", "f": r"E = \Delta m c^2", "pic": p_massaero}]},
    ]},
    {"title": ["SÄTEILY"], "f": r"D = \frac{E}{m}", "branches": [
        {"label": [T("annos painotetaan"), T("säteilylajin mukaan")], "boxes": [
            {"k": "concept", "n": "ekvivalenttiannos", "f": r"H = w_\text{R} D", "pic": p_ekviv}]},
        {"label": [T("heikkenee aineessa,"), r"\text{jonka paksuus on }x"], "boxes": [
            {"k": "law", "n": "heikennyslaki", "f": r"I = I_0 e^{-\mu x}", "pic": p_heikeneminen}]},
        {"label": [T("annosnopeus muuttuu,"), T("kun etäisyys muuttuu")], "boxes": [
            {"k": "concept", "n": "pistemäinen lähde", "f": r"\frac{\dot{H}_2}{\dot{H}_1} = \frac{r_1^2}{r_2^2}", "pic": p_pistemainen}]},
    ]},
]
