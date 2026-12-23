"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The circuit symbols, the current
heads and the colours are those of the chapter's own figures.py (called, not copied)."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, GLASS, IRON, n

_spec = importlib.util.spec_from_file_location("fy66_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
CUR = page.CUR

def nobg(svg):
    """The figure without the wall or paper painted behind it: the slide's own colour shows (teacher B 825)."""
    svg, k = re.subn(r'<rect x="0" y="(?:0|-\d+)" width="(?:600|1200)" height="(?:[2-9]\d\d|1[5-9]\d|\d{4})"[^>]*/>', "", svg)
    assert k, "no background found"
    return svg



def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    """The chapter's opening illustration, cut to the toaster; wall and worktop reach further so it fills the box."""
    tiles, wood = page.H.tiles, page.H.wood
    def wall(f, y1, step, colour, bg):
        tiles(f, y1, step, colour, bg)
        f.rect(0, -2 * step, 1200, 2 * step, bg)
        for x in range(0, 1201, step): f.line(x, -2 * step, x, 0, colour, 2)
        for y in range(-2 * step, 1, step): f.line(0, y, 1200, y, colour, 2)
    page.H.tiles = wall
    page.H.wood = lambda f, x, y, w, h, *a: wood(f, x, y, w, h + 30, *a)
    try:
        svg = page.hero()
    finally:
        page.H.tiles, page.H.wood = tiles, wood
    return crop(svg, 112, -122, 720, 738)


# --- two glasses with a resistor each: which warms faster (options) -------------------------------------------
def _glass(f, x, label, level, steam):
    y = 130
    f.rect(x, y + 45, 150, 205, COLD_LIGHT, None, 0, 6)
    f.path(f"M{x},{y} v240 q0,12 12,12 h126 q12,0 12,-12 v-240", "none", INK, 4)
    pts = " ".join(f"L{x + 22 + 12 * k},{y + 205 + (-18 if k % 2 else 18)}" for k in range(7))
    f.path(f"M{x + 22},{y + 70} L{x + 22},{y + 205} {pts} L{x + 94},{y + 70}", "none", HOT, 5)
    tx = x + 122
    f.rect(tx - 14, y - 40, 28, 260, WHITE, INK, 3, 14)
    f.rect(tx - 7, y + 215 - level, 14, level, HOT)
    f.circle(tx, y + 222, 23, HOT, INK, 3)
    if steam:
        for k in range(3):
            sx = x + 28 + 28 * k
            f.path(f"M{sx},{y - 12} q-14,-15 0,-30 q14,-15 0,-30", "none", HEAT, 6)
    f.tex(x + 75, y + 305, label, "middle", INK, 54, 170)


def _opt(fid, left, right, sl, sr):
    f = Fig(fid, 480, "Kaksi vesilasia, joissa on vastukset 4 ohmia ja 8 ohmia sekä lämpömittarit.", width=360, size=54)
    _glass(f, 12, r"4\,\Omega", left, sl)
    _glass(f, 198, r"8\,\Omega", right, sr)
    return f.svg()


def opt_4():
    return _opt("kal-o4", 225, 80, True, False)


def opt_8():
    return _opt("kal-o8", 80, 225, False, True)


def opt_same():
    return _opt("kal-os", 150, 150, False, False)


# --- circuits -------------------------------------------------------------------------------------------------
def _series(f, U, R1, R2, current=True, size=40):
    L, R, T, B, ym = 110, 470, 90, 330, 210
    page.wire(f, (L, ym - 8), (L, T), (R, T), (R, B), (L, B), (L, ym + 8))
    page.source(f, L, ym)
    f.tex(L + 34, ym, U, "start", INK, size, 190)
    page.resistor(f, 290, T, False, 100, 38, HOT_LIGHT)
    page.resistor(f, R, ym, True, 100, 38, HOT_LIGHT)
    f.tex(290, T - 55, R1, "middle", INK, size, 210)
    f.tex(R + 34, ym, R2, "start", INK, size, 110)
    if current:
        page.current_head(f, 190, T, "r"); page.current_head(f, 290, B, "l")


def series():
    f = Fig("kal-series", 380, "Kytkentäkaavio: vastukset 4 ohmia ja 8 ohmia sarjassa 12 voltin jännitelähteeseen.", size=40)
    _series(f, r"12\,\text{V}", r"4\,\Omega", r"8\,\Omega")
    return crop(f.svg(), 50, 0, 560, 370)


def series_u():
    f = Fig("kal-seriesu", 380, "Kytkentäkaavio: vastukset 4 ohmia ja 8 ohmia sarjassa 12 voltin lähteeseen. "
            "Vastuksen 8 ohmia jännitettä U2 ei ole annettu.", size=40)
    _series(f, r"12\,\text{V}", r"4\,\Omega", r"8\,\Omega", current=False)
    f.tex(435, 275, r"U_2 = {?}", "end", HOT, 40, 150)
    return crop(f.svg(), 50, 0, 560, 370)


def _parallel(f, U, R1, R2, size=40):
    L, A, B_, T, B, ym = 100, 300, 470, 70, 330, 200
    page.wire(f, (L, ym - 8), (L, T), (B_, T), (B_, B), (L, B), (L, ym + 8))
    page.wire(f, (A, T), (A, B))
    f.circle(A, T, 7, INK); f.circle(A, B, 7, INK)
    page.source(f, L, ym)
    f.tex(L + 34, ym, U, "start", INK, size, 140)
    page.resistor(f, A, ym, True, 100, 38, HOT_LIGHT)
    page.resistor(f, B_, ym, True, 100, 38, HOT_LIGHT)
    f.tex(A - 30, ym - 75, R1, "end", INK, size, 120)
    f.tex(B_ + 30, ym, R2, "start", INK, size, 110)


def parallel():
    f = Fig("kal-par", 380, "Kytkentäkaavio: vastukset 4 ohmia ja 8 ohmia rinnan 12 voltin jännitelähteeseen.", size=40)
    _parallel(f, r"12\,\text{V}", r"4\,\Omega", r"8\,\Omega")
    page.current_head(f, 200, 70, "r"); page.current_head(f, 300, 115, "d"); page.current_head(f, 470, 115, "d")
    return crop(f.svg(), 45, 30, 555, 335)


def _heater(currents):
    f = Fig("kal-heat" + ("i" if currents else ""), 380, "Kytkentäkaavio: lisälämmittimen vastukset R1 = 15 ohmia ja "
            "R2 = 30 ohmia rinnan 12 voltin akkuun.", size=38)
    _parallel(f, r"12\,\text{V}", r"15\,\Omega", r"30\,\Omega", 38)
    f.tex(328, 265, "R_1", "start", INK, 38, 60)
    f.tex(498, 265, "R_2", "start", INK, 38, 60)
    if currents:
        def i():
            page.current_head(f, 200, 70, "r"); page.current_head(f, 300, 115, "d"); page.current_head(f, 470, 115, "d")
            f.tex(200, 30, "I", "middle", CUR, 40, 60)
            f.tex(324, 115, "I_1", "start", CUR, 40, 60)
            f.tex(494, 115, "I_2", "start", CUR, 40, 60)
        step(f, "I", i)
    return crop(f.svg(), 45, 0, 555, 365)


def heater():
    return _heater(False)


def heater_i():
    return _heater(True)


# --- current three-fold -----------------------------------------------------------------------------------------
def triple():
    f = Fig("kal-triple", 420, "Sama vastus R kahdesti: ensin virta I ja teho P, sitten virta 3I ja tuntematon teho.", size=44)
    for y, w, cur, p, fill in ((110, 5, "I", "P", HOT_LIGHT), (310, 14, "3I", "?", HOT)):
        page.wire(f, (60, y), (540, y))
        page.resistor(f, 330, y, False, 150, 56, fill)
        f.arrow(70, y - 34, 215, y - 34, CUR, w, 20 + w)
        f.tex(140, y - 75, cur, "middle", CUR, 46, 90)
        f.tex(330, y + 62, "R", "middle", INK, 44, 60)
        f.tex(455, y - 55, p, "middle", INK, 48, 60)
    return crop(f.svg(), 30, 0, 540, 410)


# --- the toaster and its cord -----------------------------------------------------------------------------------
def cord():
    f = Fig("kal-cord", 400, "Kytkentäkaavio: paahtimen johto 0,050 ohmia ja vastuslanka 59 ohmia sarjassa, "
            "liitettynä pistorasian 230 volttiin. Molempien läpi kulkee sama virta 3,9 ampeeria.", size=36)
    page.wire(f, (80, 110), (480, 110), (480, 300), (80, 300))
    for y in (110, 300):
        f.circle(80, y, 9, WHITE, INK, 3)
    f.tex(80, 205, r"230\,\text{V}", "middle", INK, 36, 140)
    page.resistor(f, 250, 110, False, 90, 30, WHITE)
    page.resistor(f, 480, 205, True, 110, 42, HOT)
    f.tex(250, 55, r"\text{johto } 0{,}050\,\Omega", "middle", INK, 36, 300)
    f.tex(450, 205, r"59\,\Omega", "end", INK, 36, 130)
    f.tex(515, 205, r"\text{lanka}", "start", INK, 36, 110)
    page.current_head(f, 380, 110, "r"); page.current_head(f, 280, 300, "l")
    f.tex(280, 345, r"I = 3{,}9\,\text{A}", "middle", CUR, 36, 220)
    return crop(f.svg(), 5, 15, 610, 360)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Kaksi vesilasia, joissa on vastukset 4 ohmia ja 8 ohmia sekä lämpömittarit.': 'Two glasses of water containing resistors of 4 ohms and 8 ohms, with thermometers.',
    'Kytkentäkaavio: lisälämmittimen vastukset R1 = 15 ohmia ja R2 = 30 ohmia rinnan 12 voltin akkuun.': 'Circuit diagram: the auxiliary heater resistors R1 = 15 ohms and R2 = 30 ohms in parallel on a 12-volt car battery.',
    'Kytkentäkaavio: paahtimen johto 0,050 ohmia ja vastuslanka 59 ohmia sarjassa, liitettynä pistorasian 230 volttiin. Molempien läpi kulkee sama virta 3,9 ampeeria.': "Circuit diagram: a toaster's cord of 0.050 ohms and resistance wire of 59 ohms in series, connected to the 230 volts of a socket. The same current of 3.9 amperes flows through both.",
    'Kytkentäkaavio: vastukset 4 ohmia ja 8 ohmia rinnan 12 voltin jännitelähteeseen.': 'Circuit diagram: resistors of 4 ohms and 8 ohms in parallel on a 12-volt voltage source.',
    'Kytkentäkaavio: vastukset 4 ohmia ja 8 ohmia sarjassa 12 voltin jännitelähteeseen.': 'Circuit diagram: resistors of 4 ohms and 8 ohms in series on a 12-volt voltage source.',
    'Kytkentäkaavio: vastukset 4 ohmia ja 8 ohmia sarjassa 12 voltin lähteeseen. Vastuksen 8 ohmia jännitettä U2 ei ole annettu.': 'Circuit diagram: resistors of 4 ohms and 8 ohms in series on a 12-volt source. The voltage U2 across the 8-ohm resistor is not given.',
    'Sama vastus R kahdesti: ensin virta I ja teho P, sitten virta 3I ja tuntematon teho.': 'The same resistor R twice: first current I and power P, then current 3I and an unknown power.',
    'johto ': 'cord ',
    'lanka': 'wire',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "opt-4": opt_4, "opt-8": opt_8, "opt-same": opt_same, "series": series, "series-u": series_u,
           "parallel": parallel, "heater": heater, "heater-i": heater_i, "triple": triple, "cord": cord}

_title = FIGURES["title"]
FIGURES["title"] = lambda: nobg(_title())
