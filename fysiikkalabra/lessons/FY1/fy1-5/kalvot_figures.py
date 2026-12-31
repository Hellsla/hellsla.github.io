"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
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
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}><rect width="1200" height="600" fill="#1f2933"/>'
            f'<rect y="600" width="1200" height="534" fill="#1f2933"/><svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="visible">{body}</svg></svg>')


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


def graph(staged=False):
    f = Fig("kal-graph", 470, "(t, s)-kuvaaja: kaksi tasaista liikettä nopeudella 3 m/s. Toinen lähtee paikasta 0 ja toinen paikasta 5 m; suorat ovat yhdensuuntaiset.", size=32)
    a = _Ax(f, (0, 5), (0, 20), [1, 2, 3, 4], [5, 10, 15], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 0), (4.8, 14.4)], COLD, 5)
    if staged: f.add('<g class="f" data-f="g1">')
    a.line([(0, 5), (4.8, 19.4)], HEAT, 5)
    a.line([(2, 6), (4, 6), (4, 12)], MUTED, 3, "8 6")
    f.tex(a.X(3), a.Y(6) + 28, r"\Delta t = 2\,\text{s}", "middle", INK, 32, 190, True)
    f.tex(a.X(4) + 3, a.Y(8.6), r"\Delta s = 6\,\text{m}", "start", INK, 30, 170, True)
    f.circle(a.X(0), a.Y(5), 10, HEAT, WHITE, 2)
    f.tex(a.X(0) + 14, a.Y(3.7), r"s_0", "start", HEAT, 34, 60)
    if staged: f.add("</g>")
    return f.svg()


def walker():
    f = Fig("kal-walker", 470, "Kävelijän paikka ajan funktiona: suora laskee pisteestä (0 s; 12 m) pisteeseen (4 s; 4 m).", size=32)
    a = _Ax(f, (0, 5), (0, 14), [1, 2, 3, 4], [4, 8, 12], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 12), (4, 4)], COLD, 5)
    a.points([(0, 12), (4, 4)])
    return f.svg()


def proportion(staged=False):
    f = Fig("kal-s0", 470, "Kärry alussa paikassa 6 m, nopeus 2 m/s: hetkellä 2 s paikka on 10 m ja hetkellä 4 s paikka 14 m.", size=32)
    a = _Ax(f, (0, 5), (0, 18), [1, 2, 3, 4], [6, 10, 14], r"t\ (\text{s})", r"s\ (\text{m})")
    if staged:
        a.points([(0, 6)]); f.add('<g class="f" data-f="g1">')
    a.line([(0, 6), (4.8, 15.6)], COLD, 5)
    a.line([(2, 10), (2, 0)], MUTED, 3, "8 6"); a.line([(4, 14), (4, 0)], MUTED, 3, "8 6")
    a.points([(0, 6), (2, 10), (4, 14)])
    if staged: f.add("</g>")
    return f.svg()


def voyager(staged=False):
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
    value = lambda: f.tex(330, 258, r"s \approx 144{,}9\,\text{AU}", "middle", INK, 34, 260)
    _step(f, "v", value) if staged else value()
    f.tex(300, 388, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 300)
    return f.svg()


FIGURES = {"title": title, "motion": motion, "graph": graph, "walker": walker, "s0": proportion, "voyager": voyager}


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


