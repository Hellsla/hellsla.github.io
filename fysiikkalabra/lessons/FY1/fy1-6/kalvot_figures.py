"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, HEAT, GOOD, RULE, IRON


def _page():
    spec = importlib.util.spec_from_file_location("fy16_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def free_fall():
    f = Fig("kal-fall", 600, "Pallo putoaa levosta: paikat hetkillä 0, 1, 2 ja 3 s mittakaavassa (0; 4,9; 19,6 ja 44,1 m). "
            "Nopeusnuolet ovat 0; 9,81; 19,6 ja 29,4 m/s.", size=34)
    Y = lambda d: 40 + d * 9.4
    f.line(180, Y(0), 180, Y(48), INK, 4)
    for d, t, dist, v in ((0, "0", "0", None), (4.9, "1", "4{,}9", "9{,}81"), (19.6, "2", "19{,}6", "19{,}6"), (44.1, "3", "44{,}1", "29{,}4")):
        y = Y(d)
        f.line(168, y, 192, y, INK, 4)
        f.tex(150, y, rf"{dist}\,\text{{m}}", "end", INK, 32, 150)
        f.circle(260, y, 16, IRON, INK, 3)
        f.tex(300, y, rf"t = {t}\,\text{{s}}", "start", INK, 32, 130)
        if v: f.tex(440, y, rf"{v}\,\text{{m/s}}", "start", COLD, 32, 160)
        else: f.tex(440, y, r"0\,\text{m/s}", "start", COLD, 32, 160)
    return f.svg()


def same_fall():
    f = Fig("kal-same", 520, "Kaksi teräspalloa, 1 kg ja 5 kg, putoavat ilman ilmanvastusta yhtä aikaa: ne ovat joka hetki samalla korkeudella.", size=34)
    for y, t in ((90, "0"), (200, "1"), (420, "2")):
        f.line(60, y, 560, y, RULE, 3, "10 8")
        f.tex(20, y, rf"{t}\,\text{{s}}", "start", INK, 34, 70)
        f.circle(220, y, 20, IRON, INK, 3); f.circle(420, y, 34, IRON, INK, 3)
    f.tex(220, 34, r"1\,\text{kg}", "middle", INK, 34, 120); f.tex(420, 34, r"5\,\text{kg}", "middle", INK, 34, 120)
    return f.svg()


def vt():
    f = Fig("kal-vt", 500, "(t, v)-kuvaaja: suora origosta; pisteet 9,81 m/s (1 s), 19,6 m/s (2 s), 29,4 m/s (3 s) ja 39,2 m/s (4 s).", size=32)
    a = _Ax(f, (0, 5), (0, 50), [1, 2, 3, 4], [10, 20, 30, 40], r"t\ (\text{s})", r"v\ (\text{m/s})", h=500)
    a.line([(0, 0), (4.7, 46.1)], INK, 4)
    a.line([(1, 9.81), (3, 9.81), (3, 29.4)], MUTED, 3, "8 6")
    a.points([(1, 9.81), (2, 19.6), (3, 29.4), (4, 39.2)])
    f.tex(a.X(2), a.Y(9.81) + 30, r"\Delta t = 2{,}0\,\text{s}", "middle", INK, 30, 190, True)
    f.tex(a.X(3) + 16, a.Y(17), r"\Delta v = 19{,}6\,\text{m/s}", "start", INK, 30, 250, True)
    return f.svg()


FIGURES = {"title": title, "free-fall": free_fall, "same-fall": same_fall, "vt": vt}
