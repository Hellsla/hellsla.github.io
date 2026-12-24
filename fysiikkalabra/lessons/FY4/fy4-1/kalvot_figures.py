"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: velocity and
cart B blue, cart A orange, path and guides muted."""
import pathlib
import importlib.util
import re
from figlib import fi, Fig, Axes, INK, MUTED, WHITE, COLD, HEAT, GOOD_LIGHT, SAND, ALUMINIUM, METAL_EDGE, IRON, COLD_LIGHT


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _page(name):
    """The page's own figure, with the label boxes widened about their anchor so that no label breaks on two lines at
    the slide's larger size. The drawing itself is the page's."""
    spec = importlib.util.spec_from_file_location("fy41_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)

    def widen(m):
        x, w, rest = float(m[1]), float(m[3]), m[4]
        at = .5 if "justify-content:center" in rest else 1 if "justify-content:flex-end" in rest else 0
        return f'<foreignObject x="{x - w * at:g}" y="{m[2]}" width="{w * 2:g}"{rest}'
    return re.sub(r'<foreignObject x="(-?[\d.]+)" y="(-?[\d.]+)" width="([\d.]+)"((?:(?!</foreignObject>).)*)', widen, page.FIGURES[name]())


def displacement():
    return _page("displacement")


def graph_slope():
    return _page("graph-slope")


def round_trip():
    """The page's figure without its last two lines, the answers: the slide reveals them as text."""
    svg = _page("round-trip")
    svg = svg.replace(r"2\,\text{km}", fi(2, 1) + r"\,\text{km}")   # as the slide's text writes it
    cut = svg.index('<line x1="24" y1="238"')
    return re.sub(r'viewBox="[^"]*"', 'viewBox="20 0 560 232"', svg[:cut] + "</svg>", count=1)


