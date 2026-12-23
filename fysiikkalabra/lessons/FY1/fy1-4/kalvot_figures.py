"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, HEAT, GOOD, RULE


def _page():
    spec = importlib.util.spec_from_file_location("fy14_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def _cart(f, h=470):
    return _Ax(f, (0, 7), (0, 3.5), [1, 2, 3, 4, 5, 6], [1, 2, 3], r"t\ (\text{s})", r"s\ (\text{m})", h)


def title():
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}><rect width="1200" height="600" fill="#e9c98a"/>'
            f'<rect y="600" width="1200" height="534" fill="#e8c889"/><svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="visible">{body}</svg></svg>')


def points():
    f = Fig("kal-pts", 470, "Kärryn matka s ajan t funktiona: kuusi mittauspistettä, jotka eivät ole täsmälleen samalla suoralla.", size=32)
    a = _cart(f); a.points(_page().CART)
    return f.svg()


def parts():
    f = Fig("kal-parts", 470, "Kuvaajan osat: akselit, joiden päässä on suure ja yksikkö, tasavälinen asteikko ja mittauspisteet.", size=32)
    a = _cart(f); a.points(_page().CART)
    f.tex(130, a.y0 + 68, r"\text{suure ja yksikkö}", "start", HEAT, 30, 300)
    f.arrow(415, a.y0 + 68, 478, a.y0 + 68, HEAT, 3, 14)
    return f.svg()


def fit():
    f = Fig("kal-fit", 470, "Samat pisteet kahdella tavalla: murtoviiva seuraa myös mittausvirheitä (punainen katkoviiva), "
            "sovitettu suora kulkee pisteiden joukon keskeltä (musta).", size=32)
    a = _cart(f); cart = _page().CART
    a.line(cart, HEAT, 3, "10 8")
    a.line([(0, 0), (7, 3.5)], INK, 4)
    a.points(cart)
    f.line(248, 312, 288, 312, INK, 4); f.tex(298, 312, r"\text{sovitettu suora}", "start", INK, 30, 270, True)
    f.line(248, 352, 288, 352, HEAT, 3, "10 8"); f.tex(298, 352, r"\text{murtoviiva: ei näin}", "start", HEAT, 30, 296, True)
    return f.svg()


def proportion(staged=False):
    f = Fig("kal-prop", 470, "Kaksi suoraa: toinen kulkee origon kautta (suoraan verrannolliset suureet), toinen leikkaa pystyakselin kohdassa b.", size=32)
    a = _Ax(f, (0, 7), (0, 7), [2, 4, 6], [2, 4, 6], r"x", r"y")
    a.line([(0, 0), (6.5, 6.5)], COLD, 5)
    if staged: f.add('<g class="f" data-f="g1">')
    a.line([(0, 2), (6.5, 5.25)], HEAT, 5)
    f.circle(a.X(0), a.Y(2), 10, HEAT, WHITE, 2)
    f.tex(a.X(0) + 16, a.Y(2) - 28, r"b", "start", HEAT, 34, 40)
    f.tex(a.X(5.4), a.Y(3.4), r"b \ne 0", "middle", HEAT, 34, 120, True)
    if staged: f.add("</g>")
    f.tex(a.X(5.0), a.Y(6.35), r"b = 0", "end", COLD, 34, 120, True)
    return f.svg()


def range_():
    f = Fig("kal-interp", 470, "Suora on sovitettu pisteisiin ajan 1–6 s väliltä. Mitatulla alueella arviointi on interpolointia, "
            "alueen ulkopuolella suoran jatkaminen (katkoviiva) on ekstrapolointia.", size=32)
    a = _Ax(f, (0, 10), (0, 5), [2, 4, 6, 8], [1, 2, 3, 4], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(1, 0.5), (6, 3)], INK, 4)
    a.line([(6, 3), (9.6, 4.8)], HEAT, 4, "10 8")
    a.points(_page().CART)
    y = a.y0 - 22
    f.line(a.X(1), y, a.X(6), y, GOOD, 5); f.line(a.X(1), y - 12, a.X(1), y + 12, GOOD, 5); f.line(a.X(6), y - 12, a.X(6), y + 12, GOOD, 5)
    f.tex(a.X(6) + 14, a.y0 - 48, r"\text{interpolointi}", "start", GOOD, 30, 220, True)
    f.tex(a.X(8.3), a.Y(2.9), r"\text{ekstra-}", "middle", HEAT, 30, 150)
    f.tex(a.X(8.3), a.Y(2.4), r"\text{polointi}", "middle", HEAT, 30, 150)
    return f.svg()


def slope():
    f = Fig("kal-slope", 470, "Suora y = kx + b, k = 0,5 ja b = 1. Suoralta on valittu kaksi kaukana toisistaan olevaa pistettä "
            "P₁ = (2, 2) ja P₂ = (8, 5); kulmakolmion sivut ovat Δx = 6 ja Δy = 3.", size=32)
    a = _Ax(f, (0, 9), (0, 6), [2, 4, 6, 8], [1, 2, 3, 4, 5], r"x", r"y")
    a.line([(0, 1), (9, 5.5)], INK, 4)
    a.line([(2, 2), (8, 2), (8, 5)], MUTED, 3, "8 6")
    f.circle(a.X(0), a.Y(1), 10, HEAT, WHITE, 2)
    a.points([(2, 2), (8, 5)])
    f.tex(a.X(5), a.Y(2) + 28, r"\Delta x", "middle", INK, 34, 90, True)
    f.tex(a.X(8) + 14, a.Y(3.5), r"\Delta y", "start", INK, 34, 80)
    f.tex(a.X(0) + 20, a.Y(1) + 26, r"b", "start", HEAT, 34, 40)
    f.tex(a.X(2) - 10, a.Y(2) - 30, r"P_1", "end", COLD, 34, 60)
    f.tex(a.X(8) - 16, a.Y(5) - 26, r"P_2", "end", COLD, 34, 60)
    return f.svg()


