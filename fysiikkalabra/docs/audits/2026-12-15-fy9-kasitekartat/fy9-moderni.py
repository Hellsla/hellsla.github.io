"""Concept map of the unit fy9-moderni, Kvantti-ilmiöt, ydin ja säteily (draft, work queue 95.0).
`python3 render.py fy9-moderni` draws and checks it."""
from kasitekartta import *


def wave(f, x0, x1, y, amp=4, period=12, col=COLD, w=2.2):
    """A sine wave from x0 to x1 about the line y."""
    pts = [(x0 + (x1 - x0) * i / 60, y - amp * math.sin(2 * math.pi * (x1 - x0) * i / 60 / period)) for i in range(61)]
    curve(f, pts, col, w)


def p_valosahko(f):                  # light hits a metal plate and an electron leaves it
    f.rect(6, 46, 80, 8, ALUMINIUM, INK, 2, 1)
    group(f, 8, 6, 40); wave(f, 0, 38, 0, 3.5, 12); end(f)
    f.path("M43,41 l-9,-2 l5,-7 z", COLD)
    t(f, 40, 13, "hf", COLD, "start")
    ball(f, 66, 38, 4, COLD_LIGHT); f.line(64, 38, 68, 38, INK, 1.5)
    vel(f, 66, 31, 66, 10); t(f, 72, 20, r"E_\text{k}", VELOCITY, "start")
def p_kvanttihyppy(f):               # two energy levels and a photon leaving in a downward transition
    for y, lab in ((12, r"E_\text{y}"), (50, r"E_\text{a}")):
        f.line(30, y, 86, y, INK, 3, cap="round"); t(f, 27, y, lab, INK, "end")
    f.arrow(42, 15, 42, 47, MUTED, 2.5, 8)
    f.path("M64,15 Q71,23 64,31 Q57,39 64,47", "none", HEAT, 2.5); f.path("M64,47 l-4,-8 l8,0 z", HEAT)
    t(f, 72, 31, "hf", HEAT, "start")
def p_aktiivisuus(f):                # many nuclei, radiation leaves them: how many decays per second
    for x, y in ((12, 22), (22, 16), (30, 24), (16, 31), (26, 34), (34, 14), (36, 33), (20, 42), (31, 44)):
        f.circle(x, y, 4, COLD_LIGHT, VELOCITY, 1.5)
    f.arrow(46, 24, 80, 8, HEAT, 2.5, 8); f.arrow(46, 38, 80, 54, HEAT, 2.5, 8)
    t(f, 24, 53, "N", INK); t(f, 74, 31, "A", HEAT)
def p_hajoamisvakio(f):              # N(t) falls to half in the half-life
    x0, y0 = 12, 44
    vel(f, x0, y0, 88, y0, INK); vel(f, x0, y0, x0, 5, INK)
    t(f, 86, y0 - 10, "t", INK, "end", 12); t(f, x0 + 6, 11, "N", INK, "start", 12)
    pts = [(x0 + 72 * i / 40, y0 - 34 * math.exp(-0.0289 * 72 * i / 40)) for i in range(41)]
    curve(f, [(x0 + 4, 10)] + pts[1:] if False else pts, COLD, 2.5)
    xh = x0 + 24; yh = y0 - 17
    f.line(x0, yh, xh, yh, MUTED, 1.2, "3 3"); f.line(xh, yh, xh, y0, MUTED, 1.2, "3 3")
    dim_h(f, x0, xh, 51, r"T_{1/2}", dy=7)
def p_massaero(f):                   # the starting masses outweigh the products: the difference is Δm
    f.line(8, 44, 60, 44, INK, 2, cap="round")
    f.rect(10, 12, 18, 32, COLD_LIGHT, INK, 2, 1); f.rect(40, 24, 18, 20, SAND_LIGHT, INK, 2, 1)
    f.line(28, 12, 66, 12, MUTED, 1.2, "3 3"); f.line(58, 24, 66, 24, MUTED, 1.2, "3 3")
    dim_v(f, 63, 12, 24, r"\Delta m", 1)
    f.arrow(14, 52, 54, 52, MUTED, 2, 7) if False else None
def p_energia(f):                    # a nucleus splits and energy leaves
    f.circle(18, 30, 11, COLD_LIGHT, INK, 2)
    f.arrow(34, 30, 46, 30, MUTED, 2.5, 7)
    f.circle(58, 21, 6, COLD_LIGHT, INK, 2); f.circle(58, 39, 6, COLD_LIGHT, INK, 2)
    wave(f, 68, 88, 30, 3.5, 9, HEAT, 2.2); t(f, 78, 14, "E", HEAT)