def jogger_full():
    """The example's graph with the extrapolation to 60 s, taller than on the page so that it stands larger."""
    f = Fig("k41-jogfull", 520, "(t,x)-kuvaaja: suora paikasta 20 metriä hetkellä 0 paikkaan 120 metriä hetkellä 40 sekuntia.", width=520, size=34)
    a = Axes(f, (105, 450), (415, 80), x=(0, 70), y=(0, 190), xticks=[40, 60], yticks=[20, 120], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    a.line([(0, 20), (40, 120)], COLD, 6)
    a.guide(40, 120)
    a.point(0, 20, COLD); a.point(40, 120, COLD)

    def ahead():
        """Part b): the extrapolation and its value, on the step of the line that computes it."""
        a.line([(40, 120), (60, 170)], COLD, 6, "14 10")
        a.guide(60, 170)
        f.line(a.x0 - 7, a.Y(170), a.x0, a.Y(170), INK, 2)
        f.tex(a.x0 - 12, a.Y(170), "170", "end")
        f.circle(a.X(60), a.Y(170), 10, WHITE, COLD, 5)
    step(f, "x60", ahead)
    return f.svg()


def _car(f, x, y, color, left=False):
    """A car seen from the side standing on the road at y (wheels touch y), centre x."""
    d = -1 if left else 1
    f.path(f"M{x - 34},{y - 34} L{x - 20 - 4 * d},{y - 58} L{x + 20 - 4 * d},{y - 58} L{x + 34},{y - 34} Z", COLD_LIGHT, INK, 3)
    f.rect(x - 52, y - 36, 104, 24, color, INK, 3, 9)
    for dx in (-30, 30):
        f.circle(x + dx, y - 11, 11, INK); f.circle(x + dx, y - 11, 4, ALUMINIUM)


def title():
    f = Fig("k41-title", 520, "Kärry x-akselilla ja sen paikan ja ajan kuvaaja: suora, jonka kulmakerroin on nopeus.", size=32)
    f.line(30, 96, 530, 96, INK, 4)
    for k in range(6):
        f.line(70 + 88 * k, 96, 70 + 88 * k, 108, INK, 2.5)
    f.tex(540, 126, "x", "end")
    f.rect(128, 48, 100, 32, HEAT, INK, 3, 8)
    for x in (150, 206):
        f.circle(x, 82, 13, INK); f.circle(x, 82, 5, ALUMINIUM)
    a = Axes(f, (80, 470), (500, 190), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel="t", ylabel="x", grid=False, origin_label=False)
    a.line([(0, 2), (10, 9)], COLD, 6)
    def dx():
        a.line([(3, 4.1), (8, 4.1), (8, 7.6)], MUTED, 3, "10 8")
        a.point(3, 4.1, COLD); a.point(8, 7.6, COLD)
        f.tex(a.X(5.5), a.Y(4.1) + 30, r"\Delta t", "middle")
        f.tex(a.X(8) + 16, a.Y(5.8), r"\Delta x", "start")
    step(f, "d", dx)
    def v():
        f.arrow(236, 56, 396, 56, COLD, 8, 26)
        f.tex(414, 40, r"\overline{v}", "start", COLD, 40)
    step(f, "v", v)
    return f.svg()


def _option(fid, label, lines, tags):
    f = Fig(fid, 430, label, width=360, size=34)
    a = Axes(f, (80, 380), (300, 90), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel="t", ylabel="x", grid=False, origin_label=False)
    for (end, height, color, dash) in lines:
        a.line([(0, 0), (end, height)], color, 7 if not dash else 6, dash)
    for (end, height, text, dy) in tags:
        f.tex(a.X(end) + 8, a.Y(height) + dy, r"\text{%s}" % text, "start")
    return f.svg()


def opt_a():
    return _option("k41-opta", "Kaksi suoraa origosta: B:n suora nousee loivemmin kuin A:n.", [(9, 8, HEAT, None), (9, 4, COLD, "14 10")], [(9, 8, "A", 0), (9, 4, "B", 0)])


def opt_b():
    return _option("k41-optb", "Kaksi suoraa origosta: B:n suora nousee jyrkemmin kuin A:n.", [(9, 4, HEAT, None), (9, 8, COLD, "14 10")], [(9, 4, "A", 0), (9, 8, "B", 0)])


def opt_c():
    return _option("k41-optc", "A:n ja B:n suorat ovat päällekkäin.", [(8, 6, HEAT, None), (8, 6, COLD, "14 10")], [(3.4, 8.2, "A, B", 0)])


def opt_d():
    return _option("k41-optd", "Kaksi yhtä jyrkkää suoraa origosta: B:n suora ulottuu ylemmäs kuin A:n.", [(5, 4, HEAT, None), (9, 7.2, COLD, "14 10")],
                   [(5, 4, "A", 22), (9, 7.2, "B", 0)])


def signs():
    f = Fig("k41-signs", 440, "Kaksi autoa samalla x-akselilla: toinen ajaa positiiviseen suuntaan nopeudella 2 metriä sekunnissa, toinen negatiiviseen suuntaan nopeudella 3 metriä sekunnissa. Jälkimmäisen nopeusnuoli on pidempi.", size=32)
    for y, x, color, v, lab, left in ((170, 130, HEAT, 2, r"v_\text{A} = +2\,\text{m/s}", False), (350, 470, ALUMINIUM, 3, r"v_\text{B} = -3\,\text{m/s}", True)):
        f.line(20, y, 580, y, INK, 4)
        _car(f, x, y - 2, color, left)
        d = -1 if left else 1
        f.arrow(x + d * 62, y - 36, x + d * (62 + 70 * v), y - 36, COLD, 8, 26)
        f.tex(300, y - 104, lab, "middle", COLD, w=420)
    f.arrow(200, 410, 400, 410, INK, 3, 16)
    f.tex(414, 410, "x", "start")
    return f.svg()


def dog():
    f = Fig("k41-dog", 440, "(t,x)-kuvaaja koiran liikkeestä: paikka kasvaa 2 metristä 12 metriin ajassa 0–5 sekuntia, pysyy 12 metrissä hetkeen 8 sekuntia ja pienenee 4 metriin hetkeen 12 sekuntia.", size=30)
    a = Axes(f, (90, 380), (480, 70), x=(0, 13), y=(0, 14), xticks=[5, 8, 12], yticks=[2, 4, 12], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    a.line([(0, 2), (5, 12), (8, 12), (12, 4)], COLD, 6)
    for p in ((0, 2), (5, 12), (8, 12), (12, 4)):
        a.point(*p, COLD)
    return f.svg()


def falling():
    f = Fig("k41-falling", 500, "Ylhäällä laskeva paikan ja ajan kuvaaja. Alhaalla auto ajaa vaakasuoralla tiellä negatiiviseen suuntaan.", size=32)
    a = Axes(f, (90, 260), (500, 60), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel="t", ylabel="x", grid=False, origin_label=False)
    a.line([(0, 8), (9, 2)], COLD, 6)
    def road():
        f.line(20, 440, 580, 440, INK, 4)
        _car(f, 370, 438, HEAT, True)
        f.arrow(308, 404, 170, 404, COLD, 8, 26)
        f.tex(220, 362, r"\overline{v}", "middle", COLD, 40)
        f.arrow(200, 476, 400, 476, INK, 3, 16)
        f.tex(414, 476, "x", "start")
    step(f, "road", road)
    return f.svg()


def two_lines():
    f = Fig("k41-two", 460, "(t,x)-kuvaaja kahdesta tasaisesta liikkeestä: A lähtee paikasta 12 metriä ja nousee loivasti, B lähtee origosta ja nousee jyrkemmin. Suorat leikkaavat.", size=30)
    a = Axes(f, (90, 400), (490, 60), x=(0, 8), y=(0, 24), xticks=[2, 4, 6, 8], yticks=[6, 12, 18, 24], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    a.line([(0, 12), (8, 20)], HEAT, 6)
    a.line([(0, 0), (8, 24)], COLD, 6)
    f.tex(a.X(8) + 14, a.Y(20), r"\text{A}", "start", HEAT)
    f.tex(a.X(8) + 14, a.Y(24), r"\text{B}", "start", COLD)
    return f.svg()


def cart_e():
    """Poster of case 4: cart A and cart E, the same motions as in the simulation."""
    f = Fig("k41-carte", 460, "(t,x)-kuvaaja: kärryn A paikka kasvaa tasaisesti 20 metriin, kärry E ajaa 8 metriin, seisoo ja palaa lähtöpaikkaan.", size=30)
    a = Axes(f, (90, 400), (490, 60), x=(0, 10), y=(0, 22), xticks=[4, 6, 10], yticks=[8, 20], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    a.line([(0, 0), (10, 20)], HEAT, 6)
    a.line([(0, 0), (4, 8), (6, 8), (10, 0)], COLD, 6)
    f.tex(a.X(10) + 12, a.Y(20), r"\text{A}", "start", HEAT)
    f.tex(a.X(8), a.Y(4) + 30, r"\text{E}", "middle", COLD)
    return f.svg()


def jogger_read():
    """The example's graph without its answer: only the two points read from it."""
    f = Fig("k41-jog", 440, "(t,x)-kuvaaja hölkkääjän liikkeestä: suora paikasta 20 metriä hetkellä 0 paikkaan 120 metriä hetkellä 40 sekuntia.", size=30)
    a = Axes(f, (100, 380), (500, 60), x=(0, 70), y=(0, 200), xticks=[20, 40, 60], yticks=[20, 120], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    a.line([(0, 20), (40, 120)], COLD, 6)
    a.guide(40, 120)
    a.point(0, 20, COLD); a.point(40, 120, COLD)
    return f.svg()


def two_carts_start():
    """Print picture of the simulation slide: the two carts start from the same place (case 1 of the sim)."""
    f = Fig("k41-start", 460, "(t,x)-kuvaaja kahdesta tasaisesta liikkeestä: A ja B lähtevät origosta, ja B:n suora nousee jyrkemmin kuin A:n.", size=30)
    a = Axes(f, (90, 400), (490, 60), x=(0, 10), y=(0, 40), xticks=[2, 4, 6, 8, 10], yticks=[10, 20, 30, 40], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    a.line([(0, 0), (10, 20)], HEAT, 6)
    a.line([(0, 0), (10, 40)], COLD, 6)
    f.tex(a.X(10) + 14, a.Y(20), r"\text{A}", "start", HEAT)
    f.tex(a.X(10) + 14, a.Y(40), r"\text{B}", "start", COLD)
    return f.svg()


FIGURES = {"two-start": two_carts_start, "title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "signs": signs, "dog": dog,
           "falling": falling, "two-lines": two_lines, "jogger-read": jogger_read, "cart-e": cart_e,
           "jogger-full": jogger_full, "displacement": displacement, "graph-slope": graph_slope, "round-trip": round_trip}
