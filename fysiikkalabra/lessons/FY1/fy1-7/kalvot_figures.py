"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
import pathlib
import importlib.util
from figlib import RULE_LIGHT, Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, GOOD, RULE, ALUMINIUM, IRON, SAND_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy17_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


class _Ax:
    """Axes with large labels in a 600-wide figure."""

    def __init__(self, f, x, y, xt, yt, xl, yl, h=470, x0=100, x1=540, y1=70):
        self.f, self.x, self.y, self.x0, self.x1, self.y0, self.y1 = f, x, y, x0, x1, h - 90, y1
        for v in xt:
            f.line(self.X(v), self.y0, self.X(v), y1, RULE, 2)
            f.tex(self.X(v), self.y0 + 30, _num(v), "middle", INK, 30, 80)
        for v in yt:
            f.line(x0, self.Y(v), x1, self.Y(v), RULE, 2)
            f.tex(x0 - 14, self.Y(v), _num(v), "end", INK, 30, 70)
        f.arrow(x0, self.y0, x1 + 40, self.y0, INK, 4, 18)
        f.arrow(x0, self.y0, x0, y1 - 36, INK, 4, 18)
        f.tex(x1 + 40, self.y0 + 66, xl, "end", INK, 32, 200)
        f.tex(x0 + 18, y1 - 40, yl, "start", INK, 32, 240)

    def X(self, v): return self.x0 + (v - self.x[0]) / (self.x[1] - self.x[0]) * (self.x1 - self.x0)

    def Y(self, v): return self.y0 - (v - self.y[0]) / (self.y[1] - self.y[0]) * (self.y0 - self.y1)

    def line(self, pts, col=INK, w=4, dash=None):
        for (a, b), (c, d) in zip(pts, pts[1:]):
            self.f.line(self.X(a), self.Y(b), self.X(c), self.Y(d), col, w, dash)

    def points(self, pts, col=COLD):
        for a, b in pts: self.f.circle(self.X(a), self.Y(b), 10, col, WHITE, 2)


def _num(v): return f"{v:g}".replace(".", "{,}")


def _wall(top):
    """The hero's tiled wall (herolib.tiles, 75 units) continued upwards above the illustration."""
    d = "".join(f"M{x},0V{top}" for x in range(0, 1201, 75)) + "".join(f"M0,{y}H1200" for y in range(top - 75, 0, -75))
    return f'<path d="{d}" fill="none" stroke="{RULE_LIGHT}" stroke-width="2"/>'


def title():
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")].replace('height="430" fill="#ffffff"', 'height="430" fill="none"')
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}>'
            f'<rect y="697" width="1200" height="437" fill="#e3dccb"/>{_wall(267)}<svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="visible">{body}</svg></svg>')


def _cubes(fid, label, masses, names=True):
    f = Fig(fid, 420, label, size=34)
    for x, name, col, m in ((30, "mänty", SAND_LIGHT, r"5{,}0\,\text{g}"), (230, "alumiini", ALUMINIUM, r"27\,\text{g}"), (430, "rauta", IRON, r"79\,\text{g}")):
        f.path(f"M{x},140 l40,-40 h120 l-40,40 Z", col, INK, 3)
        f.path(f"M{x + 120},140 l40,-40 v120 l-40,40 Z", col, INK, 3)
        f.rect(x, 140, 120, 120, col, INK, 3, 0)
        if names: f.tex(x + 70, 320, rf"\text{{{name}}}", "middle", INK, 34, 190)
        if masses: f.tex(x + 70, 374, m, "middle", INK, 36, 160)
    f.tex(300, 40, r"\text{kukin } 10\,\text{cm}^3", "middle", INK, 34, 320)
    return f.svg()


def cubes():
    return _cubes("kal-cubes", "Kolme yhtä suurta mutta eriväristä kuutiota, kunkin tilavuus 10 cm³.", False, False)


def cubes_mass():
    return _cubes("kal-cubes-m", "Kolmen samankokoisen kuution massat: mänty 5,0 g, alumiini 27 g ja rauta 79 g.", True)


