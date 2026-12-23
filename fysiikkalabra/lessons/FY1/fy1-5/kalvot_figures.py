"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, HEAT, GOOD, RULE, SAND_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy15_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def motion():
    f = Fig("kal-motion", 440, "Sama kärry viitenä peräkkäisenä hetkenä 0–4 s. Välit ovat yhtä pitkät: yhtä pitkissä ajoissa yhtä pitkät matkat.", size=34)
    page = _page(); ground = 190
    f.line(10, ground, 590, ground, INK, 4)
    xs = [62 + 119 * i for i in range(5)]
    for i, x in enumerate(xs):
        page.cart(f, x, ground)
        f.line(x, ground, x, ground + 14, INK, 3)
        f.tex(x, ground + 46, rf"{i}\,\text{{s}}", "middle", INK, 34, 80)
    for a, b in zip(xs, xs[1:]):
        f.path(f"M{a},{ground + 86} V{ground + 106} H{b} V{ground + 86}", stroke=MUTED, w=4)
        f.tex((a + b) / 2, ground + 150, r"\Delta s", "middle", INK, 36, 100)
    f.arrow(xs[0], 100, xs[0] + 110, 100, COLD, 6, 22)
    f.tex(xs[0] + 55, 62, "v", "middle", COLD, 42, 60)
    return f.svg()


def graph():
    f = Fig("kal-graph", 470, "(t, s)-kuvaaja: kaksi tasaista liikettä nopeudella 3 m/s. Toinen lähtee paikasta 0 ja toinen paikasta 5 m; suorat ovat yhdensuuntaiset.", size=32)
    a = _Ax(f, (0, 5), (0, 20), [1, 2, 3, 4], [5, 10, 15], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 0), (4.8, 14.4)], COLD, 5)
    a.line([(0, 5), (4.8, 19.4)], HEAT, 5)
    a.line([(2, 6), (4, 6), (4, 12)], MUTED, 3, "8 6")
    f.tex(a.X(3), a.Y(6) + 28, r"\Delta t = 2\,\text{s}", "middle", INK, 32, 190, True)
    f.tex(a.X(4) + 12, a.Y(8.6), r"\Delta s = 6\,\text{m}", "start", INK, 30, 170, True)
    f.circle(a.X(0), a.Y(5), 10, HEAT, WHITE, 2)
    f.tex(a.X(0) + 14, a.Y(3.7), r"s_0", "start", HEAT, 34, 60)
    return f.svg()


def walker():
    f = Fig("kal-walker", 470, "Kävelijän paikka ajan funktiona: suora laskee pisteestä (0 s; 12 m) pisteeseen (4 s; 4 m).", size=32)
    a = _Ax(f, (0, 5), (0, 14), [1, 2, 3, 4], [4, 8, 12], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 12), (4, 4)], COLD, 5)
    a.points([(0, 12), (4, 4)])
    return f.svg()


def proportion():
    f = Fig("kal-s0", 470, "Kärry alussa paikassa 6 m, nopeus 2 m/s: hetkellä 2 s paikka on 10 m ja hetkellä 4 s paikka 14 m.", size=32)
    a = _Ax(f, (0, 5), (0, 18), [1, 2, 3, 4], [6, 10, 14], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 6), (4.8, 15.6)], COLD, 5)
    a.line([(2, 10), (2, 0)], MUTED, 3, "8 6"); a.line([(4, 14), (4, 0)], MUTED, 3, "8 6")
    a.points([(0, 6), (2, 10), (4, 14)])
    return f.svg()


def voyager():
    f = Fig("kal-voy", 420, "Aurinko, Maan rata ja Voyager 2 kaukana Auringosta. Etäisyydet eivät ole mittakaavassa.", size=34)
    f.circle(80, 210, 34, HEAT, WHITE, 2)
    f.circle(80, 210, 66, "none", MUTED, 3)
    f.circle(146, 210, 11, COLD, WHITE, 2)
    f.line(114, 210, 476, 210, INK, 4, "12 9")
    f.path("M505,190 h40 v40 h-40 Z", SAND_LIGHT, INK, 3)
    f.path("M505,196 q-26,14 0,28 Z", WHITE, INK, 3)
    f.line(545, 222, 578, 252, INK, 3)
    f.tex(80, 110, r"\text{Aurinko}", "middle", INK, 34, 180)
    f.tex(146, 320, r"\text{Maan rata}", "middle", INK, 34, 220)
    f.tex(505, 150, r"\text{Voyager 2}", "middle", INK, 34, 220)
    f.tex(330, 258, r"s \approx 144{,}9\,\text{AU}", "middle", INK, 34, 260)
    f.tex(300, 388, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 300)
    return f.svg()


FIGURES = {"title": title, "motion": motion, "graph": graph, "walker": walker, "s0": proportion, "voyager": voyager}
