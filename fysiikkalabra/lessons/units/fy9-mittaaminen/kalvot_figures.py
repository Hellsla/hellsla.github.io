"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The FY1 figures are reused as they
are; the new ones keep the page's colours: data blue, fitted line ink, highlights orange."""
import importlib.util
import pathlib
import re
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT,
                    SAND, SAND_LIGHT, ALUMINIUM, IRON, WATER, WATER_LIGHT)
from figlib import Axes

_LESSONS = pathlib.Path(__file__).resolve().parents[2]


def _fy(lesson, name):
    """A figure of an FY lesson, drawn as on its page."""
    course = lesson.split("-")[0].upper()
    spec = importlib.util.spec_from_file_location("kal_" + lesson.replace("-", "_"), _LESSONS / course / lesson / "figures.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    # labels stay on one line: the slide draws them larger than the page does
    return lambda: mod.FIGURES[name]().replace("height:100%;font-size", "height:100%;white-space:nowrap;font-size")


def _t(f, x, y, s, col=INK, anchor="middle", size=34, w=None):
    return f.tex(x, y, s, anchor, col, size, w)


def chart(fid, label, rows, lw=620, height=None):
    """Recognition chart: what the task says (left) -> which law or method (right). rows = [(clue, method_latex_or_text)];
    a part starting with "$" is LaTeX, else plain text."""
    H = height or 20 + 96 * len(rows)
    f = Fig(fid, H, label, width=1200, size=34)
    def t(x, y, s, col, w):
        f.tex(x, y, s[1:-1] if s.startswith("$") else r"\text{%s}" % s, "start", col, 32, w)
    for k, (clue, how) in enumerate(rows):
        y = 20 + 96 * k
        f.rect(8, y, lw, 80, COLD_LIGHT, COLD, 3, 14)
        t(28, y + 52 - 12, clue, INK, lw - 30)
        f.arrow(lw + 22, y + 40, lw + 80, y + 40, INK, 5, 20)
        f.rect(lw + 90, y, 1100 - lw, 80, GOOD_LIGHT, GOOD, 3, 14)
        t(lw + 112, y + 40, how, INK, 1070 - lw)
    return f.svg()


OPEN, CLOSE = '<g class="f" data-f="x">', "</g>"      # drawn only with the answer text (its "f": "x")


def tunnista():
    return chart("kal-mi-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("sama mittaus toistettu", r"$\bar{x} \pm \Delta x$"),
        ("pisteet suoralla, kysytään suuretta", r"$k = \Delta y : \Delta x$"),
        (r"$(t,s)\text{-pisteet kaarevalla: nopeus?}$", "tangentin kulmakerroin"),
        (r"$(t,v)\text{: matka? }(x,F)\text{: työ?}$", "käyrän alle jäävä pinta-ala"),
        ("malli ei ole suora", r"$\text{linearisointi: } y = kx + b$")], lw=640)


