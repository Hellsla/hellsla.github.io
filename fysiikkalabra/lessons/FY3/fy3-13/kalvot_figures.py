"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
measured data and the best line ink, the steepest and shallowest lines cold blue and hot red, guides muted. The data and
the three lines are those of the lesson's worked example (lesson.md, lesson-answers.py)."""
import importlib.util
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, WATER, COLD, HOT, ALUMINIUM, IRON, COLD_LIGHT, n

TH = [10, 25, 40, 55, 70, 85, 100]
P = [105, 110, 116, 122, 127, 132, 138]
BEST = (101.3, (138.0 - 101.3) / 100)            # (p0 kPa, k kPa/°C)
STEEP = (100.1, 0.387)
SHALLOW = (102.3, 0.347)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _line(f, x1, y1, x2, y2, color=INK, w=4, dash=None):
    f.line(x1, y1, x2, y2, color, w, dash, "round")


# ---------- the zoomed data graph: θ 0…105 °C, p 95…145 kPa ----------
def zx(t): return 110 + t * 4.3
def zy(p): return 420 - (p - 95) * 7.6


def _zoom(f, size=32, grid=True):
    for t in (20, 40, 60, 80, 100):
        if grid: f.line(zx(t), 420, zx(t), 40, RULE_LIGHT, 2)
        f.tex(zx(t), 452, str(t), "middle", INK, size, 80)
    for p in (100, 110, 120, 130, 140):
        if grid: f.line(110, zy(p), 565, zy(p), RULE_LIGHT, 2)
        f.tex(96, zy(p), str(p), "end", INK, size, 70)
    f.arrow(110, 420, 590, 420, INK, 3, 16)
    f.arrow(110, 420, 110, 14, INK, 3, 16)
    f.tex(128, 22, r"p\,(\text{kPa})", "start", INK, size, 160)
    f.tex(600, 494, r"\theta\,({}^\circ\text{C})", "end", INK, size, 160)


def _bars(f):
    for t, p in zip(TH, P):
        x = zx(t)
        f.line(x, zy(p + 1), x, zy(p - 1), INK, 3)
        for y in (zy(p + 1), zy(p - 1)): f.line(x - 8, y, x + 8, y, INK, 3)
        f.circle(x, zy(p), 6, INK)


def _zline(f, line, color, w=4, dash=None, a=0, b=105):
    p0, k = line
    _line(f, zx(a), zy(p0 + k * a), zx(b), zy(p0 + k * b), color, w, dash)


def two_lines_fit():
    """Schematic: the scatter and the error bars are drawn large so that the two lines can be told apart."""
    f = Fig("kal313-fit", 500, "Periaatekuva: mittauspisteet epävarmuusjanoineen ja kaksi viivaa. A mutkittelee pisteestä pisteeseen, B on yksi suora epävarmuusjanojen kautta.", size=38)
    f.arrow(40, 440, 590, 440, INK, 3, 16); f.arrow(40, 440, 40, 30, INK, 3, 16)
    f.tex(62, 38, "p", "start", INK, 44, 40)
    f.tex(590, 474, r"\theta", "end", INK, 44, 40)
    xs = [95, 180, 265, 350, 435, 520]
    y = lambda x: 390 - (x - 95) * 0.6
    pts = [(x, y(x) + d) for x, d in zip(xs, (-28, 28, -26, 27, -27, 26))]
    f.add('<polyline points="' + " ".join(f"{n(a)},{n(b)}" for a, b in pts) + f'" fill="none" stroke="{HOT}" stroke-width="5" stroke-dasharray="13 9" stroke-linejoin="round"/>')
    _line(f, 60, y(60), 560, y(560), COLD, 5)
    for x, v in pts:
        f.line(x, v - 40, x, v + 40, INK, 4)
        for e in (-40, 40): f.line(x - 11, v + e, x + 11, v + e, INK, 4)
        f.circle(x, v, 9, INK)
    f.tex(450, 335, r"\text{A: mutkittelee}", "middle", HOT, 38, 320)
    _line(f, 468, 307, 462, 165, HOT, 2)
    f.tex(190, 130, r"\text{B: suora}", "middle", COLD, 38, 220)
    _line(f, 230, 158, 305, y(305) - 6, COLD, 2)
    return crop(f.svg(), 20, 8, 590, 492)


