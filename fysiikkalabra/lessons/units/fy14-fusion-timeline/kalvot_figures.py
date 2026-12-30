"""Pictures of the slide deck of fy14-fusion-timeline (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import importlib.util, pathlib
from figlib import Fig, INK, WHITE

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

_here = pathlib.Path(__file__)
k = _load("fy14e5_kit_fusion_timeline", _here.parents[1] / "fy14-fusion-society" / "kalvot_figures.py")     # the drawing helpers of erä 4
page = _load("fy14e5_page_fusion_timeline", _here.with_name("figures.py"))
tex, word, arrow, box, table, cards, photo = k.tex, k.word, k.arrow, k.box, k.table, k.cards, k.photo
RED, BLUE, GREEN, VIOLET, SUN = k.RED, k.BLUE, k.GREEN, k.VIOLET, k.SUN


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def eras(mark=False):
    def draw():
        f = Fig("fy14tl-kv-er%d" % mark, 280, "The four eras of the timeline: modern physics 1895 to 1938, the nuclear age and secrecy 1938 to 1958, the tokamak race 1958 to 1985 and from Geneva to ITER 1985 to 2026.", width=1120)
        X = lambda y: 40 + (y - 1895) * 8.0
        for a, b, col, name, up in ((1895, 1938, "#a5d8ff", "modern physics", True), (1938, 1958, "#ffc9c9", "secrecy", False),
                                    (1958, 1985, "#ffec99", "tokamak race", True), (1985, 2026, "#b2f2bb", "cooperation", False)):
            f.add(f'<rect x="{X(a)}" y="110" width="{X(b) - X(a)}" height="60" fill="{col}" stroke="{INK}" stroke-width="3"/>')
            word(f, (X(a) + X(b)) / 2, 60 if up else 250, name, 40, INK, 340, 60)
        for y, up in ((1895, False), (1938, True), (1958, False), (1985, True), (2026, False)):
            x = X(y)
            tex(f, x + (16 if y == 1895 else -10 if y == 2026 else 0), 205 if not up else 85, str(y), 34, INK, 90, 44) if y not in (1938, 1985) else None
        for y in (1938, 1985):
            tex(f, X(y), 205, str(y), 34, INK, 90, 44)
        return f.svg()
    return draw


def shapes():
    f = Fig("fy14tl-kv-sh", 300, "The four themes: science a circle, machines a square, politics a diamond, people a triangle.", width=1120)
    xs = (140, 420, 700, 980)
    f.circle(xs[0], 110, 55, BLUE, INK, 5)
    box(f, xs[1] - 52, 58, 104, 104, GREEN, INK, 5, 4)
    f.add(f'<path d="M{xs[2]},45 L{xs[2] + 65},110 L{xs[2]},175 L{xs[2] - 65},110 Z" fill="{SUN}" stroke="{INK}" stroke-width="5"/>')
    f.add(f'<path d="M{xs[3]},45 L{xs[3] + 65},165 L{xs[3] - 65},165 Z" fill="{VIOLET}" stroke="{INK}" stroke-width="5"/>')
    for x, s in zip(xs, ("science", "machines", "politics", "people")):
        word(f, x, 240, s, 44, INK, 260, 60)
    return f.svg()


def steps():
    f = Fig("fy14tl-kv-st", 330, "Time line from 1920, Eddington's idea, through 1958, the first tokamak, and 1997, 16 megawatts in JET, to 2039, ITER's planned deuterium and tritium operation.", width=1120)
    X = lambda y: 90 + (y - 1920) * 7.9
    f.line(X(1920), 170, X(2039), 170, INK, 7)
    for y, s, up, col in ((1920, "idea", True, BLUE), (1958, "T-1 tokamak", False, GREEN), (1997, "JET 16 MW", True, RED), (2039, "ITER D–T plan", False, VIOLET)):
        f.circle(X(y), 170, 17, col)
        dx = 30 if y == 1920 else -90 if y == 2039 else 0
        tex(f, X(y) + dx * .3, 115 if up else 225, str(y), 42, col, 150, 56)
        word(f, X(y) + dx, 55 if up else 285, s, 38, INK, 330, 56)
    return f.svg()


def cardex():
    f = Fig("fy14tl-kv-cd", 420, "A timeline card: closed it shows year, place and title; open it shows text, people and sources.", width=940)
    box(f, 30, 60, 330, 210, "none", INK, 5)
    for j, s in enumerate(("year", "place", "title")):
        word(f, 195, 105 + j * 60, s, 36, INK, 300, 52)
    arrow(f, 385, 165, 455, 165, INK, 8, 28)
    box(f, 480, 30, 440, 330, "none", BLUE, 6)
    for j, s in enumerate(("year, place, title", "short text", "people", "sources")):
        word(f, 700, 75 + j * 78, s, 36, INK, 420, 60)
    word(f, 195, 395, "closed", 36, INK, 200, 40); word(f, 700, 395, "open", 36, BLUE, 200, 40)
    return f.svg()


def dead():
    f = Fig("fy14tl-kv-de", 340, "Time line with three dead ends marked by crosses: Huemul 1951, ZETA 1958 and cold fusion 1989.", width=900)
    X = lambda y: 60 + (y - 1940) * 13.0
    f.line(30, 170, 870, 170, INK, 7)
    for y, s, up in ((1951, "Huemul", True), (1958, "ZETA", False), (1989, "cold fusion", True)):
        x = X(y)
        for d in (-1, 1):
            f.line(x - 20, 170 - 20 * d, x + 20, 170 + 20 * d, RED, 10)
        tex(f, x, 110 if up else 230, str(y), 42, RED, 150, 56)
        word(f, x, 50 if up else 290, s, 40, INK, 290, 56)
    return f.svg()


FIGURES = {"dead": dead, "hero": hero, "eras": eras(False), "shapes": shapes, "steps": steps, "card": cardex,
           "claims": table("fy14tl-kv-cl", "Claims and what checking showed.", ["claim", "year", "checked by others"],
                           [["Huemul", "1951", "inspection: false"], ["ZETA", "1958", "withdrawn"], ["cold fusion", "1989", "not repeated"], ["T-3", "1968", "confirmed 1969"]], [320, 180, 400]),
           "world": cards("fy14tl-kv-wd", "In the 1950s research in the United States, Britain and the Soviet Union; since 2015 events from seven countries.",
                          [("1950s", "USA, Britain,", "Soviet Union"), ("since 2015", "seven", "countries")], w=900, bw=390, bh=240, size=40)}
