"""Pictures of the slide deck of fy14-iter-video (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import importlib.util, pathlib
from figlib import Fig, INK, WHITE

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

_here = pathlib.Path(__file__)
k = _load("fy14e5_kit_iter_video", _here.parents[1] / "fy14-fusion-society" / "kalvot_figures.py")     # the drawing helpers of erä 4
page = _load("fy14e5_page_iter_video", _here.with_name("figures.py"))
tex, word, arrow, box, table, cards, photo = k.tex, k.word, k.arrow, k.box, k.table, k.cards, k.photo
RED, BLUE, GREEN, VIOLET, SUN = k.RED, k.BLUE, k.GREEN, k.VIOLET, k.SUN


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def play():
    f = Fig("fy14iv-kv-pl", 420, "A video player showing the date 13 April 2022.", width=800)
    box(f, 80, 20, 640, 330, "#212529", INK, 6, 16)
    f.add(f'<path d="M355,125 L355,245 L465,185 Z" fill="{WHITE}"/>')
    word(f, 400, 395, "13 April 2022", 46, INK, 500, 50)
    return f.svg()


def thermo():
    f = Fig("fy14iv-kv-th", 420, "Two bars for temperature: ITER's plasma about 150 million degrees and the Sun's core about 15.7 million kelvin.", width=1000)
    for y, name, v, lab, col in ((100, "ITER plasma", 150, r"150\ \text{million °C}", RED), (260, "Sun's core", 15.7, r"15.7\ \text{million K}", SUN)):
        word(f, 130, y, name, 38, INK, 260, 60)
        f.add(f'<rect x="270" y="{y - 34}" width="{v * 2.8}" height="68" fill="{col}"/>')
        tex(f, 270 + v * 2.8 + 150, y, lab, 40, INK, 290, 60)
    return f.svg()


FIGURES = {"hero": hero, "play": play, "thermo": thermo,
           "ok": table("fy14iv-kv-t1", "Claims of the video that agree with verified facts: mass, components, roads.", ["video (2022)", "check (Nov 2026)"],
                       [["23 000 t", "ITER: 23 000 t"], ["a million parts", "ITER: about one million"], ["104 km of roads", "ITER Itinerary: 104 km"]], [380, 500]),
           "old": table("fy14iv-kv-t2", "Outdated claims: the number of nations and the first plasma date.", ["video (2022)", "check (Nov 2026)"],
                        [["35 nations", "34 (UK left)"], ["first plasma 2025", "research 2034"], ["", "D–T 2039"]], [380, 500]),
           "ctx": table("fy14iv-kv-t3", "Claims that need context: cost, fusion energy, fuel and net energy.", ["video (2022)", "check (Nov 2026)"],
                        [["22 billion USD", "€18–22 bn officially"], ["no net fusion yet", "NIF 2022: target only"], ["fuel from water", "tritium: not from water"], ["\"net energy\"", "Q = 10, no electricity"]], [360, 520]),
           "ask": cards("fy14iv-kv-ak", "Four questions for a source: who, when, what kind of claim, precise wording.",
                        [("who?", "made it,", "and why"), ("when?", "date of", "the facts"), ("what?", "result, plan", "or opinion"), ("how?", "exact", "wording")], w=1120, bw=260, bh=240, size=34)}