def read_points():
    f = Fig("kal313-read", 520, "Mittauspisteet ja niihin sovitettu paras suora. Suoralta luetaan pisteet (0 °C; 101,3 kPa) ja (100 °C; 138,0 kPa).", size=32)
    _zoom(f); _zline(f, BEST, INK, 4); _bars(f)
    for t, p in ((0, 101.3), (100, 138.0)):
        f.circle(zx(t), zy(p), 11, HOT, WHITE, 3)
    f.tex(zx(3), zy(122), r"(0;\ 101{,}3)", "start", HOT, 36, 220)
    _line(f, zx(9), zy(119), zx(1), zy(103.6), HOT, 2)
    f.tex(zx(73), zy(143), r"(100;\ 138{,}0)", "start", HOT, 36, 230)
    return crop(f.svg(), 14, -4, 622, 524)


# ---------- the whole range: θ −350…100 °C, p 0…150 kPa ----------
def wx(t): return 100 + (t + 350) * 1.04
def wy(p): return 400 - p * 2.2


def _whole(f, ticks=True, size=32):
    if ticks:
        for t, s in ((-300, "-300"), (-200, "-200"), (-100, "-100"), (0, "0"), (100, "100")):
            f.line(wx(t), 400, wx(t), 410, INK, 2)
            f.tex(wx(t), 434, s, "middle", INK, size, 90)
        for p in (50, 100, 150):
            f.line(92, wy(p), 100, wy(p), INK, 2)
            f.tex(84, wy(p), str(p), "end", INK, size, 70)
    f.arrow(100, 400, 590, 400, INK, 3, 16)
    f.arrow(100, 400, 100, 34, INK, 3, 16)
    f.tex(118, 36, r"p\,(\text{kPa})" if ticks else "p", "start", INK, size, 160)
    f.tex(590, 480 if ticks else 434, r"\theta\,({}^\circ\text{C})" if ticks else r"\theta", "end", INK, size, 160)


def _measured(f, r=6):
    for t, p in zip(TH, P): f.circle(wx(t), wy(p), r, INK, WHITE, 1.5)


def _extrap(f, line, color=INK, w=4, dash="12 9"):
    p0, k = line
    _line(f, wx(-p0 / k), wy(0), wx(10), wy(p0 + k * 10), color, w, dash)
    _line(f, wx(10), wy(p0 + k * 10), wx(100), wy(p0 + k * 100), color, w)


def _range_bracket(f, y=80):
    f.path(f"M{n(wx(10))},{y + 14} V{y} H{n(wx(100))} V{y + 14}", "none", INK, 3)


def title():
    f = Fig("kal313-title", 560, "Paine lämpötilan funktiona: mittauspisteet ovat lämpimällä alueella, ja kysymysmerkki kysyy, miten paine käyttäytyy kylmemmässä.", size=46)
    X = lambda t: 50 + (t + 330) * 1.22
    Y = lambda p: 470 - p * 2.9
    f.rect(X(10), Y(145), X(100) - X(10), 470 - Y(145), COLD_LIGHT)
    f.arrow(50, 470, 590, 470, INK, 4, 20); f.arrow(50, 470, 50, 22, INK, 4, 20)
    f.tex(72, 36, "p", "start", INK, 52, 50)
    f.tex(590, 516, r"\theta", "end", INK, 52, 50)
    p0, k = BEST
    _line(f, X(10), Y(p0 + k * 10), X(100), Y(p0 + k * 100), INK, 6)
    for t, p in zip(TH, P): f.circle(X(t), Y(p), 10, INK, WHITE, 2)
    f.tex(X(-170), 300, "?", "middle", HOT, 110, 90)
    return crop(f.svg(), 25, 0, 575, 550)


def extrapolation():
    f = Fig("kal313-extra", 500, "Periaatekuva: mitatut pisteet ovat kapealla lämpötila-alueella, ja suoraa jatketaan katkoviivana nollapaineeseen.", size=34)
    _whole(f, False, 38); _extrap(f, BEST); _measured(f, 8); _range_bracket(f)
    f.tex(wx(55), 50, r"\text{mitattu}", "middle", INK, 36, 200)
    f.tex(wx(-90), wy(115), r"\text{jatke}", "middle", INK, 36, 150)
    x = wx(-BEST[0] / BEST[1])
    f.circle(x, 400, 11, HOT, WHITE, 3)
    f.tex(x, 448, r"\theta_0", "middle", HOT, 42, 80)
    return crop(f.svg(), 30, 0, 570, 480)


