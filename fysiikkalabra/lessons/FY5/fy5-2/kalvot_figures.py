"""Figures only the lesson slides of fy5-2 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Force diagrams with
scripts/fbd.py, lengths to one scale in each; g = 9,81 m/s²."""
import math
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GOOD, GOOD_LIGHT, SAND, SAND_LIGHT, SAND_DARK, GRAIN, IRON, METAL_EDGE, COLD, HOT, HOT_LIGHT, GLASS, ALUMINIUM, n
from fbd import FBD, FORCE
import herolib as H

g = 9.81


def cmark(f, x, y, r=10):
    f.circle(x, y, r, WHITE, INK, 2)
    f.path(f"M{n(x)},{n(y)} V{n(y - r)} A{r},{r} 0 0 1 {n(x + r)},{n(y)} Z", INK)
    f.path(f"M{n(x)},{n(y)} V{n(y + r)} A{r},{r} 0 0 1 {n(x - r)},{n(y)} Z", INK)


def dim(f, x1, x2, y, tex, size=30, w=170):
    f.line(x1, y, x2, y, INK, 2)
    for x in (x1, x2): f.line(x, y - 9, x, y + 9, INK, 2)
    f.tex((x1 + x2) / 2, y - 24, tex, "middle", INK, size, w)


def _trestle(f, x, top, ground):
    for d in (-1, 1):
        f.path(f"M{n(x + d * 6)},{n(top)} L{n(x + d * 40)},{n(ground)}", stroke=GRAIN, w=12, extra='stroke-linecap="round"')
    f.rect(x - 26, top + (ground - top) * 0.55, 52, 8, SAND_DARK, GRAIN, 2)
    f.rect(x - 16, top, 32, 14, SAND_DARK, INK, 2, 3)


def title():
    f = Fig("kal2-title", 500, "Lankku kahden maalauspukin päällä, maalipurkki ulokkeella. Alla lankun ja purkin voimakuvio: painot alas ja tukivoimat ylös.", width=520, size=32)
    f.rect(0, 0, 520, 500, GLASS, None, 0, 18)
    f.rect(0, 210, 520, 40, GOOD_LIGHT)
    X = lambda x: 40 + 110 * x
    top = 112
    for x in (X(0.5), X(3.0)): _trestle(f, x, top, 224)
    f.rect(X(0), top - 18, 440, 18, SAND_DARK, INK, 2.5, 3)
    bx = X(3.5)
    f.path(f"M{n(bx - 28)},{n(top - 78)} L{n(bx - 24)},{n(top - 18)} H{n(bx + 24)} L{n(bx + 28)},{n(top - 78)} Z", WHITE, INK, 3)
    f.rect(bx - 25, top - 60, 50, 24, HOT)
    f.rect(bx - 32, top - 86, 64, 10, RULE, INK, 2, 3)
    # the force diagram of the plank, box 10 kg at 3,5 m
    f.rect(0, 250, 520, 250, WHITE, None, 0, 18)
    GL, Gk = 20 * g, 10 * g
    N2 = (GL * 1.5 + Gk * 3.0) / 2.5; N1 = GL + Gk - N2
    cy, hh = 380, 11
    d = FBD(f, 0.56, body=(X(2), cy, 440, 2 * hh), a_dir=(0, 0))
    d.force("G", (0, -GL), (X(2), cy), kind="gravity", lab=(30, -8))
    d.force("F_k", (0, -Gk), (X(3.5), cy - hh), kind="normal", surface=0, outward=(0, -1), tex=r"\overline{F}_\text{k}", lab=(32, -8))
    d.force("N_1", (0, N1), (X(0.5), cy + hh), kind="normal", surface=0, lab=(32, -18))
    d.force("N_2", (0, N2), (X(3.0), cy + hh), kind="normal", surface=0, lab=(-32, 16))
    d.draw(label_size=34)
    cmark(f, X(2), cy)
    return f.svg()


