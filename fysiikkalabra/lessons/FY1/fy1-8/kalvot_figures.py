"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, HEAT, GOOD, GOOD_LIGHT, RULE, IRON, SAND_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy18_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def setup():
    f = Fig("kal-setup", 430, "Leluauto ajaa lähtöviivalta maaliviivalle; matka s on muutettava muuttuja ja sekuntikellolla mitattu aika t mitattava muuttuja.", size=34)
    f.line(20, 230, 580, 230, INK, 4)
    for x in (80, 500): f.line(x, 120, x, 230, INK, 4, "10 8")
    f.path("M500,70 h60 v40 h-60 Z", WHITE, INK, 3)
    for i in range(3):
        for j in range(2):
            if (i + j) % 2 == 0: f.rect(500 + i * 20, 70 + j * 20, 20, 20, INK, None, 0, 0)
    f.path("M100,190 h80 l-6,24 h-68 Z", HEAT, INK, 3)
    f.circle(116, 218, 14, INK); f.circle(164, 218, 14, INK)
    f.arrow(200, 190, 290, 190, COLD, 6, 22)
    f.tex(245, 155, "v", "middle", COLD, 40, 60)
    f.line(80, 290, 500, 290, INK, 3); f.line(80, 274, 80, 306, INK, 3); f.line(500, 274, 500, 306, INK, 3)
    f.tex(290, 334, r"\text{matka } s\text{: muutettava}", "middle", INK, 34, 420)
    f.circle(330, 90, 52, WHITE, INK, 5); f.rect(318, 20, 24, 18, INK, None, 0, 4)
    f.line(330, 90, 330, 52, INK, 5); f.line(330, 90, 360, 108, HEAT, 5); f.circle(330, 90, 6, INK)
    f.tex(300, 394, r"\text{aika } t\text{: mitattava}", "middle", INK, 34, 420)
    return f.svg()


def uncertainty():
    f = Fig("kal-eps", 500, "Suhteellinen epävarmuus ajan funktiona, kun ajan epävarmuus on 0,2 s: 1 s antaa 20 %, 4 s antaa 5,0 % ja 10 s antaa 2,0 %.", size=32)
    a = _Ax(f, (0, 11), (0, 25), [2, 4, 6, 8, 10], [5, 10, 15, 20], r"t\ (\text{s})", r"\varepsilon\ (\%)", h=500)
    f.rect(a.X(4), a.Y(5), a.X(11) - a.X(4), a.Y(0) - a.Y(5), GOOD_LIGHT, None, 0, 0)
    pts = [(t / 10, 20 / (t / 10)) for t in range(8, 111, 2)]
    a.line(pts, INK, 4)
    a.points([(1, 20), (4, 5), (10, 2)])
    f.tex(a.X(1) + 16, a.Y(21), r"20\,\%", "start", INK, 32, 110, True)
    f.tex(a.X(4) + 6, a.Y(8.6), r"5{,}0\,\%", "start", INK, 32, 130, True)
    f.tex(a.X(10), a.Y(8.6), r"2{,}0\,\%", "middle", INK, 32, 130, True)
    return f.svg()


FIGURES = {"title": title, "setup": setup, "uncertainty": uncertainty}
