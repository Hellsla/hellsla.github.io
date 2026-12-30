"""Pictures of the slide deck of fy14-secret-fusion (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import importlib.util, math, pathlib
from figlib import Fig, INK, WHITE

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

_here = pathlib.Path(__file__)
k = _load("fy14e5_kit_secret_fusion", _here.parents[1] / "fy14-fusion-society" / "kalvot_figures.py")     # the drawing helpers of erä 4
page = _load("fy14e5_page_secret_fusion", _here.with_name("figures.py"))
tex, word, arrow, box, table, cards, photo = k.tex, k.word, k.arrow, k.box, k.table, k.cards, k.photo
RED, BLUE, GREEN, VIOLET, SUN = k.RED, k.BLUE, k.GREEN, k.VIOLET, k.SUN


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def beam():
    f = Fig("fy14sf-kv-bm", 320, "A beam of fast deuterium nuclei hits a deuterium target.", width=900)
    for y in (90, 160, 230):
        f.circle(110, y, 26, BLUE, INK, 4); arrow(f, 150, y, 420, y, INK, 7, 24)
    box(f, 470, 40, 90, 240, "#dee2e6", INK, 5, 6)
    word(f, 190, 300, "fast D beam", 38, BLUE, 340, 40); word(f, 690, 160, "D target", 44, INK, 240, 60)
    return f.svg()


def bend():
    f = Fig("fy14sf-kv-bd", 420, "Two instabilities of a pinched plasma column: the column bends sideways, or it narrows in places like a chain of sausages.", width=1100)
    for y in (40, 260):
        f.line(60, y, 760, y, INK, 6); f.line(60, y + 130, 760, y + 130, INK, 6)
    f.add('<path d="M60,105 C200,20 280,30 410,105 S620,190 760,105" fill="none" stroke="#f783ac" stroke-width="34" stroke-linecap="round"/>')
    f.add('<path d="M60,295 Q150,260 230,315 Q330,260 420,315 Q520,260 610,315 Q690,260 760,295 L760,355 Q690,390 610,335 Q520,390 420,335 Q330,390 230,335 Q150,390 60,355 Z" fill="#f783ac"/>')
    word(f, 925, 105, "kink", 48, INK, 240, 60); word(f, 925, 325, "sausage", 48, INK, 240, 60)
    return f.svg()


def eight():
    f = Fig("fy14sf-kv-ei", 360, "A tube bent into a figure eight, the first stellarator design.", width=900)
    f.add(f'<path d="M450,180 C560,40 800,40 800,180 C800,320 560,320 450,180 C340,40 100,40 100,180 C100,320 340,320 450,180 Z" fill="none" stroke="{VIOLET}" stroke-width="46"/>')
    f.add(f'<path d="M450,180 C560,40 800,40 800,180 C800,320 560,320 450,180 C340,40 100,40 100,180 C100,320 340,320 450,180 Z" fill="none" stroke="#f783ac" stroke-width="22"/>')
    return f.svg()


def years():
    f = Fig("fy14sf-kv-yr", 340, "Time line: 1920 Eddington's idea, 1938 discovery of fission, 1951 Huemul claim, 1958 Geneva.", width=1120)
    X = lambda y: 80 + (y - 1920) * 25.0
    f.line(X(1920), 170, X(1958) + 40, 170, INK, 7)
    for y, s, up, col in ((1920, "star idea", True, BLUE), (1938, "fission", False, RED), (1951, "Huemul", True, SUN), (1958, "Geneva", False, GREEN)):
        f.circle(X(y), 170, 17, col)
        tex(f, X(y), 115 if up else 225, str(y), 42, col, 150, 56)
        word(f, X(y) + (30 if y == 1920 else -20 if y == 1958 else 0), 55 if up else 285, s, 40, INK, 260, 56)
    return f.svg()


def neutrons():
    """The page's neutron drawing with the two clouds further apart, so that the captions do not touch."""
    f = Fig("fy14sf-kv-neutrons", 460, "Diagram comparing the speeds of neutrons from two sources. Left, fusion in a hot plasma, "
            "where ions move at random: a round orange cloud with twelve dark arrows of equal length pointing out in all "
            "directions. Right, a few accelerated ions, pushed to the right: the same cloud with a white arrow inside it "
            "pointing right, and twelve dark arrows pointing out in all directions, longest to the right and shortest to the "
            "left. A longer arrow means a faster neutron; the differences are drawn ten times larger.", width=680)
    for cx, kind in ((160, "hot"), (520, "beam")):
        cy = 150
        f.circle(cx, cy, 46, page.H.grad(f, f"sf-n-{kind}", page.HEAT_LIGHT, page.HEAT), page.INK, 1.5)
        for k in range(12):
            a = 2 * math.pi * k / 12
            L = 56 if kind == "hot" else 56 * (1 + 0.32 * math.cos(a))
            x0, y0 = cx + 51 * math.cos(a), cy + 51 * math.sin(a)
            f.arrow(x0, y0, x0 + L * math.cos(a) + 1e-6, y0 + L * math.sin(a), page.INK, 3.5, 13)
    f.arrow(494, 150, 546, 150, page.WHITE, 6, 20)
    f.tex(160, 296, r"\text{fusion in a hot plasma}", "middle", size=26, w=296)
    f.tex(160, 330, r"\text{ions move at random}", "middle", size=24, w=296, color=page.MUTED)
    f.tex(520, 296, r"\text{a few accelerated ions}", "middle", size=26, w=296)
    f.tex(520, 330, r"\text{pushed to the right}", "middle", size=24, w=296, color=page.MUTED)
    f.tex(340, 386, r"\text{Longer arrow: faster neutron.}", "middle", size=26, w=580)
    f.tex(340, 422, r"\text{Differences drawn ten times larger.}", "middle", size=24, w=580, color=page.MUTED)
    return f.svg()


FIGURES = {"hero": hero, "beam": beam, "bend": bend, "eight": eight, "years": years, "pinch": lambda: own("pinch")().replace('fill="#ffffff"/>', 'fill="none"/>', 1), "neutrons": neutrons,
           "zeta": photo("zeta", "Photograph of the large ring of the ZETA machine with technicians.", 1600, 1242),
           "richter": photo("richter", "Photograph of Ronald Richter beside President Juan Perón.", 1024, 576),
           "spitzer": photo("spitzer", "Photograph of Lyman Spitzer at a desk.", 1260, 1600),
           "sakharov": photo("sakharov", "Photograph of Andrei Sakharov in 1989.", 850, 1062),
           "reasons": table("fy14sf-kv-rs", "Four reasons for secrecy: weapons physics, neutrons, advantage and prestige, spies.", ["reason", "why"],
                            [["weapons physics", "close to the H-bomb"], ["neutrons", "can make plutonium"], ["prestige", "cheap energy first"], ["spies", "Fuchs confessed"]], [360, 420])}