def _opt(fid, l1, l2, label):
    """Ennuste 1's four diagrams, narrower and taller than the page's (opt-*) so that each fills its card; same ratios.
    Every arrow starts on the plank (teacher)."""
    f = Fig(fid, 312, label, width=240, size=30)
    k, top, bot = 1.3, 120, 150
    mid = (top + bot) / 2
    f.rect(8, top, 224, bot - top, SAND_LIGHT, GRAIN, 2.5)
    f.arrow(120, mid, 120, mid + 120 * k, FORCE, 6, 20)
    f.circle(120, mid, 6, INK)
    f.tex(136, mid + 120 * k - 14, r"\overline{G}", "start", FORCE, None, 60)
    for x, ln, name in ((34, l1, r"\overline{N}_1"), (172, l2, r"\overline{N}_2")):
        tip = bot - k * ln
        f.arrow(x, bot, x, tip, FORCE, 6, 20)
        f.tex(x + 14, tip + 8 if tip < 70 else tip - 4, name, "start", FORCE, None, 60)
    return f.svg()


def opt_equal(): return _opt("kal2-opteq", 60, 60, "Tukivoimat N1 ja N2 ovat yhtä pitkät, kumpikin puolet painon G nuolesta.")
def opt_moved(): return _opt("kal2-optmoved", 35, 85, "Keskikohtaa lähempänä olevan tuen voima N2 on pidempi kuin N1; yhdessä paino G:n pituiset.")
def opt_far(): return _opt("kal2-optfar", 85, 35, "Kauempana keskikohdasta olevan tuen voima N1 on pidempi kuin N2; yhdessä paino G:n pituiset.")
def opt_both(): return _opt("kal2-optboth", 78, 78, "Tukivoimat ovat yhtä pitkät ja kumpikin pidempi kuin puolet painon nuolesta.")


def pair():
    """The page's two rulers with larger labels that have room of their own."""
    f = Fig("kal2-pair", 440, "Viivain kahdesti: samalla suoralla vastakkaiset voimat eivät kierrä; eri suorilla vaikuttavat vastakkaiset voimat kiertävät viivainta.", size=34)
    f.line(300, 20, 300, 430, RULE, 2, "6 6")
    f.tex(150, 30, r"\text{ei kierry}", "middle", INK, 34, 260)
    f.tex(450, 30, r"\text{kiertyy}", "middle", INK, 34, 260)
    for cx in (150, 450):
        f.rect(cx - 70, 188, 140, 24, ALUMINIUM, METAL_EDGE, 1.5)
        for k in range(1, 14): f.line(cx - 70 + k * 10, 188, cx - 70 + k * 10, 188 + (8 if k % 5 else 13), INK, 1)
    d = FBD(f, 1.0, body=(150, 200, 140, 24), a_dir=(0, 0), draw_body=False)
    d.force("F_1", (-60, 0), (80, 200), kind="applied", lab=(16, -30))
    d.force("F_2", (60, 0), (220, 200), kind="applied", lab=(-14, -30))
    d.draw(label_size=34)
    d = FBD(f, 1.0, body=(450, 200, 140, 24), a_dir=(0, 0), draw_body=False)
    d.force("F_1", (0, 80), (382, 188), kind="applied", lab=(-28, 8))
    d.force("F_2", (0, -80), (518, 212), kind="applied", lab=(30, -8))
    d.draw(label_size=34)
    f.path("M415,150 Q450,112 485,146", stroke=INK, w=3)
    f.path("M492,154 L474,148 L486,136 Z", INK)
    f.tex(150, 340, r"\Sigma\overline{F} = \overline{0}", "middle", INK, 34, 260)
    f.tex(150, 400, r"\Sigma M = 0", "middle", INK, 34, 260)
    f.tex(450, 340, r"\Sigma\overline{F} = \overline{0}", "middle", INK, 34, 260)
    f.tex(450, 400, r"\Sigma M \neq 0", "middle", HOT, 34, 260)
    return f.svg()