def graph():
    f = Fig("kal-mv", 500, "Massa tilavuuden funktiona: vesi 1,00, alumiini 2,70 ja rauta 7,87 g/cm³ antavat origon kautta kulkevat suorat; mitä jyrkempi suora, sitä suurempi tiheys.", size=32)
    a = _Ax(f, (0, 34), (0, 200), [10, 20, 30], [50, 100, 150, 200], r"V\ (\text{cm}^3)", r"m\ (\text{g})", h=500)
    a.line([(0, 0), (24, 24)], COLD, 5)
    a.line([(0, 0), (24, 64.8)], HEAT, 5)
    a.line([(0, 0), (24, 188.9)], IRON, 5)
    a.line([(10, 78.7), (20, 78.7), (20, 157.4)], MUTED, 3, "8 6")
    f.tex(a.X(24.6), a.Y(188), r"\text{rauta}", "start", INK, 32, 120, True)
    f.tex(a.X(24.6), a.Y(65), r"\text{alumiini}", "start", HEAT, 32, 150, True)
    f.tex(a.X(24.6), a.Y(24), r"\text{vesi}", "start", COLD, 32, 100, True)
    f.tex(a.X(15), a.Y(78.7) + 30, r"\Delta V", "middle", INK, 30, 56, True)
    f.tex(a.X(20) + 14, a.Y(118), r"\Delta m", "start", INK, 30, 70, True)
    return f.svg()


def container(staged=False):
    f = Fig("kal-offset", 500, "Nestettä astiassa: kokonaismassa tilavuuden funktiona on suora, joka leikkaa pystyakselin tyhjän astian massan m₀ kohdalla.", size=32)
    a = _Ax(f, (0, 100), (0, 140), [20, 40, 60, 80], [45, 90, 135], r"V\ (\text{cm}^3)", r"m_\text{yht}\ (\text{g})", h=500)
    a.line([(0, 45), (95, 140)], INK, 4)
    f.circle(a.X(0), a.Y(45), 10, HEAT, WHITE, 2)
    mass = lambda: f.tex(a.X(0) + 18, a.Y(45) + 30, r"m_0", "start", HEAT, 36, 70)
    _step(f, "g1", mass) if staged else mass()
    f.tex(a.X(0) - 14, a.Y(0), r"0", "end", INK, 30, 40)
    return f.svg()


def displacement():
    f = Fig("kal-disp", 540, "Vedensiirtymä: vasemmassa mittalasissa vesi yltää merkkiin 40 ml, oikeassa kivi on upotettu ja vesi yltää merkkiin 60 ml.", size=34)
    Y = lambda v: 430 - v * 4
    for x, v, stone in ((90, 40, False), (380, 60, True)):
        f.rect(x, Y(v), 120, 430 - Y(v), COLD_LIGHT, None, 0, 0)
        f.line(x, Y(v), x + 120, Y(v), COLD, 5)
        if stone: f.path(f"M{x + 12},428 q-10,-90 12,-140 q18,-45 48,-42 q32,4 38,60 q8,60 -4,122 Z", IRON, INK, 3)
        f.path(f"M{x},{Y(90)} V430 H{x + 120} V{Y(90)}", stroke=INK, w=4)
        for t in range(10, 90, 10): f.line(x, Y(t), x + 18, Y(t), INK, 2)
        f.tex(x + 60, 474, (rf"V_1 = {v}\,\text{{ml}}" if v == 40 else rf"V_2 = {v}\,\text{{ml}}"), "middle", INK, 34, 260)
    f.arrow(240, 260, 350, 260, MUTED, 5, 20)
    f.tex(295, 34, r"V = 20\,\text{ml} = 20\,\text{cm}^3", "middle", INK, 36, 420)
    f.tex(295, 522, r"\text{periaatekuva}", "middle", MUTED, 28, 200)
    return f.svg()


def bar():
    f = Fig("kal-bar", 380, "Rautapalkki, jonka pituus on 1,20 m ja neliön muotoisen poikkileikkauksen sivu 4,0 cm. Ei mittakaavassa.", size=34)
    f.path("M20,150 l60,-50 h300 l-60,50 Z", IRON, INK, 3)
    f.path("M320,150 l60,-50 v80 l-60,50 Z", IRON, INK, 3)
    f.rect(20, 150, 300, 80, IRON, INK, 3, 0)
    f.line(20, 270, 320, 270, INK, 3); f.line(20, 256, 20, 284, INK, 3); f.line(320, 256, 320, 284, INK, 3)
    f.tex(170, 310, r"L = 1{,}20\,\text{m}", "middle", INK, 36, 280)
    f.tex(388, 140, r"a = 4{,}0\,\text{cm}", "start", INK, 29, 172)
    f.tex(170, 350, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 300)
    return f.svg()


