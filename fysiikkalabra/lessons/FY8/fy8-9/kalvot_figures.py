"""Figures only the lesson slides of fy8-9 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: an
undecayed nucleus is an orange disc, a decayed one a grey ring."""
import importlib.util, math, pathlib, random
from figlib import Fig, Axes, fi, n, INK, MUTED, WHITE, RULE, PAPER, HEAT, HEAT_LIGHT, COLD, IRON, METAL_EDGE, ALUMINIUM, GLASS


def _page():
    spec = importlib.util.spec_from_file_location("fy89_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def ydin():
    """The page's three grids, redrawn larger in two-line labels so they stay readable on the slide."""
    life = _page().LA.lifetimes(6, 1.0)[:100]
    f = Fig("kal89-ydin", 330, "Samat 100 ydintä hetkillä 0, yksi ja kaksi puoliintumisaikaa: hajoamattomia on 100, 52 ja 28, ja hajonneet ovat sattumanvaraisissa kohdissa.", size=30)
    for p, (k, title) in enumerate(((0, "t = 0"), (1, "t = T_{1/2}"), (2, "t = 2T_{1/2}"))):
        x0 = 8 + p * 200
        f.rect(x0, 62, 184, 184, "none", RULE, 2, 8)
        for i in range(100):
            cx, cy = x0 + 7 + (i % 10 + 0.5) * 17, 69 + (i // 10 + 0.5) * 17
            if life[i] > k: f.circle(cx, cy, 7, HEAT)
            else: f.circle(cx, cy, 5.5, "none", MUTED, 2.2)
        f.tex(x0 + 92, 30, title, "middle", INK, 32, 190)
        f.tex(x0 + 92, 286, "N = %d" % sum(1 for x in life if x > k), "middle", HEAT, 32, 190)
    return f.svg()


def sovitus():
    """The page's fitting figure with the formula label wide enough to stay on one line."""
    page = _page(); LA = page.LA
    a = LA.a
    C, A, B = a["ba-C"], a["ba-A"], a["ba-B"]
    f = Fig("kal89-sov", 380, "Simuloitu esimerkkiaineisto: barium-137m-näytteen pulssimäärä 10 sekunnin jaksoissa, sovitettu käyrä ja katkoviivana taustasäteilyn taso B.", size=28)
    ax = Axes(f, (100, 312), (480, 58), x=(0, 900), y=(0, 260), xticks=[300, 600, 900], yticks=[50, 100, 150, 200, 250],
              xlabel=r"t\ (\text{s})", ylabel=r"\text{pulssia}\ /\ 10\,\text{s}")
    ax.line([(0, B), (900, B)], MUTED, 2.5, "8 6")
    f.tex(ax.X(30), ax.Y(B) - 20, r"B", "start", MUTED, 28, 40)
    ax.curve(lambda t: A * math.exp(-C * t) + B, 0, 900, COLD, 3.5)
    for t, y in zip(LA.BA_TS, LA.BA_Y): ax.point(t, y, HEAT)
    f.tex(ax.X(300), ax.Y(205), r"y = A\,e^{-Ct} + B", "start", COLD, 30, 260, True)
    return f.svg()


def nucleus(f, x, y, r, alive=True):
    if alive:
        f.circle(x, y, r, HEAT, WHITE, 1.5)
    else:
        f.circle(x, y, r * 0.75, "none", MUTED, 3)


def title():
    f = Fig("kal89-title", 560, "Joukko radioaktiivisia ytimiä: osa on hajoamattomia, osa jo hajonneita, ja kaksi hajoaa juuri.", size=28)
    R = random.Random(11)
    cells = [(i, j) for j in range(6) for i in range(6)]
    gone = set(R.sample(range(36), 13))
    pts = [(95 + i * 82 + R.uniform(-10, 10), 75 + j * 82 + R.uniform(-10, 10)) for i, j in cells]
    for k, (x, y) in enumerate(pts):
        nucleus(f, x, y, 27, k not in gone)
    for k, ang in ((11, -0.35), (24, 2.8)):
        x, y = pts[k]
        nucleus(f, x, y, 27)
        f.circle(x, y, 38, "none", HEAT_LIGHT, 7)
        f.arrow(x + 44 * math.cos(ang), y + 44 * math.sin(ang), x + 100 * math.cos(ang), y + 100 * math.sin(ang), HEAT, 8, 26)
    return f.svg()


def _grid(f, x0, y0, side, cols, r):
    cell = side / cols
    for j in range(cols):
        for i in range(cols):
            f.circle(x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell, r, HEAT)


def predict():
    f = Fig("kal89-pred", 330, "Alussa näytteessä on 1600 hajoamatonta ydintä; 40 sekunnin kuluttua määrä on kysymysmerkki.", size=34)
    f.tex(130, 32, r"t = 0", "middle", INK, 36, 220)
    f.tex(470, 32, r"t = 40\,\text{s}", "middle", INK, 36, 220)
    for x in (20, 360):
        f.rect(x, 62, 220, 220, "none", RULE, 3, 10)
    _grid(f, 30, 72, 200, 40, 2.1)
    f.arrow(260, 172, 340, 172, INK, 7, 22)
    f.tex(470, 172, r"?", "middle", HEAT, 110)
    f.tex(130, 312, r"N = 1600", "middle", HEAT, 34, 240)
    f.tex(470, 312, r"N = \,?", "middle", HEAT, 34, 200)
    return f.svg()


def small_large():
    f = Fig("kal89-sl", 330, "Kaksi näytettä samaa isotooppia: toisessa 20 ydintä, toisessa 1600 ydintä.", size=34)
    for x in (30, 340):
        f.rect(x, 20, 230, 230, "none", RULE, 3, 10)
    R = random.Random(5)
    for i in range(5):
        for j in range(4):
            nucleus(f, 30 + 30 + i * 42.5 + R.uniform(-7, 7), 20 + 36 + j * 53 + R.uniform(-9, 9), 13)
    _grid(f, 350, 30, 210, 40, 2.2)
    f.tex(145, 290, r"20\ \text{ydintä}", "middle", INK, 36, 260)
    f.tex(455, 290, r"1600\ \text{ydintä}", "middle", INK, 36, 260)
    return f.svg()


def memory():
    f = Fig("kal89-mem", 360, "Aikajana, jossa on kolme puoliintumisaikaa. Näytteen 8000 ytimestä on kahden puoliintumisajan jälkeen jäljellä 2000. Yksi ydin on säilynyt hajoamatta: hajoaako se seuraavan puoliintumisajan aikana?", size=32)
    y = 210
    xs = [60, 220, 380, 540]
    f.line(40, y, 562, y, INK, 4)
    f.arrow(540, y, 590, y, INK, 4, 18)
    for x, lab in zip(xs, ("0", "T_{1/2}", "2T_{1/2}", "3T_{1/2}")):
        f.line(x, y - 14, x, y + 14, INK, 4)
        f.tex(x, y + 50, lab, "middle", INK, 34)
    f.tex(60, y - 60, r"8000", "middle", HEAT, 34)
    f.tex(220, y - 60, r"4000", "middle", HEAT, 34)
    f.tex(380, y - 60, r"2000", "middle", HEAT, 34)
    nucleus(f, 380, 80, 30)
    f.tex(460, 80, r"?", "middle", INK, 64)
    f.path("M380,310 L380,324 L540,324 L540,310", "none", HEAT, 4)
    f.tex(460, 346, r"\text{hajoaako?}", "middle", HEAT, 30, 220)
    return f.svg()


def halflives():
    f = Fig("kal89-hl", 520, "Isotooppien puoliintumisaikoja lyhimmästä pisimpään: barium-137m 2,55 min, fluori-18 110 min, teknetium-99m 6,01 h, radon-222 3,82 d, jodi-131 8,02 d, cesium-137 30,1 a, hiili-14 5700 a ja uraani-238 noin 4,47 miljardia vuotta.", size=28)
    rows = [("barium-137m", r"2{,}55\,\text{min}"), ("fluori-18", r"110\,\text{min}"), ("teknetium-99m", r"6{,}01\,\text{h}"),
            ("radon-222", r"3{,}82\,\text{d}"), ("jodi-131", r"8{,}02\,\text{d}"), ("cesium-137", r"30{,}1\,\text{a}"),
            ("hiili-14", r"5700\,\text{a}"), ("uraani-238", r"4{,}47 \cdot 10^{9}\,\text{a}")]
    f.arrow(40, 20, 40, 505, INK, 5, 22)
    for k, (name, t) in enumerate(rows):
        y = 40 + k * 62
        f.circle(40, y, 11, HEAT, WHITE, 2)
        f.tex(75, y, r"\text{%s}" % name, "start", INK, 30, 260)
        f.tex(370, y, t, "start", INK, 30, 230)
    return f.svg()


def geiger():
    f = Fig("kal89-geiger", 380, "Näyte ja säteilymittari: mittarin anturi laskee siihen osuvia hiukkasia ja fotoneita.", size=32)
    # sample dish with nuclei
    f.rect(30, 270, 170, 30, ALUMINIUM, INK, 3, 8)
    for x, y, a in ((65, 255, True), (105, 250, False), (145, 256, True), (85, 228, True), (130, 232, False)):
        nucleus(f, x, y, 15, a)
    f.tex(115, 340, r"\text{näyte}", "middle", INK, 32)
    f.arrow(137, 222, 232, 158, HEAT, 5, 18)     # one particle from each of the two decayed nuclei
    f.arrow(112, 240, 236, 205, HEAT, 5, 18)
    # probe
    f.path("M245,135 L330,100 L352,150 L267,190 Z", IRON, INK, 3)
    f.path("M341,125 C420,90 450,150 440,200", "none", INK, 5)
    f.rect(360, 200, 220, 160, ALUMINIUM, INK, 3, 14)
    f.rect(382, 222, 176, 80, WHITE, INK, 2.5, 8)
    f.path("M405,290 A65,65 0 0 1 535,290", "none", MUTED, 3)
    f.line(470, 290, 505, 240, HEAT, 5, cap="round"); f.circle(470, 290, 7, INK)
    f.tex(470, 332, r"\text{pulsseja}", "middle", INK, 30, 180)
    return f.svg()


def _vial(f, x, y, w=90, h=130):
    f.rect(x - w / 2, y, w, h, GLASS, INK, 3, 10)
    f.rect(x - w / 2 + 12, y + h * 0.45, w - 24, h * 0.55 - 12, HEAT_LIGHT, None, 0, 5)
    f.rect(x - w / 2 + 8, y - 26, w - 16, 28, ALUMINIUM, INK, 3, 5)


def dose():
    f = Fig("kal89-dose", 420, "PET-kuvaukseen valmistettua fluori-18-valmistetta pullossa: alussa 450 megabecquereliä, neljän tunnin kuluttua aktiivisuus on kysytty.", size=34)
    for x, t in ((140, r"t = 0"), (460, r"t = 4{,}00\,\text{h}")):
        f.tex(x, 40, t, "middle", INK, 36, 240)
        _vial(f, x, 110, 140, 210)
    f.arrow(240, 215, 360, 215, INK, 7, 22)
    f.tex(140, 370, r"450\,\text{MBq}", "middle", HEAT, 38, 260)
    f.tex(460, 370, r"A = \,?", "middle", HEAT, 38, 220)
    return f.svg()


def decay_f18():
    A0, T = 450, 110
    f = Fig("kal89-f18", 420, "Kuvaaja mittakaavassa: fluori-18-valmisteen aktiivisuus puolittuu 110 minuutin välein; 240 minuutin kohdalla aktiivisuus on vajaat 100 megabecquereliä.", size=42)
    ax = Axes(f, (130, 340), (390, 70), x=(0, 340), y=(0, 500), xticks=[110, 220, 330], yticks=[100, 300, 500],
              xlabel=r"t\ (\text{min})", ylabel=r"A\ (\text{MBq})")
    ax.curve(lambda t: A0 * 0.5 ** (t / T), 0, 330, HEAT, 4)
    ax.point(0, A0, HEAT, 8)
    for k in (1, 2):
        ax.guide(k * T, A0 * 0.5 ** k); ax.point(k * T, A0 * 0.5 ** k, HEAT, 8)
    f.add('<g class="f" data-f="p">')
    y = A0 * 0.5 ** (240 / T)
    ax.point(240, y, COLD, 11)
    f.tex(ax.X(270), ax.Y(y) - 70, r"240\,\text{min}", "middle", COLD, 38, 220, True)
    f.add("</g>")
    return f.svg()


def two_samples():
    f = Fig("kal89-pq", 380, "Kaksi näytettä, joissa on yhtä monta radioaktiivista ydintä: P on teknetium-99m:ää ja Q cesium-137:ää.", size=34)
    for x, name, iso, T in ((150, "P", "teknetium-99m", r"6{,}01\,\text{h}"), (450, "Q", "cesium-137", r"30{,}1\,\text{a}")):
        f.tex(x, 34, r"\text{näyte %s}" % name, "middle", INK, 36, 240)
        _vial(f, x, 100, 120, 160)
        f.tex(x, 300, r"\text{%s}" % iso, "middle", INK, 32, 280)
        f.tex(x, 348, r"T_{1/2} = " + T, "middle", HEAT, 32, 280)
    return f.svg()


def hook():
    f = Fig("kal89-hook", 360, "Teknetium-99m-valmisteen aktiivisuus: aamulla 600 MBq, noin kuuden tunnin kuluttua noin 300 MBq ja seuraavien kuuden tunnin kuluttua noin 150 MBq.", size=34)
    for x, t, a in ((100, r"\text{aamu}", r"600\,\text{MBq}"), (300, r"+6\,\text{h}", r"300\,\text{MBq}"), (500, r"+12\,\text{h}", r"150\,\text{MBq}")):
        f.tex(x, 34, t, "middle", INK, 36, 180)
        _vial(f, x, 100, 110, 160)
        f.tex(x, 312, a, "middle", HEAT, 34, 190)
    for x in (200, 400):
        f.arrow(x - 30, 180, x + 30, 180, INK, 6, 20)
    return f.svg()


FIGURES = {"title": title, "predict": predict, "small-large": small_large, "memory": memory, "halflives": halflives,
           "geiger": geiger, "ydin": ydin, "sovitus": sovitus, "dose": dose, "decay-f18": decay_f18, "two-samples": two_samples, "hook": hook}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


# the page's figure without white label tags
def _plain():
    spec = importlib.util.spec_from_file_location("page_figures_fy8_9", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES["kuvaaja"]().replace("background:#ffffff;", "")


FIGURES["graph-plain"] = _plain