def formula():
    f = Fig("kal313-formula", 500, "Suora p = p₀ + kθ: se leikkaa pystyviivan θ = 0 korkeudella p₀, kulmakerroin saadaan kahden pisteen erotuksista, ja p = 0 lämpötilassa θ₀.", size=36)
    _whole(f, False, 38)
    f.line(wx(0), 400, wx(0), 90, MUTED, 2.5, "7 6")
    f.tex(wx(0), 434, "0", "middle", INK, 36, 50)
    p0, k = BEST[0], 0.367
    _line(f, wx(-p0 / k), wy(0), wx(100), wy(p0 + k * 100), INK, 5)
    f.circle(wx(0), wy(p0), 9, INK, WHITE, 2)
    f.tex(wx(0) + 14, wy(p0) + 34, "p_0", "start", INK, 40, 70)
    a, b = -200, -60
    f.path(f"M{n(wx(a))},{n(wy(p0 + k * a))} H{n(wx(b))} V{n(wy(p0 + k * b))}", "none", COLD, 4)
    f.tex(wx((a + b) / 2), wy(p0 + k * a) + 32, r"\Delta\theta", "middle", COLD, 40, 110)
    f.tex(wx(b) + 14, wy(p0 + k * (a + b) / 2), r"\Delta p", "start", COLD, 40, 100)
    f.circle(wx(-p0 / k), 400, 11, HOT, WHITE, 3)
    f.tex(wx(-p0 / k), 434, r"\theta_0", "middle", HOT, 42, 80)
    return crop(f.svg(), 80, 0, 520, 470)


def how_far():
    f = Fig("kal313-far", 500, "Mittauspisteet lämpötiloissa 10–100 °C ja pitkä matka vasemmalle nollapaineeseen, jonka paikkaa ei vielä tiedetä.", size=34)
    _whole(f); _measured(f, 7)
    _line(f, wx(10), wy(105), wx(100), wy(138), INK, 4)
    f.arrow(wx(0), 270, wx(-270), 270, MUTED, 5, 22)
    f.tex(wx(-135), 232, r"\text{yli } 270\,{}^\circ\text{C}", "middle", INK, 36, 260)
    f.tex(wx(-276), 345, "?", "middle", HOT, 62, 60)
    return crop(f.svg(), 14, 6, 590, 494)


def whole_clean():
    f = Fig("kal313-meas", 500, "Koko lämpötila-alue: mitatut pisteet vain välillä 10–100 °C, muu suora on katkoviivajatketta nollapaineeseen.", size=34)
    f.add('<g class="f" data-f="g1">'); f.rect(wx(10), 80, wx(100) - wx(10), 320, COLD_LIGHT); f.add("</g>")
    _whole(f); _extrap(f, BEST); _measured(f, 7)
    f.add('<g class="f" data-f="g1">')
    f.tex(wx(60), 52, r"\text{mitattu}", "middle", INK, 34, 180)
    f.tex(wx(-150), wy(100), r"\text{ei mitattu}", "middle", MUTED, 36, 220)
    f.add("</g>")
    return crop(f.svg(), 14, 6, 590, 494)


def lines_exact():
    f = Fig("kal313-lines", 640, "Paras suora sekä jyrkin ja loivin suora jatkettuina nollapaineeseen. Nollapaineen lämpötilat ovat noin −259 °C, −276 °C ja −295 °C.", size=40)
    X = lambda t: 70 + (t + 340) * 1.15
    Y = lambda p: 540 - p * 3.3
    f.arrow(70, 540, 590, 540, INK, 3, 18); f.arrow(70, 540, 70, 30, INK, 3, 18)
    f.tex(92, 38, r"p\,(\text{kPa})", "start", INK, 40, 200)
    for t in (-300, -200, -100, 0):
        f.line(X(t), 540, X(t), 552, INK, 3)
        f.tex(X(t), 580, str(t), "middle", INK, 40, 110)
    f.tex(590, 628, r"\theta\,({}^\circ\text{C})", "end", INK, 40, 190)
    for (p0, k), col in ((STEEP, COLD), (SHALLOW, HOT), (BEST, INK)):
        _line(f, X(-p0 / k), 540, X(10), Y(p0 + k * 10), col, 5, "14 10")
        _line(f, X(10), Y(p0 + k * 10), X(100), Y(p0 + k * 100), col, 5)
    for t, p in zip(TH, P): f.circle(X(t), Y(p), 7, INK, WHITE, 1.5)
    a, b = X(-SHALLOW[0] / SHALLOW[1]), X(-STEEP[0] / STEEP[1])
    f.path(f"M{n(a)},498 V522 M{n(a)},510 H{n(b)} M{n(b)},498 V522", "none", INK, 4)
    f.tex(185, 330, r"\theta_0 \pm \Delta\theta_0", "middle", INK, 46, 220)
    _line(f, 165, 365, (a + b) / 2, 498, INK, 2)
    f.tex(505, 345, r"\text{jyrkin}", "middle", COLD, 42, 170)
    f.tex(505, 400, r"\text{loivin}", "middle", HOT, 42, 170)
    return crop(f.svg(), 45, 0, 560, 650)