FIGURES = {"title": title, "cubes": cubes, "cubes-mass": cubes_mass, "graph": graph, "container": container,
           "displacement": displacement, "bar": bar}


# --- figures for slides that had only text (teacher 2026-12-23: at most two slides without a picture per chapter)
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, GOOD, GOOD_LIGHT, RULE, IRON, ALUMINIUM, SAND_LIGHT


def _t(f, x, y, s, col=INK, size=34, w=300, anchor="middle"):
    """Plain words as a label."""
    f.tex(x, y, r"\text{%s}" % s, anchor, col, size, w)


def _m(f, x, y, tex, col=INK, size=34, w=300, anchor="middle"):
    f.tex(x, y, tex, anchor, col, size, w)


def _watch(f, x, y, r=50, deg=120):
    import math
    f.circle(x, y, r, WHITE, INK, 4); f.rect(x - 9, y - r - 16, 18, 14, INK, None, 0, 3)
    f.line(x, y, x, y - r + 12, INK, 4)
    f.line(x, y, x + (r - 16) * math.sin(math.radians(deg)), y - (r - 16) * math.cos(math.radians(deg)), HEAT, 4)
    f.circle(x, y, 5, INK)


def _dots(f, y, lo, hi, values, col=COLD, step=None, fmt=None, x0=40, x1=560, r=11):
    """A value axis from lo to hi with one dot per value; X is returned for more marks."""
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.arrow(x0 - 20, y, x1 + 30, y, INK, 4, 16)
    if step:
        v = lo
        while v <= hi + 1e-9:
            f.line(X(v), y - 8, X(v), y + 8, INK, 3)
            _m(f, X(v), y + 40, (fmt or "{:g}").format(v).replace(".", "{,}"), INK, 30, 100)
            v += step
    seen = {}
    for v in values:
        k = seen.get(round(v, 3), 0); seen[round(v, 3)] = k + 1
        f.circle(X(v), y - 2 * r * k - r, r, col, WHITE, 2)
    return X


def _ruler(f, x, y, w, n, h=46, labels=()):
    f.rect(x, y, w, h, SAND_LIGHT, INK, 3, 4)
    for i in range(n + 1):
        xi = x + i * w / n
        f.line(xi, y, xi, y + (h * 0.55 if i % 5 == 0 else h * 0.32), INK, 2)
    for frac, s in labels:
        _m(f, x + frac * w, y + h + 30, s, INK, 30, 200)


def m_rho_v():
    f = Fig("kal-mrv", 420, "Kuutio, jonka massa on m ja tilavuus V; tiheys on massa jaettuna tilavuudella.", size=34)
    f.path("M160,140 l60,-60 h160 l-60,60 Z", ALUMINIUM, INK, 4); f.path("M320,140 l60,-60 v160 l-60,60 Z", ALUMINIUM, INK, 4)
    f.rect(160, 140, 160, 160, ALUMINIUM, INK, 4, 0)
    _m(f, 90, 220, r"m", INK, 56, 80); _m(f, 440, 220, r"V", INK, 56, 80)
    _m(f, 290, 380, r"\rho = m : V", INK, 42, 360)
    return f.svg()


def units():
    f = Fig("kal-units", 440, "Pieni 1 cm³ kuutio ja suuri 1 dm³ kuutio: 1000 kertaa 1 cm³ on 1 dm³.", size=34)
    f.path("M250,140 l50,-50 h200 l-50,50 Z", COLD_LIGHT, COLD, 4); f.path("M450,140 l50,-50 v200 l-50,50 Z", COLD_LIGHT, COLD, 4)
    f.rect(250, 140, 200, 200, COLD_LIGHT, COLD, 4, 0)
    f.path("M70,320 l6,-6 h20 l-6,6 Z", HEAT, INK, 2); f.path("M90,320 l6,-6 v20 l-6,6 Z", HEAT, INK, 2); f.rect(70, 320, 20, 20, HEAT, INK, 2, 0)
    _m(f, 85, 390, r"1\,\text{cm}^3", INK, 34, 160); _m(f, 350, 390, r"1\,\text{dm}^3 = 1\,\text{L}", INK, 34, 320)
    _m(f, 300, 40, r"1000 \cdot 1\,\text{cm}^3 = 1\,\text{dm}^3", HEAT, 36, 520)
    return f.svg()


