"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Nuclei and neutrons are drawn with the
chapter's own helpers (figures.py), so they look as on the page."""
import importlib.util
import math
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, HEAT, HEAT_LIGHT, IRON, METAL_EDGE, ALUMINIUM, COLD, GOOD, n

_spec = importlib.util.spec_from_file_location("fy811_page_figures", pathlib.Path(__file__).with_name("figures.py"))
PAGE = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(PAGE)
nucleus, neutron = PAGE.nucleus, PAGE.neutron


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def nowrap(svg):
    """The page figure's labels on one line when they are enlarged."""
    return svg.replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def ketju():
    return nowrap(PAGE.ketju())


def fuusio():
    """The page's picture with the repulsive forces starting on the nuclei; the velocities are drawn apart, above them."""
    f = Fig("kal811-fuu", 320, "Kaavakuva, ei mittakaavassa: deuteriumydin ja tritiumydin lähestyvät toisiaan suurella nopeudella, "
            "ja sähköiset voimat työntävät niitä poispäin toisistaan. Niistä syntyy helium-4-ydin ja vapaa neutroni, ja vapautuu "
            "energiaa 17,6 megaelektronivolttia.", size=22)
    for cx, N, seed, name, end, v in ((105, 1, 2, "2", 40, 62), (215, 2, 4, "3", 282, -46)):
        PAGE.nucleus(f, cx, 170, 1, N, r=12, seed=seed)
        f.tex(cx, 232, rf"{{}}^{{{name}}}\text{{H}}", "middle")
        f.arrow(cx, 170, end, 170, "#c92a2a", 4, 15)
        f.circle(cx, 170, 4.5, "#c92a2a")
        f.tex(end + (6 if end < cx else -6), 148, r"\overline{F}", "middle", "#c92a2a")
        f.arrow(cx - v / 2, 108, cx + v / 2, 108, PAGE.COLD, 3, 13)
        f.tex(cx, 80, r"\overline{v}", "middle", PAGE.COLD)
    f.tex(160, 268, r"\text{hylkivät}", "middle", "#c92a2a")
    f.line(312, 50, 312, 280, PAGE.RULE, 2, "6 6")
    PAGE.nucleus(f, 405, 170, 2, 2, r=12, seed=6); f.tex(405, 232, r"{}^{4}\text{He}", "middle")
    PAGE.neutron(f, 540, 132, 12); f.tex(540, 98, "n", "middle")
    f.arrow(450, 158, 522, 136, PAGE.INK, 2.5, 12)
    f.block_arrow(445, 210, 525, 256, PAGE.HEAT_LIGHT, 12, 26, 20)
    f.tex(312, 308, rf"Q = {PAGE.fi(PAGE.A_['dt-Q'], 1)}\,\text{{MeV}}", "middle", PAGE.HEAT)
    return nowrap(f.svg())


def _redrawn(figure, swaps):
    """A page figure drawn with other nucleon counts in some nuclei, so that the drawn nucleons are conserved.
    swaps: {index of the nucleus() call: (Z, N)}."""
    real, calls = PAGE.nucleus, [0]
    def patched(f, cx, cy, Z, N, *a, **k):
        Z, N = swaps.get(calls[0], (Z, N)); calls[0] += 1
        return real(f, cx, cy, Z, N, *a, **k)
    PAGE.nucleus = patched
    try:
        return figure()
    finally:
        PAGE.nucleus = real


def fissio():
    return nowrap(_redrawn(PAGE.fissio, {0: (19, 28), 1: (19, 29)}))


def massat():
    """The page's balance with its masses, without the bottom line (the solution beside it says it)."""
    svg = _redrawn(PAGE.massat, {0: (10, 16)})
    svg, k = re.subn(r'<foreignObject(?:(?!</foreignObject>).)*?Delta m(?:(?!</foreignObject>).)*</foreignObject>', "", svg, flags=re.S)
    assert k == 1
    return nowrap(svg)


def binding():
    """The page's chart with the label of carbon-12 above its point, clear of the curve."""
    svg = PAGE.sidosenergia()
    m = re.search(r'<foreignObject x="([\d.]+)" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*\{\}\^\{12\})', svg)
    assert m
    svg = svg[:m.start()] + f'<foreignObject x="{float(m[1]) - 24:g}" y="{float(m[2]) - 12:g}"' + svg[m.end():]
    return nowrap(svg)