def fan():
    """Schematic, not to scale: the error bars are drawn large so that the two extreme lines can be told apart."""
    f = Fig("kal313-fan", 500, "Periaatekuva, ei mittakaavassa: jyrkin ja loivin suora kulkevat vielä kaikkien epävarmuusjanojen kautta, ja niiden jatkeet osuvat nollapaineeseen eri kohdissa.", size=36)
    f.arrow(40, 410, 590, 410, INK, 3, 16); f.arrow(40, 410, 40, 34, INK, 3, 16)
    f.tex(60, 40, "p", "start", INK, 42, 40)
    f.tex(590, 446, r"\theta", "end", INK, 42, 40)
    y = lambda x: 410 - (x - 190) * 0.62            # the best line
    xs, half = [390, 440, 490, 540], 15
    steep = ((390, y(390) + half), (540, y(540) - half))
    shallow = ((390, y(390) - half), (540, y(540) + half))
    ends = []
    for (p1, p2), col in ((steep, COLD), (shallow, HOT)):
        k = (p2[1] - p1[1]) / (p2[0] - p1[0])
        x0 = p1[0] + (410 - p1[1]) / k
        ends.append(x0)
        _line(f, x0, 410, p1[0], p1[1], col, 4, "12 9")
        _line(f, p1[0], p1[1], 565, p1[1] + k * (565 - p1[0]), col, 4)
    for x in xs:
        f.line(x, y(x) - half, x, y(x) + half, INK, 4)
        for e in (-half, half): f.line(x - 10, y(x) + e, x + 10, y(x) + e, INK, 4)
        f.circle(x, y(x), 7, INK)
    a, b = sorted(ends)
    for x in (a, b): f.circle(x, 410, 10, INK, WHITE, 2)
    f.tex(a + 14, 452, r"\theta_{0,\text{min}}", "middle", HOT, 40, 140)
    f.tex(b + 20, 452, r"\theta_{0,\text{max}}", "middle", COLD, 40, 140)
    f.tex(300, 175, r"\text{jyrkin}", "middle", COLD, 38, 160)
    _line(f, 320, 205, 385, y(390) + half - 4, COLD, 2)
    f.tex(490, 330, r"\text{loivin}", "middle", HOT, 38, 160)
    _line(f, 440, 310, 405, y(405) - half + 6, HOT, 2)
    return crop(f.svg(), 20, 16, 590, 464)


def interval():
    """The result's interval and the accepted value on a temperature line, to scale."""
    f = Fig("kal313-int", 420, "Lukusuora: tuloksen väli noin −294 °C … −258 °C, keskikohta −276 °C. Hyväksytty arvo −273,15 °C on välin sisällä.", size=38)
    X = lambda t: 40 + (t + 300) * 10.4
    f.arrow(20, 290, 595, 290, INK, 3, 16)
    for t in (-300, -280, -260):
        f.line(X(t), 282, X(t), 300, INK, 3)
        f.tex(X(t), 330, str(t), "middle", INK, 36, 110)
    f.tex(590, 385, r"\theta\,({}^\circ\text{C})", "end", INK, 36, 170)
    a, b, c = -276 - 18, -276 + 18, -276
    f.line(X(a), 220, X(b), 220, COLD, 8)
    for t in (a, b): f.line(X(t), 196, X(t), 244, COLD, 8)
    f.circle(X(c), 220, 13, COLD, WHITE, 3)
    f.tex(X(c) - 110, 172, r"\text{tulos } {-}276", "middle", COLD, 38, 260)
    f.circle(X(-273.15), 290, 12, HOT, WHITE, 3)
    f.line(X(-273.15), 290, X(-273.15), 100, HOT, 3, "8 7")
    f.tex(X(-273.15), 70, r"{-}273{,}15", "middle", HOT, 40, 220)
    return crop(f.svg(), -20, 30, 630, 385)


