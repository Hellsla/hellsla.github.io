"""Pictures of the slide deck of fy14-iter-media (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import importlib.util, pathlib
from figlib import Fig, INK, WHITE

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

_here = pathlib.Path(__file__)
k = _load("fy14e5_kit_iter_media", _here.parents[1] / "fy14-fusion-society" / "kalvot_figures.py")     # the drawing helpers of erä 4
page = _load("fy14e5_page_iter_media", _here.with_name("figures.py"))
tex, word, arrow, box, table, cards, photo = k.tex, k.word, k.arrow, k.box, k.table, k.cards, k.photo
RED, BLUE, GREEN, VIOLET, SUN = k.RED, k.BLUE, k.GREEN, k.VIOLET, k.SUN


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def paper():
    f = Fig("fy14im-kv-pp", 460, "A newspaper page from 2018 with a question mark over it.", width=800)
    box(f, 120, 20, 560, 420, "#fff9db", INK, 6, 8)
    word(f, 400, 80, "News, 2018", 54, INK, 480, 70)
    for y in (160, 200, 240, 280, 320, 360, 400):
        f.line(160, y, 300, y, "#868e96", 8); f.line(500, y, 640, y, "#868e96", 8)
    tex(f, 400, 280, "?", 170, VIOLET, 180, 210)
    return f.svg()


def dt():
    f = Fig("fy14im-kv-dt", 300, "Deuterium and tritium fuse into helium with 3.5 megaelectronvolts and a neutron with 14.1 megaelectronvolts.", width=1100)
    for x, s, col in ((100, "D", BLUE), (320, "T", BLUE), (750, "He", GREEN), (990, "n", RED)):
        f.circle(x, 110, 72, "none", col, 8); tex(f, x, 110, r"\text{" + s + "}", 56, col, 130, 90)
    tex(f, 210, 110, "+", 70, INK, 60, 90); tex(f, 870, 110, "+", 70, INK, 60, 90)
    arrow(f, 440, 110, 630, 110, INK, 10, 36)
    tex(f, 750, 240, r"3.5\ \text{MeV}", 44, INK, 230, 60); tex(f, 990, 240, r"14.1\ \text{MeV}", 44, INK, 220, 60)
    return f.svg()


FIGURES = {"hero": hero, "paper": paper, "dt": dt,
           "pit": photo("iter-tokamak-pit", "Photograph of the ITER tokamak building under construction in April 2018.", 1600, 1030),
           "kinds": cards("fy14im-kv-kd", "Three kinds of statements in a news article: result, plan or forecast, opinion or hope.",
                          [("result", "has", "happened"), ("plan", "someone", "intends"), ("opinion", "a judgement", "or hope")], bw=280, bh=240),
           "now": table("fy14im-kv-t1", "Official information on ITER in 2018 and in November 2026: first plasma or research operation, D–T operation and cost.",
                        ["", "2018", "Nov 2026"],
                        [["first plasma", "2025", "research 2034"], ["D–T", "2035", "2039"], ["cost", "about €20 bn", "about €5 bn more"]], [260, 300, 340]),
           "now2": table("fy14im-kv-t2", "Official information on ITER in 2018 and in November 2026: the wall, the UK and Switzerland, the Director-General.",
                         ["", "2018", "Nov 2026"],
                         [["wall", "beryllium", "tungsten"], ["UK", "through Euratom", "left"], ["Switzerland", "–", "back (2026)"], ["Director-General", "Bigot", "Barabaschi"]], [310, 340, 260]),
           "same": table("fy14im-kv-t3", "What did not change: the goal, the site, the Members and the physics.", ["not changed", ""],
                         [["goal", "Q = 10"], ["power", "500 MW from 50 MW"], ["site", "Cadarache"], ["Members", "seven"]], [260, 440])}