def title():
    f = Fig("kal811-title", 560, "Kaavakuva, ei mittakaavassa: neutroni osuu raskaaseen ytimeen, ja ydin jakautuu kahdeksi "
            "keskiraskaaksi ytimeksi, joista lähtee neutroneja.", size=30)
    neutron(f, 42, 280, 17); f.arrow(66, 280, 122, 280, INK, 6, 20)
    nucleus(f, 225, 280, 24, 34, r=11, seed=5, sx=1.15)
    nucleus(f, 452, 132, 13, 18, r=11, seed=7)
    nucleus(f, 452, 428, 11, 14, r=11, seed=9)
    f.block_arrow(330, 226, 376, 190, HEAT_LIGHT, 18, 40, 26)
    f.block_arrow(330, 334, 376, 370, HEAT_LIGHT, 18, 40, 26)
    for x, y, a in ((440, 280, 0), (532, 244, -14), (532, 316, 14)):
        neutron(f, x, y, 15)
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        f.arrow(x + 20 * c, y + 20 * s, x + 56 * c, y + 56 * s, INK, 5, 17)
    return crop(f.svg(), 14, 40, 580, 480)


def coal():
    f = Fig("kal811-coal", 430, "Kuva ei ole mittakaavassa: vasemmalla pieni uraanipala, yksi gramma uraani-235:tä, oikealla suuri "
            "kasa kivihiiltä, 2,8 tonnia. Niistä saadaan yhtä paljon energiaa.", size=40)
    f.line(20, 330, 580, 330, INK, 4)
    f.rect(92, 296, 36, 34, METAL_EDGE, INK, 3, 6)
    f.tex(110, 374, r"1\,\text{g}\ {}^{235}\text{U}", "middle", INK, 40, 190)
    pts = "M270,330 L300,286 L322,292 L338,236 L366,228 L384,176 L414,188 L432,152 L456,190 L478,186 L500,244 L528,250 L546,296 L576,330 Z"
    f.path(pts, "#3b4046", INK, 3)
    for d in ("M338,236 L372,268 L366,228", "M432,152 L420,230 L456,190", "M500,244 L470,290 L528,250", "M300,286 L346,300 L322,330",
              "M384,176 L392,214 L420,230", "M420,230 L470,290 L440,330"):
        f.path(d, "none", "#8a929b", 3)
    f.tex(423, 374, r"2{,}8\,\text{t kivihiiltä}", "middle", INK, 40, 290)
    f.tex(202, 290, "=", "middle", HEAT, 90, 90)
    f.tex(300, 60, r"\text{sama energia}", "middle", HEAT, 44, 330)
    f.tex(300, 414, r"\text{ei mittakaavassa}", "middle", MUTED, 28, 260)
    return crop(f.svg(), 20, 20, 560, 420)


def _option(k, pts, label, color=INK):
    """One graph of N against generation g, the same axes in all four."""
    f = Fig(f"kal811-pred{k}", 440, "Neutronien määrä sukupolven funktiona: " + label, width=360, size=30)
    X = lambda g: 40 + g * 9.6
    Y = lambda v: 370 - v / 4000 * 250
    f.arrow(40, 370, 350, 370, INK, 4, 16); f.arrow(40, 370, 40, 90, INK, 4, 16)
    f.tex(50, 100, "N", "start", INK, 34, 34)
    f.tex(370, 402, "g", "middle", INK, 34, 34)
    f.tex(328, 402, "30", "middle", MUTED, 28, 44)
    f.line(328, 364, 328, 376, INK, 3)
    d = "M" + " L".join(f"{n(X(g))},{n(Y(v))}" for g, v in pts)
    f.path(d, "none", HEAT, 7)
    f.circle(X(0), Y(1000), 7, INK)
    f.line(32, Y(1000), 40, Y(1000), INK, 3)
    f.tex(28, Y(1000), "1000", "end", MUTED, 28, 80)
    f.tex(200, 50, label, "middle", INK, 38, 340)
    return crop(f.svg(), -80, 0, 472, 440)


def pred_small():
    return _option("a", [(g, 1000 + 40 * g / 30) for g in range(31)], r"N_{30} \approx 1040")


