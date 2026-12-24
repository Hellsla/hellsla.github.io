"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Nucleon colours as in the chapter's
figures (proton red, neutron grey), energy orange; the curve's points are the chapter's own (lesson-answers.py)."""
import math
import pathlib
import importlib.util
from figlib import Fig, fi, n, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, METAL_EDGE, IRON, ALUMINIUM

_spec = importlib.util.spec_from_file_location("fy810_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
LA = P.LA
ELECTRON = "#2f6fbf"


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    """A balance: four loose nucleons on the lower pan, the same four as a nucleus on the higher pan. No photons."""
    f = Fig("kal-title", 540, "Vaaka: erillään olevat kaksi protonia ja kaksi neutronia painavat enemmän kuin niistä koottu "
            "helium-4-ydin. Kallistus on liioiteltu.", size=30)
    f.rect(0, 0, 600, 540, "none", None, 0, 16)
    cx, cy, half, tilt = 300, 120, 165, math.radians(10)
    f.path("M215,500 L385,500 L360,468 L240,468 Z", METAL_EDGE, INK, 3)
    f.rect(290, cy, 20, 350, ALUMINIUM, INK, 3, 4)
    lx, ly = cx - half * math.cos(tilt), cy + half * math.sin(tilt)
    rx, ry = cx + half * math.cos(tilt), cy - half * math.sin(tilt)
    f.line(lx, ly, rx, ry, IRON, 14)
    f.circle(cx, cy, 16, METAL_EDGE, INK, 3)
    for px, py in ((lx, ly), (rx, ry)):
        bot = py + 220
        f.line(px, py, px - 115, bot, INK, 2.5); f.line(px, py, px + 115, bot, INK, 2.5)
        f.path(f"M{n(px - 128)},{n(bot)} Q{n(px)},{n(bot + 62)} {n(px + 128)},{n(bot)} Z", ALUMINIUM, INK, 3)
        f.circle(px, py, 8, INK)
    lb = ly + 220
    for ox, oy, pr in ((-78, -26, True), (-28, -52, False), (28, -26, True), (78, -52, False)):
        P.nucleon(f, lx + ox, lb + oy, 25, pr)
    P.helium(f, rx, ry + 220 - 50, 26)
    f.tex(300, 40, r"\text{sama sisältö, eri massa}", "middle", INK, 32)
    f.tex(505, 505, r"\text{ydin}", "middle", INK, 32)
    f.tex(95, 505, r"\text{erillään}", "middle", INK, 32)
    return f.svg()


def _atom(f, x, y, electrons, r=46):
    f.circle(x, y, r, "none", MUTED, 2)
    pts = [(x + r, y)] if electrons == 1 else [(x + r, y), (x - r, y)]
    for ex, ey in pts:
        f.circle(ex, ey, 10, ELECTRON, INK, 2)


def _parts(f, top, bottom):
    """Two hydrogen atoms and two neutrons (above) against one helium-4 atom (below)."""
    for x in (100, 260):
        _atom(f, x, top, 1)
        P.nucleon(f, x, top, 20, True)
    for x in (400, 500):
        P.nucleon(f, x, top, 20, False)
    f.circle(300, bottom, 78, "none", MUTED, 2)
    for ex in (222, 378):
        f.circle(ex, bottom, 10, ELECTRON, INK, 2)
    P.helium(f, 300, bottom, 19)


def defect():
    f = Fig("kal-defect", 540, "Vertailu: ylhäällä kaksi vetyatomia ja kaksi neutronia erillään, alhaalla yksi "
            "helium-4-atomi, joka on kevyempi.", size=38)
    _parts(f, 165, 375)
    f.tex(300, 35, r"2\ \text{vetyatomia}", "middle", INK, 40, 560)
    f.tex(300, 85, r"+\ 2\ \text{neutronia}", "middle", INK, 40, 560)
    f.tex(300, 500, r"\text{atomi}\ {}^{4}\text{He: kevyempi}", "middle", INK, 40, 560)
    return f.svg()


def electrons():
    f = Fig("kal-electrons", 560, "Kaksi vetyatomia ja kaksi neutronia sekä helium-4-atomi; kummassakin on kaksi "
            "elektronia, jotka on merkitty sinisillä pisteillä.", size=38)
    _parts(f, 110, 390)
    f.tex(300, 525, r"{}^{4}\text{He-atomi}", "middle", INK, 40, 500)
    f.tex(300, 25, r"2\ {}^{1}\text{H} + 2\,\text{n}", "middle", INK, 40, 500)
    def count():
        f.tex(300, 200, r"2\ \text{elektronia}", "middle", ELECTRON, 40, 500)
        f.tex(300, 275, r"2\ \text{elektronia}", "middle", ELECTRON, 40, 500)
    step(f, "e", count)
    return f.svg()


def _bars(fid, label, lo, hi, ticks, names, values, gap, gap_step=None):
    """Two mass bars on a broken axis and their difference; drawn large for the slide."""
    f = Fig(fid, 500, label, size=30)
    x0, y0, y1 = 165, 410, 80
    Y = lambda v: y0 - (v - lo) / (hi - lo) * (y0 - y1)
    for t in ticks:
        f.line(x0, Y(t), 590, Y(t), RULE_LIGHT, 1.5)
        f.tex(x0 - 14, Y(t), fi(t, 3), "end", INK, 30, 150)
    f.line(x0, y0, 590, y0, INK, 3)
    f.arrow(x0, y0 + 1, x0, 45, INK, 3, 14)
    f.tex(x0 + 16, 25, r"m\ (\text{u})", "start", INK, 30, 140)
    f.rect(x0 - 10, y0 - 30, 20, 14, WHITE)
    f.line(x0 - 10, y0 - 26, x0 + 10, y0 - 32, INK, 2); f.line(x0 - 10, y0 - 14, x0 + 10, y0 - 20, INK, 2)
    def bar(xa, xb, name, val, colour):
        f.rect(xa, Y(val), xb - xa, y0 - Y(val), colour, INK, 2.5)
        f.tex((xa + xb) / 2, Y(val) - 24, fi(val, 6), "middle", INK, 30, 180)
        f.tex((xa + xb) / 2, y0 + 34, name, "middle", INK, 30, 200)
    bar(200, 300, names[0], values[0], RULE)
    second = lambda: bar(380, 480, names[1], values[1], "#b2f2bb")
    if gap_step:
        step(f, gap_step, second)
    else:
        second()
    def bracket():
        m0, m1 = values
        f.line(300, Y(m0), 530, Y(m0), MUTED, 2, "7 6"); f.line(480, Y(m1), 530, Y(m1), MUTED, 2, "7 6")
        f.line(520, Y(m0), 520, Y(m1), HOT, 5)
        for v in values:
            f.line(508, Y(v), 532, Y(v), HOT, 5)
        for k, t in enumerate(gap):
            f.tex(590, 20 + 40 * k, t, "end", HOT, 32, 240)
    if gap_step:
        step(f, gap_step, bracket)
    else:
        bracket()
    return f.svg()


def massat():
    a = LA.a
    return _bars("kal-massat", "Pylväskuva, pystyakseli katkaistu: erilliset kaksi vetyatomia ja kaksi neutronia painavat "
                 "4,032980 u ja helium-4-atomi 4,002603 u.", 3.990, 4.040, [4.000, 4.010, 4.020, 4.030, 4.040],
                 [r"\text{erillään}", r"{}^{4}\text{He}"], [a["hook-parts"], a["hook-he"]],
                 [r"\Delta m", fi(round(a["hook-diff"], 6), 6) + r"\,\text{u}"])


def reaktio():
    a, M = LA.a, LA.MASS
    return _bars("kal-reaktio", "Pylväskuva, pystyakseli katkaistu: uraani-238-atomin massa on 238,050787 u ja torium-234- "
                 "ja helium-4-atomien yhteinen massa 238,046204 u.", 238.040, 238.055, [238.045, 238.050, 238.055],
                 [r"{}^{238}\text{U}", r"{}^{234}\text{Th} + {}^{4}\text{He}"], [M["U238"], M["Th234"] + M["He4"]],
                 [r"\text{ero}", fi(round(a["u238-alpha-du"], 6), 6) + r"\,\text{u}"], "q")


def energia():
    f = Fig("kal-energia", 520, "Kaavakuva, ei mittakaavassa: erilliset nukleonit ovat ylemmällä energiatasolla ja ydin "
            "alemmalla. Ytimen hajottamiseen tarvitaan sidosenergia ja sen muodostuessa sama energia vapautuu.", size=34)
    f.tex(300, 40, r"\text{erilliset nukleonit}", "middle", INK, 36, 500)
    f.line(60, 150, 540, 150, INK, 4)
    for x, pr in ((165, True), (255, False), (345, True), (435, False)):
        P.nucleon(f, x, 122, 24, pr)
    f.line(60, 430, 540, 430, INK, 4)
    P.helium(f, 300, 385, 23)
    f.tex(300, 478, r"\text{ydin}\ {}^{4}\text{He}", "middle", INK, 36, 400)
    f.block_arrow(100, 420, 100, 165, HEAT, 18, 44, 34)
    f.block_arrow(500, 165, 500, 420, HEAT, 18, 44, 34)
    f.tex(130, 260, r"\text{tarvitaan}", "start", INK, 34, 200)
    f.tex(130, 305, r"E_\text{B}", "start", HEAT, 38, 100)
    f.tex(470, 260, r"\text{vapautuu}", "end", INK, 34, 200)
    f.tex(470, 305, r"E_\text{B}", "end", HEAT, 38, 100)
    return f.svg()


def arki():
    """Burning charcoal and a helium nucleus, side by side."""
    f = Fig("kal-arki", 420, "Kaksi tapausta: hiilen palaminen ja helium-4-ytimen muodostuminen.", size=30)
    # charcoal with flames
    for x, y, w in ((60, 300, 90), (120, 310, 100), (95, 268, 90)):
        f.rect(x, y, w, 46, "#3a3f46", INK, 3, 16)
    f.path("M95,268 C70,210 130,190 125,130 C170,175 160,200 175,215 C190,200 188,185 186,170 C230,215 215,255 185,272 Z", HEAT, INK, 2.5)
    f.path("M130,268 C118,240 145,225 145,195 C175,225 180,250 162,270 Z", HEAT_LIGHT)
    P.helium(f, 450, 250, 34)
    f.tex(140, 395, r"\text{hiili palaa}", "middle", INK, 34)
    f.tex(450, 395, r"\text{ydin muodostuu}", "middle", INK, 34)
    return f.svg()


def split():
    """A helium nucleus and the same four nucleons apart, with an empty question arrow between."""
    f = Fig("kal-split", 440, "Vasemmalla helium-4-ydin, oikealla samat neljä nukleonia erillään; välissä nuoli, joka "
            "kuvaa ytimen hajottamista.", size=30)
    P.helium(f, 110, 220, 34)
    f.block_arrow(215, 220, 355, 220, RULE, 18, 46, 34)
    for x, y, pr in ((430, 110, True), (540, 180, False), (430, 270, False), (530, 340, True)):
        P.nucleon(f, x, y, 34, pr)
    f.tex(285, 160, r"\text{hajotus}", "middle", INK, 34)
    f.tex(110, 340, r"\text{ydin}", "middle", INK, 34)
    f.tex(470, 415, r"\text{nukleonit erillään}", "middle", INK, 34)
    def energy():
        f.tex(285, 290, r"\text{tarvitaan}\ E_\text{B}", "middle", HEAT, 34)
    step(f, "e", energy)
    return f.svg()


def _cluster(f, cx, cy, count, protons, r):
    """`count` nucleons packed in a disc (sunflower spiral), `protons` of them red, evenly spread."""
    pts = []
    for k in range(count):
        d = r * 1.1 * math.sqrt(k + 0.5); a = k * 2.39996
        pts.append((cx + d * math.cos(a), cy + d * math.sin(a), (k * protons) % count < protons))
    for x, y, pr in reversed(pts):
        P.nucleon(f, x, y, r, pr)


def nuclei():
    f = Fig("kal-nuclei", 440, "Kaksi ydintä: hopea-107-ydin, 47 protonia ja 60 neutronia, ja suurempi lyijy-208-ydin, "
            "82 protonia ja 126 neutronia.", size=30)
    _cluster(f, 120, 200, 107, 47, 9)
    _cluster(f, 420, 200, 208, 82, 9)
    f.tex(120, 400, r"{}^{107}_{47}\text{Ag}", "middle", INK, 38)
    f.tex(420, 400, r"{}^{208}_{82}\text{Pb}", "middle", INK, 38)
    return f.svg()


def _curve(fid, label, names=(), arrows=False):
    f = Fig(fid, 350, label)
    ax = P._curve_axes(f)
    for s, _, Z, A, _ in LA.NUCLIDES:
        ax.point(A, LA.a[f"{s}{A}-EBA"], HEAT, 5.5)
    if "He4" in names:
        he = (ax.X(4), ax.Y(LA.a["He4-EBA"]))
        f.line(he[0] + 3, he[1] - 6, 168, 74, MUTED, 1.5)
        f.tex(170, 58, r"{}^{4}\text{He}", "start")
    if "Fe56" in names:
        fe = (ax.X(56), ax.Y(LA.a["Fe56-EBA"]))
        f.line(fe[0] + 5, fe[1] - 5, 262, 70, MUTED, 1.5)
        f.tex(264, 58, r"{}^{56}\text{Fe}", "start")
    if "U238" in names:
        f.tex(ax.X(238) - 4, ax.Y(LA.a["U238-EBA"]) + 30, r"{}^{238}\text{U}", "middle")
    if arrows:
        def fusion():
            f.block_arrow(158, 270, 170, 142, HEAT_LIGHT, 12, 28, 22)
            f.tex(188, 226, r"\text{fuusio}", "start", HEAT)
        def fission():
            f.block_arrow(500, 192, 355, 150, HEAT_LIGHT, 12, 28, 22)
            f.tex(420, 222, r"\text{fissio}", "middle", HEAT)
        step(f, "fu", fusion); step(f, "fi", fission)
    return f.svg()


def curve_rule():
    return _curve("kal-curve-r", "Kuvaaja: sidosenergia nukleonia kohti massaluvun funktiona 32 ytimelle; helium-4, "
                  "rauta-56 ja uraani-238 on nimetty.", ("He4", "Fe56", "U238"))


def curve_arrows():
    return _curve("kal-curve-a", "Kuvaaja: sidosenergia nukleonia kohti massaluvun funktiona; nuolet näyttävät fuusion ja "
                  "fission suunnan kohti huippua.", (), True)


def n14():
    f = Fig("kal-n14", 460, "Typpi-14-ydin: 7 protonia ja 7 neutronia tiiviisti yhdessä.", size=30)
    _cluster(f, 300, 180, 14, 7, 34)
    f.tex(300, 415, r"{}^{14}_{7}\text{N}", "middle", INK, 42, 300)
    return f.svg()


FIGURES = {"n14": n14, "title": title, "defect": defect, "electrons": electrons, "arki": arki, "split": split, "nuclei": nuclei,
           "massat": massat, "reaktio": reaktio, "energia": energia, "curve-rule": curve_rule, "curve-arrows": curve_arrows}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
