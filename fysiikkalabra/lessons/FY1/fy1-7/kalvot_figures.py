"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, GOOD, RULE, ALUMINIUM, IRON, SAND_LIGHT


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


def title():
    """The page's opening illustration."""
    return _page().hero()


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
    a = _Ax(f, (0, 34), (0, 200), [5, 10, 20, 30], [50, 100, 150, 200], r"V\ (\text{cm}^3)", r"m\ (\text{g})", h=500)
    a.line([(0, 0), (24, 24)], COLD, 5)
    a.line([(0, 0), (24, 64.8)], HEAT, 5)
    a.line([(0, 0), (24, 188.9)], IRON, 5)
    a.line([(10, 78.7), (20, 78.7), (20, 157.4)], MUTED, 3, "8 6")
    f.tex(a.X(24.6), a.Y(188), r"\text{rauta}", "start", INK, 32, 120, True)
    f.tex(a.X(24.6), a.Y(65), r"\text{alumiini}", "start", HEAT, 32, 150, True)
    f.tex(a.X(24.6), a.Y(24), r"\text{vesi}", "start", COLD, 32, 100, True)
    f.tex(a.X(15), a.Y(78.7) + 30, r"\Delta V = 10\,\text{cm}^3", "middle", INK, 28, 210, True)
    f.tex(a.X(20) + 14, a.Y(118), r"\Delta m \approx 79\,\text{g}", "start", INK, 28, 200, True)
    return f.svg()


def container():
    f = Fig("kal-offset", 500, "Nestettä astiassa: kokonaismassa tilavuuden funktiona on suora, joka leikkaa pystyakselin tyhjän astian massan m₀ kohdalla.", size=32)
    a = _Ax(f, (0, 100), (0, 140), [20, 40, 60, 80], [45, 90, 135], r"V\ (\text{cm}^3)", r"m_\text{yht}\ (\text{g})", h=500)
    a.line([(0, 45), (95, 140)], INK, 4)
    f.circle(a.X(0), a.Y(45), 10, HEAT, WHITE, 2)
    f.tex(a.X(0) + 18, a.Y(45) + 30, r"m_0", "start", HEAT, 36, 70)
    return f.svg()


def displacement():
    f = Fig("kal-disp", 540, "Vedensiirtymä: vasemmassa mittalasissa vesi yltää merkkiin 40 ml, oikeassa kivi on upotettu ja vesi yltää merkkiin 70 ml.", size=34)
    Y = lambda v: 430 - v * 4
    for x, v, stone in ((90, 40, False), (380, 70, True)):
        f.rect(x, Y(v), 120, 430 - Y(v), COLD_LIGHT, None, 0, 0)
        f.line(x, Y(v), x + 120, Y(v), COLD, 5)
        if stone: f.path(f"M{x + 30},428 q-14,-34 16,-52 q30,-20 46,6 q18,22 -2,46 Z", IRON, INK, 3)
        f.path(f"M{x},{Y(90)} V430 H{x + 120} V{Y(90)}", stroke=INK, w=4)
        for t in range(10, 90, 10): f.line(x, Y(t), x + 18, Y(t), INK, 2)
        f.tex(x + 60, 474, (rf"V_1 = {v}\,\text{{ml}}" if v == 40 else rf"V_2 = {v}\,\text{{ml}}"), "middle", INK, 34, 260)
    f.arrow(240, 260, 350, 260, MUTED, 5, 20)
    f.tex(295, 34, r"V = 30\,\text{ml} = 30\,\text{cm}^3", "middle", INK, 36, 420)
    f.tex(295, 522, r"\text{periaatekuva}", "middle", MUTED, 28, 200)
    return f.svg()


def bar():
    f = Fig("kal-bar", 380, "Rautapalkki, jonka pituus on 1,20 m ja neliön muotoisen poikkileikkauksen sivu 4,0 cm. Ei mittakaavassa.", size=34)
    f.path("M40,150 l60,-50 h460 l-60,50 Z", IRON, INK, 3)
    f.path("M500,150 l60,-50 v80 l-60,50 Z", IRON, INK, 3)
    f.rect(40, 150, 460, 80, IRON, INK, 3, 0)
    f.line(40, 270, 500, 270, INK, 3); f.line(40, 256, 40, 284, INK, 3); f.line(500, 256, 500, 284, INK, 3)
    f.tex(270, 310, r"L = 1{,}20\,\text{m}", "middle", INK, 36, 280)
    f.tex(470, 54, r"a = 4{,}0\,\text{cm}", "middle", INK, 36, 260)
    f.tex(270, 350, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 300)
    return f.svg()


FIGURES = {"title": title, "cubes": cubes, "cubes-mass": cubes_mass, "graph": graph, "container": container,
           "displacement": displacement, "bar": bar}