def centre():
    f = Fig("kal2-centre", 440, "Lankku yhden tuen päällä kahdesti: tuki keskellä painopisteen alla, lankku pysyy vaakasuorassa; tuki sivussa, lankku kiertyy.", size=34)
    for y, sx, tilt, label in ((100, 300, 0, r"\text{pysyy vaakasuorassa}"), (300, 210, 13, r"\text{kiertyy}")):
        f.path(f"M{n(sx)},{n(y + 13)} L{n(sx - 34)},{n(y + 66)} H{n(sx + 34)} Z", IRON, INK, 2.5)
        f.add(f'<g transform="rotate({tilt} {sx} {y})">')
        f.rect(90, y - 13, 420, 26, SAND_DARK, INK, 2.5, 3)
        cmark(f, 300, y, 14)
        f.add("</g>")
        a = math.radians(tilt)
        cx = sx + (300 - sx) * math.cos(a); cy = y + (300 - sx) * math.sin(a)
        f.line(cx, cy + 16, cx, y + 80, INK, 2.5, "7 6")
        f.tex(300, y - 66, label, "middle", INK, 34, 420)
    return f.svg()


def _log_scene(xb, fid, label):
    f = Fig(fid, 440, label, size=36)
    X = lambda x: 80 + 110 * x
    yfeet = 420
    f.line(20, yfeet, 580, yfeet, INK, 3)
    top = 188
    for x, shirt in ((X(0) + 26, COLD), (X(xb), HOT)):
        H.person(f, x, yfeet, shirt=shirt, trousers=INK, sc=0.62, arms="up")
    f.rect(X(0), top - 14, 440, 40, SAND_DARK, INK, 3, 18)
    for x in (X(0) + 24, X(xb) - 24, X(xb) + 24):
        f.circle(x, yfeet - 207, 9, SAND_LIGHT, INK, 1.5)
    f.tex(X(0) - 20, 340, r"\text{A}", "end")
    f.tex(X(xb) + 52, 340, r"\text{B}", "start")
    return f, X


def log():
    f, X = _log_scene(3.0, "kal2-log", "Kaksi kantajaa kantaa 4,00 m pitkää hirttä. A on etupäässä ja B 1,00 m:n päässä takapäästä.")
    dim(f, X(0), X(4), 70, r"4{,}00\,\text{m}", 36, 200)
    dim(f, X(3), X(4), 140, r"1{,}00\,\text{m}", 36, 200)
    return f.svg()


def log_end():
    f, X = _log_scene(3.8, "kal2-logend", "Kantaja B on siirtynyt hirren takapäähän: kantajat ovat hirren päissä.")
    cmark(f, X(2), 194, 13)
    dim(f, X(0), X(4), 100, r"4{,}00\,\text{m}", 36, 200)
    return f.svg()


def log_end_fbd():
    f = Fig("kal2-logendf", 360, "Voimakuvio: hirren paino G keskeltä alas ja kantajien yhtä suuret voimat ylös päissä.", size=36)
    cy, hh = 130, 14
    G = 60.0 * g
    d = FBD(f, 0.22, body=(300, cy, 440, 2 * hh), a_dir=(0, 0))
    d.force("G", (0, -G), (300, cy), kind="gravity", lab=(34, 0))
    d.force("N_A", (0, G / 2), (98, cy + hh), kind="normal", surface=0, tex=r"\overline{N}_\text{A}", lab=(36, 6))
    d.force("N_B", (0, G / 2), (502, cy + hh), kind="normal", surface=0, tex=r"\overline{N}_\text{B}", lab=(-38, 6))
    d.draw(label_size=38)
    cmark(f, 300, cy)
    return f.svg()


