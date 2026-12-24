"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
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
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}><rect width="1200" height="600" fill="#0f1626"/>'
            f'<rect y="600" width="1200" height="534" fill="#b7bec6"/><svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="visible">{body}</svg><rect y="863" width="1200" height="8" fill="#b7bec6"/></svg>')   # covers the seam at the art's bottom edge


def free_fall():
    f = Fig("kal-fall", 600, "Pallo putoaa levosta: paikat hetkillä 0, 1, 2 ja 3 s mittakaavassa (0; 4,9; 19,6 ja 44,1 m). "
            "Nopeudet ovat 0; 9,81; 19,6 ja 29,4 m/s.", size=34)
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


def same_fall(staged=False):
    f = Fig("kal-same", 520, "Kaksi teräspalloa, 1 kg ja 5 kg, putoavat ilman ilmanvastusta yhtä aikaa: ne ovat joka hetki samalla korkeudella.", size=34)
    for y, t in ((90, "0"), (172.5, "1"), (420, "2")):
        if staged and t == "1": f.add('<g class="f" data-f="g1">')
        f.line(84, y, 560, y, RULE, 3, "10 8")
        f.tex(20, y, rf"{t}\,\text{{s}}", "start", INK, 34, 70)
        f.circle(220, y, 20, IRON, INK, 3); f.circle(420, y, 34, IRON, INK, 3)
    if staged: f.add("</g>")
    f.tex(220, 24, r"1\,\text{kg}", "middle", INK, 34, 120); f.tex(420, 24, r"5\,\text{kg}", "middle", INK, 34, 120)
    return f.svg()


def vt():
    f = Fig("kal-vt", 500, "(t, v)-kuvaaja: suora origosta; pisteet 9,81 m/s (1 s), 19,6 m/s (2 s), 29,4 m/s (3 s) ja 39,2 m/s (4 s).", size=32)
    a = _Ax(f, (0, 5), (0, 50), [1, 2, 3, 4], [10, 20, 30, 40], r"t\ (\text{s})", r"v\ (\text{m/s})", h=500)
    a.line([(0, 0), (4.7, 46.1)], INK, 4)
    a.line([(1, 9.81), (3, 9.81), (3, 29.4)], MUTED, 3, "8 6")
    a.points([(1, 9.81), (2, 19.6), (3, 29.4), (4, 39.2)])
    f.tex(a.X(2), a.Y(9.81) + 30, r"\Delta t = 2{,}0\,\text{s}", "middle", INK, 30, 190, True)
    f.tex(a.X(3) + 16, a.Y(17) - 24, r"\Delta v =", "start", INK, 30, 110, True)
    f.tex(a.X(3) + 16, a.Y(17) + 22, r"19{,}6\,\text{m/s}", "start", INK, 30, 160, True)
    return f.svg()


FIGURES = {"title": title, "free-fall": free_fall, "same-fall": same_fall, "vt": vt}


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


def moon_drop():
    f = Fig("kal-moondrop", 480, "Kuun pinta: vasara ja höyhen pudotetaan yhtä aikaa samalta korkeudelta.", size=34)
    f.path("M0,400 Q300,370 600,400 L600,460 L0,460 Z", ALUMINIUM, INK, 3)
    f.rect(130, 110, 90, 46, IRON, INK, 3, 6); f.line(175, 156, 175, 240, IRON, 14)
    f.path("M420,90 q60,40 10,150 q-60,-60 -10,-150 Z", WHITE, INK, 3); f.line(428, 120, 431, 238, INK, 2)
    f.arrow(268, 190, 268, 280, MUTED, 6, 22); _m(f, 292, 232, r"\overline{g}", MUTED, 40, 40, "start"); f.arrow(505, 190, 505, 280, MUTED, 6, 22); _m(f, 529, 232, r"\overline{g}", MUTED, 40, 40, "start")
    _t(f, 175, 70, "vasara", INK, 34, 180); _t(f, 428, 50, "höyhen", INK, 34, 180)
    return f.svg()