def p_ekviv(f):                      # alpha, beta and gamma radiation, weighted differently
    f.arrow(26, 12, 46, 12, HEAT, 5, 8); t(f, 14, 12, r"\alpha", HEAT)
    f.arrow(26, 30, 66, 30, VELOCITY, 3, 8); t(f, 14, 30, r"\beta", VELOCITY)
    wave(f, 26, 80, 48, 4, 14, COLD, 2.2); f.path("M84,48 l-8,-4 l0,8 z", COLD); t(f, 14, 48, r"\gamma", COLD)
def p_heikeneminen(f):               # a wide beam in, a weaker one out of a layer of thickness x
    f.rect(34, 4, 24, 38, GREY, INK, 2, 2)
    f.arrow(6, 23, 33, 23, COLD, 6, 10); f.arrow(59, 23, 86, 23, COLD, 2.5, 8)
    t(f, 18, 10, r"I_0", COLD); t(f, 74, 12, "I", COLD); dim_h(f, 34, 58, 48, "x", dy=7)
def p_pistemainen(f):                # a point source radiates in all directions; spheres of radius r and 2r
    f.circle(10, 30, 4, HEAT, INK, 1.5)
    for ang in (-20, 0, 20):
        a = math.radians(ang); f.line(10 + 6 * math.cos(a), 30 + 6 * math.sin(a), 10 + 68 * math.cos(a), 30 + 68 * math.sin(a), HEAT, 1.5)
    for r in (30, 60):
        a = math.radians(24)
        f.path(f"M{n(10 + r * math.cos(-a))},{n(30 - r * math.sin(a))} A{r},{r} 0 0 1 {n(10 + r * math.cos(a))},{n(30 + r * math.sin(a))}", "none", INK, 2)
    dim_h(f, 10, 40, 14, "r", dy=-8) if False else None
    t(f, 25, 17, "r"); t(f, 50, 50, "2r")


MAINS = [
    {"title": ["FOTONIN", "ENERGIA"], "f": r"E = hf = \frac{hc}{\lambda}", "branches": [
        {"label": [T("irrottaa metallista"), r"\text{elektronin, kun }hf \geq W"], "boxes": [
            {"k": "law", "n": "valosähköinen ilmiö", "f": r"hf = W + E_\text{k,max}", "pic": p_valosahko}]},
        {"label": [T("siirtää atomin"), T("energiatilalta toiselle")], "boxes": [
            {"k": "law", "n": "kvanttihyppy", "f": r"hf = E_\text{y} - E_\text{a}", "pic": p_kvanttihyppy}]},
    ]},
    {"title": ["HAJOAMINEN"], "f": r"N = N_0 e^{-\lambda t}", "branches": [
        {"label": [T("aktiivisuus riippuu"), T("ytimien määrästä")], "boxes": [
            {"k": "concept", "n": "aktiivisuus", "f": r"A = \lambda N", "pic": p_aktiivisuus}]},
        {"label": [T("nopeus riippuu"), T("puoliintumisajasta")], "boxes": [
            {"k": "concept", "n": "hajoamisvakio", "f": r"\lambda = \frac{\ln 2}{T_{1/2}}", "pic": p_hajoamisvakio}]},
        {"label": [T("ydinreaktiossa massa"), T("pienenee")], "boxes": [
            {"k": "concept", "n": "massaero", "f": r"\Delta m = m_\text{lähtöaineet} - m_\text{tuotteet}", "pic": p_massaero},
            {"k": "law", "n": "vapautuva energia", "f": r"E = \Delta m c^2", "arrow": True, "pic": p_energia}]},
    ]},
    {"title": ["SÄTEILY"], "f": r"D = \frac{E}{m}", "branches": [
        {"label": [T("painotetaan"), T("säteilylajilla")], "boxes": [
            {"k": "concept", "n": "ekvivalenttiannos", "f": r"H = w_\text{R} D", "pic": p_ekviv}]},
        {"label": [T("heikkenee aineessa,"), T("jonka paksuus on x")], "boxes": [
            {"k": "law", "n": "heikennyslaki", "f": r"I = I_0 e^{-\mu x}", "pic": p_heikeneminen}]},
        {"label": [T("annosnopeus muuttuu,"), T("kun etäisyys muuttuu")], "boxes": [
            {"k": "law", "n": "pistemäinen lähde", "f": r"\dot{H}_2 = \dot{H}_1 \left(\frac{r_1}{r_2}\right)^2", "pic": p_pistemainen}]},
    ]},
]