def plank():
    """The page's plank diagram (fy5-2/lankku) with the support forces starting on the plank (teacher)."""
    f = Fig("kal2-plank", 290, "Voimakuvio: tasa-aineinen lankku kahden tuen varassa. Paino G lähtee painopisteestä alas ja "
            "tukivoimat N1 ja N2 lankun alapinnasta ylös. Tuki 2 on lähempänä painopistettä, ja N2 on pidempi kuin N1.")
    X = lambda x: 80 + 110 * x
    cy, hh = 150, 11
    G = 20 * g
    for x in (X(0.5), X(3.0), 300): f.line(x, cy - hh - 4, x, 54, MUTED, 1.5, "4 4")
    d = FBD(f, 0.6, body=(300, cy, 440, 2 * hh), a_dir=(0, 0))
    d.force("G", (0, -G), (300, cy), kind="gravity", lab=(26, -6))
    d.force("N_1", (0, G * 1.0 / 2.5), (X(0.5), cy + hh), kind="normal", surface=0, lab=(-24, 10))
    d.force("N_2", (0, G * 1.5 / 2.5), (X(3.0), cy + hh), kind="normal", surface=0, lab=(26, 12))
    d.draw()
    cmark(f, 300, cy, 7)
    for x1, x2, tex in ((X(0.5), 300, r"r_1"), (300, X(3.0), r"r_2")):
        dim(f, x1, x2, 62, tex)
    f.tex(490, cy + 30, r"\text{lankku}", "middle")
    return f.svg()


def log_solution():
    """The page's diagram of the log (fy5-2/hirsi) with the carriers' forces starting on the log (teacher)."""
    f = Fig("kal2-logsol", 300, "Voimakuvio: hirsi suorakulmiona. Paino G lähtee keskeltä alas, kantajien voimat NA ja NB hirren "
            "alapinnasta ylös. A on vasemmassa päässä ja B 1,00 m:n päässä oikeasta päästä. Momenttipiste on A.")
    X = lambda x: 80 + 110 * x
    cy, hh = 160, 13
    G = 60.0 * g; NB = G * 2.0 / 3.0; NA = G - NB
    for x in (X(0.0), X(2.0), X(3.0), X(4.0)): f.line(x, cy - hh - 4, x, 58, MUTED, 1.5, "4 4")
    f.rect(80, cy - hh, 440, 2 * hh, SAND_LIGHT, GRAIN, 2.5, 6)
    d = FBD(f, 0.2, body=(300, cy, 440, 2 * hh), a_dir=(0, 0), draw_body=False)
    d.force("G", (0, -G), (300, cy), kind="gravity", lab=(26, -4))
    d.force("N_A", (0, NA), (X(0.0) + 1, cy + hh), kind="normal", surface=0, tex=r"\overline{N}_\text{A}", lab=(40, 2))
    d.force("N_B", (0, NB), (X(3.0), cy + hh), kind="normal", surface=0, tex=r"\overline{N}_\text{B}", lab=(28, 10))
    d.draw()
    cmark(f, 300, cy, 7)
    for a_, b_, tex in ((0.0, 2.0, r"2{,}00\,\text{m}"), (2.0, 3.0, r"1{,}00\,\text{m}"), (3.0, 4.0, r"1{,}00\,\text{m}")):
        dim(f, X(a_), X(b_), 66, tex)
    f.circle(X(0.0), cy, 5, INK)
    f.tex(X(0.0) - 14, cy, r"\text{A}", "end")
    f.tex(X(3.0) + 30, cy + 34, r"\text{B}", "start")
    r, ax, ay = 24, X(0.0) + 34, 236                       # the positive turning direction: anticlockwise
    p = lambda a: (ax + r * math.cos(math.radians(a)), ay - r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1), (tx, ty) = p(-60), p(194), p(200)
    f.path(f"M{n(x0)},{n(y0)} A{r},{r} 0 1 0 {n(x1)},{n(y1)}", stroke=INK, w=2.5)
    ux, uy = -math.sin(math.radians(200)), -math.cos(math.radians(200))
    hx, hy = tx - ux * 12, ty - uy * 12
    f.path(f"M{n(tx)},{n(ty)} L{n(hx - uy * 6)},{n(hy + ux * 6)} L{n(hx + uy * 6)},{n(hy - ux * 6)} Z", INK)
    f.tex(X(0.0) + 76, ay, r"+", "start")
    return f.svg()