def _own(name):
    """A figure of this unit, its labels kept on one line (the slide draws them larger than the page does)."""
    spec = importlib.util.spec_from_file_location("kal_mi_unit", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return lambda: mod.FIGURES[name]().replace("height:100%;font-size", "height:100%;white-space:nowrap;font-size")


def tangent():
    f = Fig("kal-mi-tangentti", 480, "Käyrä paikan kuvaajana ja sille hetkeen piirretty tangentti. Tangentin kulmakerroin, "
            "delta s jaettuna delta t:llä, on nopeus.", size=34)
    ax = Axes(f, (80, 410), (500, 60), x=(0, 4), y=(0, 4), xticks=[], yticks=[], xlabel=r"t", ylabel=r"s", grid=False, arrow_room=28)
    ax.curve(lambda t: 0.25 * t * t, 0, 3.9, COLD, 7)
    ax.line([(1, 0), (3.9, 2.9)], INK, 5)
    ax.point(2, 1, HEAT, 13)
    f.line(ax.X(1.8), ax.Y(0.8), ax.X(3.6), ax.Y(0.8), GOOD, 4, "9 7"); f.line(ax.X(3.6), ax.Y(0.8), ax.X(3.6), ax.Y(2.6), GOOD, 4, "9 7")
    _t(f, ax.X(2.7), ax.Y(0.45), r"\Delta t", GOOD, w=90, size=40)
    _t(f, ax.X(3.7), ax.Y(1.5), r"\Delta s", GOOD, "start", w=90, size=40)
    _t(f, ax.X(1.2), ax.Y(2.8), r"v = \Delta s : \Delta t", INK, w=300, size=38)
    return f.svg()


def pendulum():
    f = Fig("kal-mi-heiluri", 480, "Heiluri ja sekuntikello. Yhden jakson ajan voi mitata suoraan tai mitata kymmenen jakson ajan "
            "ja jakaa sen kymmenellä.", size=34)
    f.line(60, 40, 300, 40, INK, 8)
    f.line(180, 40, 120, 340, MUTED, 3, "8 8"); f.line(180, 40, 240, 340, MUTED, 3, "8 8")
    f.line(180, 40, 180, 350, INK, 4); f.circle(180, 370, 34, COLD, INK, 3)
    f.circle(450, 250, 110, WHITE, INK, 6); f.rect(432, 112, 36, 28, ALUMINIUM, INK, 3, 4)
    f.line(450, 250, 505, 205, HEAT, 8, cap="round"); f.circle(450, 250, 12, INK)
    _t(f, 180, 440, r"1\ \text{jakso}", INK, w=220)
    _t(f, 450, 420, r"10\ \text{jaksoa}", INK, w=260)
    return f.svg()


def slope_points():
    f = Fig("kal-mi-pisteet", 480, "Mittauspisteet ja niihin sovitettu suora. Kulmakerroin luetaan suoran kahdesta kaukana toisistaan "
            "olevasta pisteestä.", size=34)
    ax = Axes(f, (80, 410), (520, 80), x=(0, 8), y=(0, 8), xticks=[], yticks=[], xlabel=r"x", ylabel=r"y", grid=False, arrow_room=28)
    ax.line([(0, 1.0), (7.6, 7.08)], INK, 5)
    for x, y in ((1, 2.1), (2, 2.3), (3, 3.7), (4, 3.9), (5, 5.3), (6, 5.5), (7, 6.8)): ax.point(x, y, COLD, 12)
    f.add(OPEN)
    for x in (0.5, 6.5):
        f.circle(ax.X(x), ax.Y(1 + 0.8 * x), 17, "none", HEAT, 6)
    f.line(ax.X(0.5), ax.Y(1.4), ax.X(6.5), ax.Y(1.4), HEAT, 4, "9 7"); f.line(ax.X(6.5), ax.Y(1.4), ax.X(6.5), ax.Y(6.2), HEAT, 4, "9 7")
    _t(f, ax.X(3.9), ax.Y(0.65), r"\Delta x", HEAT, w=100, size=40)
    _t(f, ax.X(6.8), ax.Y(3.0), r"\Delta y", HEAT, "start", w=90, size=40)
    f.add(CLOSE)
    return f.svg()


def bad_graph():
    f = Fig("kal-mi-huono", 480, "Huono kuvaaja: aika-akselin merkit 1, 2, 3 ja 10 ovat tasavälein, ja pystyakselilta puuttuu yksikkö.", size=34)
    f.arrow(100, 400, 560, 400, INK, 4, 20); f.arrow(100, 402, 100, 40, INK, 4, 20)
    for x, v in ((200, "1"), (300, "2"), (400, "3"), (500, "10")):
        f.line(x, 400, x, 414, INK, 3); _t(f, x, 440, v, w=60)
    for y, v in ((330, "2"), (260, "4"), (190, "6"), (120, "8")):
        f.line(86, y, 100, y, INK, 3); _t(f, 76, y, v, anchor="end", w=40)
    for x, y in ((200, 330), (300, 260), (400, 190), (500, 130)): f.circle(x, y, 13, COLD, WHITE, 2)
    _t(f, 560, 360, r"t\,(\text{s})", anchor="end", w=130)
    _t(f, 130, 50, r"v", anchor="start", w=50)
    f.add(OPEN)
    f.circle(130, 50, 46, "none", HEAT, 6)
    f.circle(500, 437, 40, "none", HEAT, 6)
    f.add(CLOSE)
    return f.svg()


def ruler():
    f = Fig("kal-mi-viivain", 380, "Viivain, jonka alkupää on kulunut: nollakohta puuttuu, ja mitattava puikko alkaa kuluneesta "
            "päästä. Asteikon ensimmäinen näkyvä merkki ei ole kappaleen alussa.", size=34)
    f.rect(70, 90, 440, 44, "#c7735f", INK, 3, 8)
    f.path("M70,180 L570,180 L570,280 L70,280 L86,255 L68,232 L88,205 Z", SAND_LIGHT, INK, 3)
    for k in range(3, 29):                       # the zero (x = 52) falls in the worn part
        x = 52 + 18 * k
        f.line(x, 180, x, 214 if k % 5 == 0 else 200, INK, 2.5)
    for k in (1, 2, 3, 4, 5):
        _t(f, 52 + 18 * 5 * k, 245, str(k), w=60)
    f.line(70, 60, 70, 180, MUTED, 2.5, "7 6"); f.line(510, 60, 510, 180, MUTED, 2.5, "7 6")
    f.add(OPEN)
    _t(f, 290, 340, r"\text{sama virhe joka kerta}", HEAT, w=520, size=38)
    f.add(CLOSE)
    return f.svg()


def tap():
    f = Fig("kal-mi-hana", 480, "Hana, josta vesi valuu mitta-astiaan. Astiaan kertyy 1,50 litraa, ja aika mitataan sekuntikellolla.", size=34)
    f.path("M40,60 H220 Q260,60 260,100 V130 H220 V100 H40 Z", ALUMINIUM, INK, 4)
    f.rect(230, 130, 20, 190, WATER_LIGHT, None, 0)
    f.path("M160,200 V420 Q160,440 180,440 H300 Q320,440 320,420 V200", "none", INK, 5)
    f.rect(163, 320, 154, 117, WATER_LIGHT)
    f.line(163, 320, 317, 320, WATER, 5)
    _t(f, 345, 320, r"1{,}50\,\text{L}", WATER, "start", w=200, size=40)
    f.circle(460, 160, 80, WHITE, INK, 5); f.rect(446, 58, 28, 22, ALUMINIUM, INK, 3, 4)
    f.line(460, 160, 500, 125, HEAT, 7, cap="round"); f.circle(460, 160, 10, INK)
    _t(f, 460, 275, r"t = \,?", INK, w=160, size=40)
    return f.svg()


def times():
    f = Fig("kal-mi-ajat", 300, "Viisi mitattua aikaa lukusuoralla: 8,1; 8,2; 8,4; 8,6 ja 8,7 sekuntia.", size=34)
    X = lambda v: 80 + (v - 8.0) / 0.8 * 440
    f.arrow(40, 170, 570, 170, INK, 4, 20)
    for k in range(5):
        v = 8.0 + 0.2 * k
        f.line(X(v), 170, X(v), 186, INK, 3); _t(f, X(v), 225, f"{v:.1f}".replace(".", "{,}"), w=90)
    for v in (8.1, 8.2, 8.4, 8.6, 8.7): f.circle(X(v), 130, 15, COLD, WHITE, 2)
    _t(f, 560, 270, r"t\,(\text{s})", anchor="end", w=140)
    f.add(OPEN)
    f.line(X(8.4), 60, X(8.4), 115, HEAT, 6); _t(f, X(8.4), 30, r"\bar{t}", HEAT, w=60, size=42)
    f.add(CLOSE)
    return f.svg()


def growth():
    f = Fig("kal-mi-kasvu", 480, "Keksitty aineisto: lapsen pituus 5–10 vuoden iässä. Pisteet ovat suoralla. Suoraa jatketaan "
            "katkoviivana aikuisikään, mutta todellinen kasvu loppuu.", size=34)
    ax = Axes(f, (90, 400), (500, 60), x=(0, 40), y=(0, 360), xticks=[10, 20, 30, 40], yticks=[100, 200, 300],
              xlabel="", ylabel=r"h\,(\text{cm})", grid=False, arrow_room=28)
    _t(f, 540, 368, r"\text{ikä}\,(\text{a})", anchor="end", w=170)
    for a in range(5, 11): ax.point(a, 108 + 6 * (a - 5), COLD, 9)
    ax.line([(5, 108), (10, 138)], INK, 5)
    ax.line([(10, 138), (40, 318)], MUTED, 5, "10 9")
    f.add(OPEN)
    ax.line([(10, 138), (14, 165), (18, 175), (40, 175)], GOOD, 7)
    _t(f, ax.X(27), ax.Y(130), r"\text{todellinen kasvu}", GOOD, w=380)
    f.add(CLOSE)
    return f.svg()


def hero():
    """The unit's opening picture without its wall: a slide picture has no background of its own (teacher, B 825)."""
    spec = importlib.util.spec_from_file_location("kal_hero_mittaaminen", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    svg, n_walls = re.subn(r'(<rect x="0" y="0" width="1200" height="600" fill=")#\w+(")', r"\1none\2", mod.FIGURES["hero"]())
    assert n_walls == 1
    svg, n_shade = re.subn(r'fill="url\(#[\w-]+-wall\)"', 'fill="none"', svg)
    assert n_shade == 1
    return svg


def range_x():
    """The fy1-3 page's range figure with the slide's quantity, x, for t (the page's figure stays as it is)."""
    svg = _fy("fy1-3", "range-half")()
    for old, new in ((r"\bar{t}", r"\bar{x}"), (r"t_\text", r"x_\text"), (r"\Delta t", r"\Delta x"), ("$t$", "$x$"),
                     ("t_max", "x_max"), ("t_min", "x_min"), ("Δt", "Δx"), ("aika-akselilla", "x-akselilla"), ("time axis", "x-axis")):
        svg = svg.replace(old, new)
    return svg


FIGURES = {"hero": hero, "tunnista": tunnista, "pendulum": pendulum, "slope-points": slope_points, "bad-graph": bad_graph, "ruler": ruler,
           "tap": tap, "times": times, "growth": growth, "range": range_x,
           "errors": _fy("fy1-3", "error-types"), "slope": _fy("fy1-4", "slope"), "tangent": tangent,
           "linearise": _own("linearisointi"), "anatomy": _own("anatomia")}