def pred_linear():
    return _option("b", [(g, 1000 + 40 * g) for g in range(31)], r"N_{30} \approx 2200")


def pred_exp():
    return _option("c", [(g, 1000 * 1.04 ** g) for g in range(31)], r"N_{30} \approx 3000")


def pred_explode():
    top = math.log(4) / math.log(1.3)
    return _option("d", [(top * i / 20, 1000 * 1.3 ** (top * i / 20)) for i in range(21)], r"N_{30} > 1\,000\,000")


def balance():
    """The page's balance without its numbers: the masses before and after in symbols."""
    f = Fig("kal811-bal", 455, "Periaatekuva, ei mittakaavassa: vaaka, jossa lähtöaineiden puoli on hieman raskaampi kuin "
            "tuotteiden puoli.", size=36)
    f.path("M300,90 L280,300 L320,300 Z", METAL_EDGE, INK, 2.5)
    f.rect(240, 300, 120, 14, IRON, INK, 2.5, 4)
    yl, yr = 112, 76
    f.line(110, yl, 490, yr, INK, 5, cap="round"); f.circle(300, 94, 8, INK)
    for x, y in ((110, yl), (490, yr)):
        f.line(x, y, x - 60, y + 90, INK, 2); f.line(x, y, x + 60, y + 90, INK, 2)
        f.path(f"M{x - 80},{y + 90} Q{x},{y + 130} {x + 80},{y + 90} Z", ALUMINIUM, INK, 2.5)
    nucleus(f, 92, yl + 66, 10, 16, r=4.6, seed=3); neutron(f, 150, yl + 78, 8)
    nucleus(f, 452, yr + 70, 6, 8, r=4.6, seed=7); nucleus(f, 498, yr + 74, 4, 6, r=4.6, seed=9)
    for k in range(3): neutron(f, 528 + (k % 2) * 16, yr + 58 + k * 12, 6)
    f.tex(110, yl + 160, r"m_\text{alku}", "middle", INK, 40, 130)
    f.tex(490, yr + 160, r"m_\text{loppu}", "middle", INK, 40, 130)
    f.tex(300, 348, r"\text{kun energiaa vapautuu:}", "middle", HEAT, 34, 420)
    f.tex(300, 394, r"m_\text{alku} > m_\text{loppu}", "middle", HEAT, 40, 300)
    f.tex(300, 436, r"\text{ei mittakaavassa}", "middle", MUTED, 28, 260)
    return crop(f.svg(), 20, 60, 560, 395)


def reaction():
    """The example's reaction, top to bottom: before, after, and the unknown Q."""
    f = Fig("kal811-reac", 520, "Kaavakuva, ei mittakaavassa: ennen reaktiota neutroni ja uraani-235-ydin, reaktion jälkeen "
            "barium-141, krypton-92 ja kolme neutronia sekä vapautuva energia Q.", size=36)
    f.tex(40, 30, r"\text{ennen}", "start", MUTED, 34, 120)
    f.tex(520, 30, r"\text{kaavakuva}", "end", MUTED, 30, 200)
    neutron(f, 140, 112, 14); f.arrow(162, 112, 214, 112, INK, 5, 18); f.tex(140, 70, "n", "middle", INK, 40, 40)
    nucleus(f, 320, 112, 24, 34, r=8, seed=3)
    f.tex(400, 112, r"{}^{235}_{92}\text{U}", "start", INK, 42, 110)
    f.block_arrow(300, 190, 300, 252, RULE, 24, 56, 30)
    f.tex(40, 260, r"\text{jälkeen}", "start", MUTED, 34, 130)
    nucleus(f, 150, 340, 13, 18, r=8, seed=7); f.tex(150, 420, r"{}^{141}_{56}\text{Ba}", "middle", INK, 42, 130)
    nucleus(f, 310, 340, 11, 14, r=8, seed=9); f.tex(310, 420, r"{}^{92}_{36}\text{Kr}", "middle", INK, 42, 120)
    for x, y in ((440, 318), (486, 318), (463, 358)):
        neutron(f, x, y, 14)
    f.tex(463, 420, r"3\,\text{n}", "middle", INK, 40, 80)
    f.tex(300, 490, r"Q = \,?", "middle", HEAT, 46, 180)
    return crop(f.svg(), 30, 4, 500, 516)