def voyager_q():
    f = Fig("kal-voyq", 320, "Aurinko ja Voyager 2 kaukana siitä. Ei mittakaavassa.", size=34)
    f.circle(70, 150, 46, HEAT_LIGHT, HEAT, 4)
    f.path("M500,130 h40 v40 h-40 Z", SAND_LIGHT, INK, 3); f.path("M500,136 q-26,14 0,28 Z", WHITE, INK, 3)
    f.line(124, 150, 470, 150, INK, 4, "12 9")
    _m(f, 290, 110, r"s = \ ?", INK, 40, 200)
    _t(f, 70, 250, "Aurinko", INK, 34, 180); _t(f, 500, 250, "Voyager 2", INK, 34, 220)
    _t(f, 290, 305, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def three_six():
    f = Fig("kal-36", 330, "Kärry kulkee 6 m kolmessa sekunnissa; 9 sekunnissa kuljettua matkaa kysytään.", size=34)
    X = lambda m: 40 + m * 28
    f.line(20, 190, 580, 190, INK, 4)
    for m in (0, 6, 18):
        f.line(X(m), 180, X(m), 200, INK, 4)
    for m, lab in ((0, r"0\,\text{m}"), (6, r"6\,\text{m}"), (18, r"?")):
        _m(f, X(m), 236, lab, INK, 34, 110)
    for m, t in ((0, r"0\,\text{s}"), (6, r"3\,\text{s}"), (18, r"9\,\text{s}")):
        _m(f, X(m), 130, t, COLD, 34, 110)
        f.rect(X(m) - 24, 152, 48, 24, COLD_LIGHT, COLD, 3, 5); f.circle(X(m) - 14, 182, 8, INK); f.circle(X(m) + 14, 182, 8, INK)
    return f.svg()


def up_down():
    f = Fig("kal-ud", 470, "Paikka ajan funktiona: positiiviseen suuntaan suora nousee, vastakkaiseen suuntaan se laskee.", size=34)
    a = _Ax(f, (0, 6), (0, 6), [2, 4], [2, 4], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 1), (5.5, 5)], COLD, 5); a.line([(0, 5.5), (5.5, 1.5)], HEAT, 5)
    _m(f, a.X(5.0), a.Y(5.8), r"v > 0", COLD, 36, 130); _m(f, a.X(5.0), a.Y(0.7), r"v < 0", HEAT, 36, 130)
    return f.svg()


def speed():
    f = Fig("kal-speed", 300, "Muunnos: kilometrit tunnissa muunnetaan metreiksi sekunnissa jakamalla luvulla 3,6.", size=34)
    f.rect(30, 80, 200, 90, COLD_LIGHT, COLD, 3, 12); f.rect(370, 80, 200, 90, HEAT_LIGHT, HEAT, 3, 12)
    _m(f, 130, 126, r"\text{km/h}", INK, 46, 190); _m(f, 470, 126, r"\text{m/s}", INK, 46, 190)
    f.arrow(240, 100, 360, 100, INK, 5, 20); f.arrow(360, 160, 240, 160, INK, 5, 20)
    _m(f, 300, 62, r":3{,}6", INK, 36, 150); _m(f, 300, 210, r"\cdot 3{,}6", INK, 36, 150)
    return f.svg()


def car90():
    f = Fig("kal-car90", 320, "Auto ajaa nopeudella 90 km/h: kuinka pitkän matkan se kulkee sekunnissa?", size=34)
    f.line(20, 220, 580, 220, INK, 5)
    f.path("M80,190 v-40 l40,-40 h90 l40,40 h30 v40 Z", COLD_LIGHT, INK, 4); f.circle(130, 196, 24, INK); f.circle(240, 196, 24, INK)
    f.arrow(300, 150, 460, 150, HEAT, 6, 24)
    _m(f, 390, 110, r"90\,\text{km/h}", HEAT, 38, 260)
    _m(f, 300, 280, r"1\,\text{s}: \ s = \ ?", INK, 38, 300)
    return f.svg()


def compare():
    f = Fig("kal-cmp", 440, "Voyager 2:n etäisyys Auringosta ja Maasta. Tässä Maa on Auringon takana luotaimesta katsoen, joten etäisyys Maasta on suurempi. Ei mittakaavassa.", size=34)
    f.circle(170, 210, 90, "none", MUTED, 3); f.circle(170, 210, 34, HEAT); f.circle(92, 165, 13, COLD, WHITE, 2)
    f.path("M510,190 h40 v40 h-40 Z", SAND_LIGHT, INK, 3)
    f.line(204, 214, 500, 214, INK, 4, "12 9"); f.line(105, 165, 510, 196, COLD, 4, "6 6")
    _t(f, 170, 340, "Maan rata", INK, 34, 220); _t(f, 525, 280, "luotain", INK, 34, 150)
    _m(f, 350, 256, r"\text{Auringosta}", INK, 32, 240); _m(f, 350, 134, r"\text{Maasta}", COLD, 32, 200)
    _t(f, 340, 410, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


FIGURES.update({"voyager-q": voyager_q, "three-six": three_six, "up-down": up_down, "speed": speed, "car90": car90, "compare": compare})


def _step(f, key, draw):
    """Draw inside a group that appears together with the blocks of the same step ("f": key)."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


FIGURES.update({"graph-q": lambda: graph(True), "s0-q": lambda: proportion(True), "voyager-sol": lambda: voyager(True)})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
