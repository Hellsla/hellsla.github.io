"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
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
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}><rect width="1200" height="600" fill="#f6f1e6"/>'
            f'<rect y="600" width="1200" height="534" fill="#e9c98a"/><svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="hidden">{body}</svg></svg>')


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
    f.tex(a.X(5.6), a.Y(1.3), r"\varepsilon \le 5\,\%", "middle", GOOD, 30, 170)
    return f.svg()


FIGURES = {"title": title, "setup": setup, "uncertainty": uncertainty}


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


def cycle():
    f = Fig("kal-cyc", 500, "Tutkimuksen vaiheet: kysymys, hypoteesi, suunnitelma, mittaus ja johtopäätös.", size=34)
    for k, name in enumerate(("kysymys", "hypoteesi", "suunnitelma", "mittaus", "johtopäätös")):
        y = 10 + k * 100
        f.rect(130, y, 340, 64, COLD_LIGHT, COLD, 3, 12); _t(f, 300, y + 34, name, INK, 34, 320)
        if k < 4: f.arrow(300, y + 68, 300, y + 98, INK, 5, 16)
    return f.svg()


def hypothesis():
    f = Fig("kal-hyp", 470, "Ennuste: matka on suoraan verrannollinen aikaan, suora origon kautta.", size=34)
    a = _Ax(f, (0, 6), (0, 3), [2, 4], [1, 2], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 0), (5.5, 2.75)], COLD, 5)
    f.tex(a.X(2.2), a.Y(2.3), r"s = vt", "middle", COLD, 40, 200, True)
    return f.svg()


def battery():
    f = Fig("kal-batt", 360, "Kaksi muutosta yhtä aikaa: uusi matka ja uudet paristot.", size=34)
    f.line(20, 120, 420, 120, INK, 4); f.line(20, 100, 20, 140, INK, 4); f.line(420, 100, 420, 140, INK, 4)
    _t(f, 220, 70, "uusi matka", INK, 36, 280)
    f.rect(160, 200, 190, 96, GOOD_LIGHT, GOOD, 4, 10); f.rect(350, 230, 20, 36, GOOD, None, 0, 3)
    _t(f, 255, 342, "uudet paristot", INK, 36, 320)
    _m(f, 510, 190, r"?", HEAT, 120, 120)
    return f.svg()


def checklist():
    f = Fig("kal-check", 480, "Suunnitelman tarkistuslista: mitä mitataan, millä, mitkä arvot, montako toistoa, mitä vakioidaan.", size=34)
    for i, s in enumerate(("mitä mitataan", "millä välineellä", "mitkä arvot", "montako toistoa", "mitä vakioidaan")):
        y = 40 + i * 90
        f.rect(60, y - 26, 52, 52, "none", INK, 3, 8); f.line(70, y, 84, y + 14, GOOD, 8); f.line(84, y + 14, 106, y - 18, GOOD, 8)
        _t(f, 140, y, s, INK, 34, 420, "start")
    return f.svg()


def notebook():
    f = Fig("kal-note", 420, "Mittauspöytäkirjan taulukko: matka ja kolme mitattua aikaa.", size=34)
    rows = ((r"s\ (\text{m})", r"t_1\ (\text{s})", r"t_2\ (\text{s})", r"t_3\ (\text{s})"),
            ("0{,}50", "1{,}3", "1{,}1", "1{,}4"), ("1{,}00", "2{,}5", "2{,}3", "2{,}6"), ("1{,}50", "3{,}7", "3{,}5", "3{,}6"))
    for i, row in enumerate(rows):
        y = 50 + i * 85
        for j, s in enumerate(row):
            x = 20 + j * 140
            f.rect(x, y, 140, 85, COLD_LIGHT if i == 0 else "none", INK, 3, 0)
            _m(f, x + 70, y + 44, s, INK, 34, 130)
    return f.svg()