def densities():
    f = Fig("kal-dens", 550, "Tiheyksien pylväät yksikössä kg/m³: mänty 500, vesi 1000, alumiini 2700, rauta 7870, kulta 19 300.", size=34)
    for i, (name, v, col) in enumerate((("mänty (noin)", 500, SAND_LIGHT), ("vesi", 1000, COLD_LIGHT), ("alumiini", 2700, ALUMINIUM), ("rauta", 7870, IRON), ("kulta", 19300, HEAT_LIGHT))):
        y = 30 + i * 96
        _t(f, 205, y + 34, name, INK, 30, 205, "end")
        f.rect(218, y + 8, max(8, v * 260 / 19300), 52, col, INK, 3, 4)
        _m(f, 228 + v * 260 / 19300, y + 34, (f"{v:,}".replace(",", r"\,") if v >= 10000 else str(v)), INK, 30, 130, "start")
    _t(f, 360, 512, "tiheys (kg/m³)", MUTED, 30, 320)
    return f.svg()


def two_sizes():
    f = Fig("kal-two-sizes", 400, "Pieni ja suuri rautakuutio: massa on erisuuri, tiheys sama.", size=34)
    for x, s in ((60, 90), (310, 180)):
        d = s // 3
        f.path(f"M{x},{300 - s} l{d},-{d} h{s} l-{d},{d} Z", IRON, INK, 3); f.path(f"M{x + s},{300 - s} l{d},-{d} v{s} l-{d},{d} Z", IRON, INK, 3)
        f.rect(x, 300 - s, s, s, IRON, INK, 3, 0)
    _t(f, 120, 370, "pieni", INK, 36, 180); _t(f, 420, 370, "suuri", INK, 36, 180)
    return f.svg()


FIGURES.update({"m-rho-v": m_rho_v, "units": units, "densities": densities, "two-sizes": two_sizes})


def graph3():
    f = Fig("kal-mv3", 500, "Massa tilavuuden funktiona raudalle, alumiinille ja vedelle. Raudan suoralla tilavuuden kolminkertaistuessa 5:stä 15 cm³:iin massa kolminkertaistuu 39 g:sta 118 g:aan.", size=32)
    a = _Ax(f, (0, 34), (0, 200), [5, 10, 15, 20, 25, 30], [50, 100, 150, 200], r"V\ (\text{cm}^3)", r"m\ (\text{g})", h=500)
    a.line([(0, 0), (24, 24)], COLD, 5)
    a.line([(0, 0), (24, 64.8)], HEAT, 5)
    a.line([(0, 0), (24, 188.9)], IRON, 5)
    a.points([(5, 39.35), (15, 118.05)], IRON)
    f.tex(a.X(24.6), a.Y(188), r"\text{rauta}", "start", INK, 32, 120, True)
    f.tex(a.X(24.6), a.Y(65), r"\text{alumiini}", "start", HEAT, 32, 150, True)
    f.tex(a.X(24.6), a.Y(24), r"\text{vesi}", "start", COLD, 32, 100, True)
    return f.svg()


FIGURES.update({"graph3": graph3})


def _step(f, key, draw):
    """Draw inside a group that appears together with the blocks of the same step ("f": key)."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def triple():
    f = Fig("kal-triple", 500, "Kaksi samasta aineesta tehtyä kuutiota: pienen tilavuus on V ja massa m, ison tilavuus 3V.", size=34)
    for x, s in ((60, 100), (330, 144)):
        y, d = 320 - s, s / 3
        f.path(f"M{x},{y} l{d},{-d} h{s} l{-d},{d} Z", ALUMINIUM, INK, 3)
        f.path(f"M{x + s},{y} l{d},{-d} v{s} l{-d},{d} Z", ALUMINIUM, INK, 3)
        f.rect(x, y, s, s, ALUMINIUM, INK, 3, 0)
    f.tex(110, 370, r"V", "middle", INK, 36, 100); f.tex(402, 370, r"3V", "middle", INK, 36, 100)
    f.tex(110, 420, r"m", "middle", INK, 36, 100)
    _step(f, "g1", lambda: f.tex(402, 420, r"3m", "middle", HEAT, 36, 100))
    _step(f, "g2", lambda: f.tex(256, 468, r"\rho = \frac{m}{V} = \frac{3m}{3V}", "middle", GOOD, 36, 330))
    return f.svg()


FIGURES.update({"container-q": lambda: container(True), "triple": triple})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