def cradle():
    f = Fig("kal2-cradle", 420, "Ikkunanpesijän lava riippuu päistään kahden pystysuoran köyden varassa talon seinän edessä. Pesijä seisoo lavalla lähellä oikeaa päätä.", size=34)
    f.rect(20, 20, 560, 390, RULE_LIGHT, None, 0, 14)
    for x in (130, 320):
        for y in (70, 210):
            f.rect(x, y, 100, 90, GLASS, INK, 3, 3); f.line(x + 50, y, x + 50, y + 90, WHITE, 6)
    f.rect(20, 20, 560, 22, IRON, INK, 2.5, 4)
    X = lambda x: 80 + 440 / 3.0 * x
    for x, lab, dx, anchor in ((X(0) + 6, "1", 16, "start"), (X(3) - 6, "2", -16, "end")):
        f.line(x, 42, x, 330, INK, 4)
        f.tex(x + dx, 120, r"\text{%s}" % lab, anchor, INK, 34, 40)
    H.person(f, X(2.4), 330, shirt=COLD, trousers=INK, sc=0.55)
    f.rect(X(0), 330, 440, 22, SAND_DARK, INK, 3, 3)
    return f.svg()


def cradle_fbd():
    f = Fig("kal2-cradlef", 420, "Voimakuvio: lavaan vaikuttavat lavan paino G keskellä, pesijän voima F alas lähellä oikeaa päätä sekä köysien jännitysvoimat ylös päissä. Oikean köyden voima T2 on suurempi kuin vasemman T1.", size=36)
    X = lambda x: 80 + 440 / 3.0 * x
    cy, hh = 200, 13
    G, Fh = 40.0 * g, 70.0 * g
    T2 = (G * 1.5 + Fh * 2.4) / 3.0; T1 = G + Fh - T2
    d = FBD(f, 0.2, body=(X(1.5), cy, 440, 2 * hh), a_dir=(0, 0))
    d.force("T_1", (0, T1), (X(0) + 6, cy - hh), kind="tension", rope=(0, 1), tex=r"\overline{T}_1", lab=(34, 14))
    d.force("T_2", (0, T2), (X(3) - 6, cy - hh), kind="tension", rope=(0, 1), tex=r"\overline{T}_2", lab=(-36, 14))
    d.force("F_h", (0, -Fh), (X(2.4), cy - hh), kind="normal", surface=0, outward=(0, -1), tex=r"\overline{F}", lab=(-32, -10))
    d.force("G", (0, -G), (X(1.5), cy), kind="gravity", lab=(34, 0))
    d.draw(label_size=38)
    cmark(f, X(1.5), cy)
    return f.svg()


def _tip(xk, fid):
    f = Fig(fid, 190, "Lankku kahden tuen päällä ja laatikko oikealla puolella.", width=400, size=30)
    X = lambda x: 20 + 90 * x
    for x in (X(0.5), X(3.0)):
        f.path(f"M{n(x)},{n(120)} L{n(x - 24)},{n(170)} H{n(x + 24)} Z", IRON, INK, 2.5)
    f.line(10, 170, 390, 170, INK, 3)
    f.line(X(3.0), 44, X(3.0), 120, MUTED, 2, "6 5")
    f.rect(X(0), 102, 360, 18, SAND_DARK, INK, 2.5, 2)
    f.rect(X(xk) - 20, 50, 40, 52, SAND_LIGHT, GRAIN, 3, 3)
    return f.svg()


def tip_a(): return _tip(3.12, "kal2-tipa")
def tip_b(): return _tip(3.5, "kal2-tipb")
def tip_c(): return _tip(3.78, "kal2-tipc")


FIGURES = {"title": title, "pair": pair, "centre": centre, "plank": plank, "log-solution": log_solution, "log": log, "log-end": log_end, "log-end-fbd": log_end_fbd,
           "cradle": cradle, "cradle-fbd": cradle_fbd, "tip-a": tip_a, "tip-b": tip_b, "tip-c": tip_c,
           "opt-equal": opt_equal, "opt-moved": opt_moved, "opt-far": opt_far, "opt-both": opt_both}