def drag():
    f = Fig("kal-drag", 540, "Ilmassa vasaraan ja höyheneen vaikuttaa paino alas ja ilmanvastus ylös; höyhenellä vastus on painoon verrattuna suuri. Nuolet eivät ole mittakaavassa.", size=34)
    f.rect(160, 190, 90, 46, IRON, INK, 3, 6); f.line(205, 236, 205, 300, IRON, 14)
    f.path("M470,160 q60,40 10,150 q-60,-60 -10,-150 Z", WHITE, INK, 3)
    f.arrow(205, 224, 205, 390, HEAT, 8, 26); f.circle(205, 224, 9, HEAT, WHITE, 2)
    f.arrow(474, 235, 474, 355, HEAT, 8, 22); f.circle(474, 235, 9, HEAT, WHITE, 2)
    _t(f, 270, 372, "paino", HEAT, 32, 120); _t(f, 544, 320, "paino", HEAT, 32, 110)
    # air resistance: the tip touches the object from outside (below), the arrow pushes upwards
    f.add('<g class="f" data-f="g1">')
    f.arrow(180, 262, 180, 236, COLD, 8, 14); f.arrow(457, 338, 457, 278, COLD, 8, 22)
    _t(f, 90, 300, "ilmanvastus", COLD, 32, 180); _t(f, 412, 396, "ilmanvastus", COLD, 32, 200)
    f.add("</g>")
    _t(f, 205, 452, "vasara", INK, 34, 180); _t(f, 474, 452, "höyhen", INK, 34, 180)
    _t(f, 300, 506, "nuolet eivät mittakaavassa", MUTED, 30, 520)
    return f.svg()


def speeds():
    f = Fig("kal-speeds", 500, "Putoavan pallon nopeusnuoli osoittaa alas ja pitenee joka sekunti yhtä paljon: 9,81, 19,6 ja 29,4 m/s.", size=34)
    for i, (t, v, lab) in enumerate((("1", 90, r"9{,}81"), ("2", 180, r"19{,}6"), ("3", 270, r"29{,}4"))):
        x = 100 + i * 200
        _m(f, x, 34, rf"{t}\,\text{{s}}", INK, 34, 100)
        f.circle(x, 100, 26, IRON, INK, 3)
        f.arrow(x, 134, x, 134 + v, COLD, 10, 30)
        _m(f, x, 450, lab + r"\,\text{m/s}", COLD, 34, 196)
    return f.svg()


def vt_from5():
    f = Fig("kal-vt5", 470, "(t, v)-kuvaaja: nopeus on alussa 5,0 m/s ja kasvaa 2,0 sekunnissa noin 19,6 m/s.", size=34)
    a = _Ax(f, (0, 3), (0, 30), [1, 2], [5, 15, 25], r"t\ (\text{s})", r"v\ (\text{m/s})")
    a.line([(0, 5), (2.8, 32.5 - 0.1)], INK, 4)
    a.points([(0, 5)])
    f.circle(a.X(2), a.Y(24.6), 13, HEAT, WHITE, 3)
    _m(f, a.X(2) + 20, a.Y(21), r"25\,\text{m/s}", HEAT, 34, 160, "start")
    return f.svg()


def bridge():
    f = Fig("kal-bridge", 480, "Kivi putoaa sillalta veteen; putoamisaika on 1,5 s.", size=34)
    f.rect(0, 90, 330, 46, ALUMINIUM, INK, 3, 0); f.rect(40, 136, 40, 270, ALUMINIUM, INK, 3, 0)
    f.path("M0,405 q75,-18 150,0 t150,0 t150,0 t150,0 V470 H0 Z", COLD_LIGHT, COLD, 3)
    f.circle(380, 120, 24, IRON, INK, 3); f.line(380, 150, 380, 390, MUTED, 4, "10 8")
    _m(f, 410, 260, r"t = 1{,}5\,\text{s}", INK, 38, 190, "start")
    _m(f, 420, 120, r"\text{levosta}", INK, 36, 170, "start")
    return f.svg()


FIGURES.update({"moon-drop": moon_drop, "drag": drag, "speeds": speeds, "vt5": vt_from5, "bridge": bridge})


def _step(f, key, draw):
    """Draw inside a group that appears together with the blocks of the same step ("f": key)."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


FIGURES.update({"same-fall-q": lambda: same_fall(True)})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