def decay_heat():
    f = Fig("kal811-heat", 440, "Pylväskuva mittakaavassa: reaktorin lämpöteho on täydellä teholla 100 prosenttia, heti "
            "sammutuksen jälkeen noin 6 prosenttia ja tunnin kuluttua noin 1–2 prosenttia.", size=34)
    y0, H = 340, 270
    f.line(30, y0, 570, y0, INK, 4)
    f.tex(300, 30, r"\text{lämpöteho}", "start", INK, 34, 210)
    for x, v, lab, col in ((60, 100, r"100\,\%", HEAT), (245, 6, r"\approx 6\,\%", HEAT), (430, 1.5, r"\approx 1\text{–}2\,\%", HEAT)):
        h = H * v / 100
        f.rect(x, y0 - h, 110, h, col, INK, 2, 0)
        f.tex(x + 55, y0 - h - 30, lab, "middle", INK, 38, 180)
    f.tex(115, 378, r"\text{täysi teho}", "middle", INK, 30, 180)
    f.tex(300, 378, r"\text{heti}", "middle", INK, 30, 200)
    f.tex(485, 378, r"\text{1 h}", "middle", INK, 30, 100)
    f.tex(392, 418, r"\text{sammutuksen jälkeen}", "middle", MUTED, 30, 330)
    f.line(245, 398, 540, 398, MUTED, 2)
    return crop(f.svg(), 24, 0, 552, 440)


FIGURES = {"title": title, "coal": coal, "pred-small": pred_small, "pred-linear": pred_linear, "pred-exp": pred_exp,
           "pred-explode": pred_explode, "fissio": fissio, "ketju": ketju, "binding": binding, "fuusio": fuusio, "massat": massat, "balance": balance, "reaction": reaction, "decay-heat": decay_heat}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


def _reaktori():
    """The page's plant with "turbine" above the turbine (not by the generator) and the condenser named."""
    svg = PAGE.reaktori()
<<<<<<< ours
    w = float(re.search(r'<foreignObject x="[\d.-]+" y="[\d.-]+" width="([\d.]+)"(?:(?!</foreignObject>).)*turbiini', svg, re.S)[1])
    m = next(m for m in re.finditer(r"<foreignObject.*?</foreignObject>", svg, re.S) if "turbiini" in m[0])
    moved = re.sub(r' y="[\d.-]+"', ' y="108"', re.sub(r' x="[\d.-]+"', f' x="{420 - w / 2}"', m[0], count=1), count=1)
    svg = svg[:m.start()] + moved + svg[m.end():]
    svg = svg.replace("justify-content:flex-start", "justify-content:center") if svg.count("justify-content:flex-start") == 2 else svg
=======
    m = next(m for m in re.finditer(r"<foreignObject.*?</foreignObject>", svg, re.S) if ' x="442"' in m[0])
    w = float(re.search(r' width="([\d.]+)"', m[0])[1])     # the turbine label, by its place: the text is translated
    moved = re.sub(r' y="[\d.-]+"', ' y="108"', re.sub(r' x="[\d.-]+"', f' x="{420 - w / 2}"', m[0], count=1), count=1)
    svg = svg[:m.start()] + moved.replace("justify-content:flex-start", "justify-content:center") + svg[m.end():]
    for g in re.findall(r"<foreignObject.*?</foreignObject>", svg, re.S):     # "steam generator" clear of the condenser
        x, wd = (float(re.search(rf' {k}="([\d.]+)"', g)[1]) for k in ("x", "width"))
        if abs(x + wd / 2 - 265) < 1 and float(re.search(r' y="([\d.]+)"', g)[1]) > 300:
            svg = svg.replace(g, g.replace(f' x="{re.search(chr(32) + "x=.([0-9.]+)", g)[1]}"', f' x="{x - 13}"', 1))
>>>>>>> theirs
    f = Fig("kal811-cond", 380, "lauhdutin")
    f.tex(395, 358, r"\text{lauhdutin}", "middle")
    return svg.replace("</svg>", re.search(r"<foreignObject.*</foreignObject>", f.svg(), re.S)[0] + "</svg>")


FIGURES["reaktori"] = _reaktori