def signs():
    f = Fig("kal-signs", 470, "Kaksi suoraa: nousevan suoran kulmakerroin on positiivinen, laskevan negatiivinen.", size=32)
    a = _Ax(f, (0, 7), (0, 7), [2, 4, 6], [2, 4, 6], r"x", r"y")
    a.line([(0, 1), (6.5, 6)], COLD, 5)
    a.line([(0, 6), (6.5, 1.5)], HEAT, 5)
    f.tex(a.X(5.0), a.Y(6.3), r"k > 0", "end", COLD, 34, 140, True)
    f.tex(a.X(4.4), a.Y(1.1), r"k < 0", "middle", HEAT, 34, 140, True)
    return f.svg()


def _kettle(fid, label, fitted):
    f = Fig(fid, 470, label, size=32)
    a = _Ax(f, (0, 6), (0, 70), [1, 2, 3, 4, 5], [20, 40, 60], r"t\ (\text{min})", r"T\ ({}^\circ\text{C})")
    data = _page().KETTLE
    if fitted:
        a.line([(0, 20), (6, 68)], INK, 4)
        _step(f, "v", lambda: a.line([(0, 40), (2.5, 40), (2.5, 0)], GOOD, 3, "8 6"))
    a.points(data)
    if fitted:
        for t, T, name, dx, dy in ((0, 20, "A", 18, 30), (5, 60, "B", 4, 36)):
            cx, cy = a.X(t), a.Y(T)
            f.line(cx - 13, cy - 13, cx + 13, cy + 13, HEAT, 5); f.line(cx - 13, cy + 13, cx + 13, cy - 13, HEAT, 5)
            f.tex(a.X(t) + dx, a.Y(T) + dy, name, "start", HEAT, 34, 40)
        _step(f, "v", lambda: f.tex(a.X(2.5) + 8, a.Y(6), r"2{,}5\,\text{min}", "start", GOOD, 30, 170, False))
    return f.svg()


def kettle():
    return _kettle("kal-kettle", "Veden lämpötila T ajan t funktiona: kuusi mittauspistettä minuutin välein.", False)


def kettle_fit():
    return _kettle("kal-kettle-fit", "Sovitettu suora, siltä luetut pisteet A = (0 min; 20 °C) ja B = (5,0 min; 60 °C) "
                   "sekä 40 °C:n saavuttaminen ajassa 2,5 min.", True)


def curve():
    f = Fig("kal-curve", 470, "Pisteet kaartuvat systemaattisesti suoran ympärillä: päiden pisteet ovat suoran yläpuolella ja keskikohdan pisteet alapuolella.", size=32)
    a = _Ax(f, (0, 7), (0, 7), [2, 4, 6], [2, 4, 6], r"x", r"y")
    a.line([(0, 1.8), (6.6, 4.5)], INK, 4)
    a.points([(0.5, 3.2), (1.5, 2.3), (2.6, 2.0), (3.6, 2.4), (4.6, 3.1), (5.6, 4.5), (6.4, 6.1)])
    return f.svg()


FIGURES = {"title": title, "points": points, "parts": parts, "fit": fit, "proportion": proportion, "interp": range_,
           "slope": slope, "signs": signs, "kettle": kettle, "kettle-fit": kettle_fit, "curve": curve}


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


def one_far():
    f = Fig("kal-far", 420, "Kuusi pistettä, joista viisi on suoralla ja yksi selvästi sivussa.", size=34)
    a = _Ax(f, (0, 7), (0, 3.5), [2, 4, 6], [1, 2, 3], r"x", r"y", h=420)
    a.line([(0, 0), (6.6, 3.3)], INK, 4)
    a.points([(1, 0.5), (2, 1.0), (3, 1.5), (5, 2.5), (6, 3.0)])
    f.circle(a.X(4), a.Y(0.6), 12, HOT, WHITE, 2); f.circle(a.X(4), a.Y(0.6), 26, "none", HOT, 4)
    return f.svg()


def two_points():
    f = Fig("kal-two", 470, "Matka-aikakuvaaja: suora kulkee pisteiden (2,0 s; 3,0 m) ja (6,0 s; 11,0 m) kautta.", size=34)
    a = _Ax(f, (0, 7), (0, 14), [2, 4, 6], [4, 8, 12], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(1.2, 1.4), (6.6, 12.2)], INK, 4)
    a.points([(2, 3), (6, 11)])
    return f.svg()


FIGURES.update({"one-far": one_far, "two-points": two_points})


def _step(f, key, draw):
    """Draw inside a group that appears together with the blocks of the same step ("f": key)."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


FIGURES.update({"origin-q": lambda: proportion(True)})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