def steps():
    f = Fig("kal313-steps", 500, "Menetelmän neljä vaihetta samassa kuvassa: 1 mittaukset, 2 suora, 3 jatke nollapaineeseen, 4 epävarmuusväli.", size=36)
    _whole(f, False, 38)
    _extrap(f, STEEP, COLD, 3); _extrap(f, SHALLOW, HOT, 3); _extrap(f, BEST, INK, 4); _measured(f, 7)
    a, b = wx(-SHALLOW[0] / SHALLOW[1]), wx(-STEEP[0] / STEEP[1])
    f.path(f"M{n(a)},418 V434 H{n(b)} V418", "none", INK, 3)
    for num, x, y in (("1", wx(105), 100), ("2", wx(-55), 165), ("3", wx(-215), 290), ("4", (a + b) / 2, 472)):
        f.circle(x, y, 27, INK)
        f.tex(x, y, num, "middle", WHITE, 36, 40)
    return crop(f.svg(), 60, 0, 540, 505)


def thermometer():
    """The page's figure with wider label boxes, so the enlarged labels stay on one line."""
    spec = importlib.util.spec_from_file_location("fy313_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.thermometer()

    def wide(m):
        x, w, body = float(m[1]), float(m[3]), m[4]
        if "painemittari" in body: x, w = x - 60, w + 120
        elif "vesihaude" in body or "ilma" in body: w += 130
        return f'<foreignObject x="{x:g}" y="{m[2]}" width="{w:g}"{body}</foreignObject>'
    svg = re.sub(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(.*?)</foreignObject>', wide, svg, flags=re.S)
    return crop(svg, 45, 30, 650, 345)


def _option(fid, label, draw):
    f = Fig(fid, 345, label, width=300, size=38)
    f.arrow(14, 270, 294, 270, INK, 4, 16)
    f.arrow(190, 270, 190, 20, INK, 4, 16)
    f.tex(176, 30, "p", "end", INK, 40, 40)
    f.tex(292, 312, r"\theta", "end", INK, 40, 40)
    f.tex(190, 312, r"0\,{}^\circ\text{C}", "middle", INK, 34, 100)
    draw(f)
    return f.svg()


def opt_a():
    return _option("kal313-oa", "Suora, jonka jatke osuu nollapaineeseen lämpötilassa 0 °C.",
                   lambda f: (_line(f, 190, 270, 207, 236, COLD, 7, "3 12"), _line(f, 207, 236, 272, 106, COLD, 7)))


def opt_b():
    return _option("kal313-ob", "Suora, jonka jatke osuu nollapaineeseen selvästi alle 0 °C:ssa.",
                   lambda f: (_line(f, 40, 270, 205, 142, COLD, 6, "12 10"), _line(f, 205, 142, 272, 90, COLD, 7)))


def opt_c():
    return _option("kal313-oc", "Käyrä, joka loivenee kylmemmässä ja lähestyy nollaa saavuttamatta sitä.",
                   lambda f: (f.path("M205,162 C160,215 110,252 22,260", "none", COLD, 6, 'stroke-dasharray="12 10"'),
                              f.path("M205,162 C228,135 248,115 272,90", "none", COLD, 7)))


def opt_d():
    return _option("kal313-od", "Käyrä, joka kylmemmässä tasaantuu vakiopaineeseen.",
                   lambda f: (f.path("M205,155 C180,178 160,188 120,188 H22", "none", COLD, 6, 'stroke-dasharray="12 10"'),
                              f.path("M205,155 C228,134 248,114 272,90", "none", COLD, 7)))


def _page():
    spec = importlib.util.spec_from_file_location("fy33_page_bg", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _no_wall(svg):
    """Without the white wall painted behind the picture (teacher B 825)."""
    svg, n = re.subn(r'<rect x="0" y="0" width="1200" height="600" fill="#ffffff"[^>]*/>', "", svg)
    assert n == 1
    return svg


def _snow(svg):
    """Snow and the foot of the sky in a light blue instead of white (teacher B 825)."""
    svg = svg.replace('stop-color="#ffffff"', 'stop-color="#cfe3f7"')
    svg, n = re.subn(r'(<path d="M0,(?:250|300) [^"]*" fill=)"#ffffff"', r'\1"#dbe9f7"', svg)
    assert n >= 1
    return svg


def lab():
    return _no_wall(_page().hero())


FIGURES = {"lab": lab, "title": title, "two-lines": two_lines_fit, "read": read_points, "extrapolation": extrapolation,
           "formula": formula, "far": how_far, "measured": whole_clean, "lines": lines_exact, "fan": fan, "interval": interval,
           "steps": steps, "thermometer": thermometer, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("extrapolation", (0, 0, 8, 0)), ("two-lines", (0, 0, 0, 8)), ("lines", (0, 0, 0, 10))):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