def report():
    f = Fig("kal-rep", 520, "Raportin viisi osaa järjestyksessä.", size=34)
    for i, s in enumerate(("kysymys ja hypoteesi", "menetelmä", "tulokset", "pohdinta", "johtopäätös")):
        y = 20 + i * 100
        f.rect(40, y, 80, 76, HEAT_LIGHT, HEAT, 3, 10); _m(f, 80, y + 40, str(i + 1), INK, 40, 60)
        f.rect(130, y, 430, 76, "none", INK, 3, 10); _t(f, 345, y + 40, s, INK, 34, 410)
    return f.svg()


def mismatch():
    f = Fig("kal-miss", 470, "Mittauspisteet eivät asetu ennustetun suoran viereen vaan kaartuvat: hypoteesi ei saa tukea.", size=34)
    a = _Ax(f, (0, 6), (0, 3), [2, 4], [1, 2], r"t\ (\text{s})", r"s\ (\text{m})")
    a.line([(0, 0), (5.5, 2.75)], MUTED, 4, "10 8")
    a.points([(1, 0.2), (2, 0.5), (3, 0.95), (4, 1.6), (5, 2.55)], HEAT)
    f.tex(a.X(2), a.Y(2.3), r"\text{ennuste}", "middle", MUTED, 32, 180, True)
    return f.svg()


FIGURES.update({"cycle": cycle, "hypothesis": hypothesis, "battery": battery, "checklist": checklist, "notebook": notebook, "report": report, "mismatch": mismatch})


def uncertainty2():
    f = Fig("kal-eps2", 500, "Suhteellinen epävarmuus ajan funktiona, kun ajan epävarmuus on 0,2 s: 2,0 % tai pienempi, kun aika on vähintään 10 s.", size=32)
    a = _Ax(f, (0, 11), (0, 25), [2, 4, 6, 8, 10], [5, 10, 15, 20], r"t\ (\text{s})", r"\varepsilon\ (\%)", h=500)
    f.rect(a.X(10), a.Y(2), a.X(11) - a.X(10), a.Y(0) - a.Y(2), GOOD_LIGHT, None, 0, 0)
    a.line([(t / 10, 20 / (t / 10)) for t in range(8, 111, 2)], INK, 4)
    a.points([(10, 2)])
    f.tex(a.X(10), a.Y(8.6), r"2{,}0\,\%", "middle", INK, 32, 130, True)
    f.tex(a.X(7), a.Y(21), r"\varepsilon \le 2{,}0\,\%", "middle", GOOD, 34, 220, True)
    f.tex(a.X(7), a.Y(17), r"t \ge 10\,\text{s}", "middle", GOOD, 34, 220, True)
    return f.svg()


def setup_q():
    f = Fig("kal-setup-q", 430, "Leluauto ajaa lähtöviivalta maaliviivalle nopeudella 0,42 m/s; ajan epävarmuus on 0,2 s ja lyhintä matkaa kysytään.", size=34)
    f.line(20, 230, 580, 230, INK, 4)
    for x in (80, 500): f.line(x, 120, x, 230, INK, 4, "10 8")
    f.path("M100,190 h80 l-6,24 h-68 Z", HEAT, INK, 3)
    f.circle(116, 218, 14, INK); f.circle(164, 218, 14, INK)
    f.arrow(200, 190, 290, 190, COLD, 6, 22)
    f.tex(330, 160, r"v = 0{,}42\,\text{m/s}", "middle", COLD, 34, 250)
    f.line(80, 290, 500, 290, INK, 3); f.line(80, 274, 80, 306, INK, 3); f.line(500, 274, 500, 306, INK, 3)
    f.tex(290, 334, r"s_\text{min} = \text{?}", "middle", INK, 36, 300)
    f.circle(300, 72, 42, WHITE, INK, 5); f.rect(289, 12, 22, 16, INK, None, 0, 4); f.line(300, 72, 300, 42, INK, 5); f.line(300, 72, 324, 87, HEAT, 5); f.circle(300, 72, 6, INK)
    f.tex(290, 394, r"\Delta t = 0{,}2\,\text{s}", "middle", INK, 34, 300)
    return f.svg()


FIGURES.update({"uncertainty2": uncertainty2, "setup-q": setup_q})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
