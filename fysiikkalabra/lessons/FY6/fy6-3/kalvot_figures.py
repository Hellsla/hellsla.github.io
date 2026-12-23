"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Circuit symbols and wires come from
the page's figures.py; colours as there (conventional current violet)."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, Axes, INK, MUTED, WHITE, HEAT, HEAT_LIGHT, COPPER, METAL_EDGE, n

_spec = importlib.util.spec_from_file_location("fy63_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)

def nobg(svg):
    """The figure without the wall or paper painted behind it: the slide's own colour shows (teacher B 825)."""
    svg, k = re.subn(r'<rect x="0" y="(?:0|-\d+)" width="(?:600|1200)" height="(?:[2-9]\d\d|1[5-9]\d|\d{4})"[^>]*/>', "", svg)
    assert k, "no background found"
    return svg



def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    """The chapter's opening illustration, cut close to the toaster and its cord."""
    return crop(page.hero(), 340, 30, 600, 570)


def _copper_defs(f, gid):
    f.defs_add(f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HEAT_LIGHT}"/>'
               f'<stop offset="0.4" stop-color="{COPPER}"/><stop offset="1" stop-color="{COPPER}"/></linearGradient>')


def two_wires():
    f = Fig("kal63-two", 400, "Kaksi johdinta: jatkojohdon paksu kuparijohdin ja paahtimen ohut hehkuva kromnikkelilanka. Molemmissa kulkee virta.", size=34)
    _copper_defs(f, "kal63-cu1")
    f.tex(300, 40, r"\text{jatkojohto: paksua kuparia}", "middle", INK, 34, 560)
    page.cylinder(f, 60, 120, 480, 36, "kal63-cu1")
    f.tex(300, 235, r"\text{paahdin: ohutta kromnikkeliä}", "middle", INK, 34, 560)
    d = "M40,320" + "".join(f" L{60 + 26 * k},{(292 if k % 2 == 0 else 348)}" for k in range(19)) + " L560,320"
    f.path(d, stroke=HEAT_LIGHT, w=18, extra='stroke-linecap="round" stroke-opacity="0.45"')
    f.path(d, stroke=HEAT, w=6, extra='stroke-linecap="round"')
    return f.svg()


def series():
    f = Fig("kal63-series", 340, "Kytkentäkaavio: paristo, virtamittari A1, vastus R ja virtamittari A2 ovat samassa virtapiirissä peräkkäin.", size=34)
    L, R, T, B = 70, 530, 90, 270
    page.wire(f, [(L, 167), (L, T), (R, T), (R, B), (L, B), (L, 183)])
    page.cell_v(f, L, 172)
    f.tex(L - 30, 155, "+", "end", w=30); f.tex(L - 30, 195, "-", "end", w=30)
    for x, name in ((185, "1"), (430, "2")):
        f.circle(x, T, 30, WHITE, INK, 2.5); f.tex(x, T, r"\text{A}_" + name, "middle", w=60)
    f.rect(265, T - 22, 90, 44, WHITE, INK, 2.5)
    f.tex(310, T - 54, "R", "middle", w=40)
    page.current_arrow(f, 120, T, "right"); page.current_arrow(f, 505, T, "right"); page.current_arrow(f, 300, B, "left")
    f.tex(300, B + 36, "I", "middle", page.CURRENT, w=30)
    return crop(f.svg(), 0, 0, 570, 340)


def rho():
    """The lesson's resistivity table as bars, to scale (values in 10^-8 ohm metres)."""
    f = Fig("kal63-rho", 360, "Pylväskaavio resistiivisyyksistä mittakaavassa: kupari 1,7, rauta 10, konstantaani 50 ja kromnikkeli 110 kertaa kymmenen potenssiin miinus kahdeksan ohmimetriä.", size=28)
    f.tex(300, 28, r"\rho\ (10^{-8}\,\Omega\cdot\text{m})", "middle", INK, 28, 340)
    for k, (name, v, lab, col) in enumerate((("kupari", 1.7, "1{,}7", COPPER), ("rauta", 10, "10", METAL_EDGE),
                                            ("konstantaani", 50, "50", "#6b7480"), ("kromnikkeli", 110, "110", HEAT))):
        y = 72 + 74 * k
        f.tex(200, y + 22, r"\text{" + name + "}", "end", INK, 28, 200)
        w = v * 3.0
        f.rect(214, y, w, 44, col)
        f.tex(214 + w + 12, y + 22, lab, "start", INK, 28, 70)
    return crop(f.svg(), 0, 0, 650, 360)


def lengths():
    f = Fig("kal63-len", 300, "Kaksi kuparilankaa: vasemmalla alkuperäinen lanka, jonka pituus on l ja poikkipinta-ala A, alla uusi lanka, jonka pituus on puolet ja poikkipinta-ala kaksinkertainen.", size=34)
    _copper_defs(f, "kal63-cu2")
    for y, length, r, lab, llab, alab in ((70, 380, 16, "R", "l", "A"), (200, 190, 16 * 2 ** 0.5, "?", r"\dfrac{l}{2}", "2A")):
        page.cylinder(f, 110, y, length, r, "kal63-cu2")
        f.tex(84, y, alab, "end", w=70)
        f.tex(110 + length + 30, y, lab, "start", w=50)
        f.tex(110 + length / 2, y + r + (30 if length > 200 else 58), llab, "middle", w=60)
    return crop(f.svg(), 0, 20, 570, 300)


def _opt(fid, label, fn):
    f = Fig(fid, 340, "(I,U)-kuvaaja: " + label, width=400, size=46)
    a = Axes(f, (70, 290), (310, 60), x=(0, 0.30), y=(0, 3.5), xticks=[], yticks=[], xlabel="I", ylabel="U")
    for u in (1.5, 3.0):
        a.guide(fn(u), u)
    a.line([(fn(3.0 * k / 60), 3.0 * k / 60) for k in range(61)], INK, 8)
    for u in (1.5, 3.0):
        a.point(fn(u), u, INK)
    return f.svg()


def opt_double(): return _opt("kal63-od", "nouseva suora origosta: virta kaksinkertaistuu.", lambda u: u / 15)
def opt_less(): return _opt("kal63-ol", "origosta lähtevä käyrä, joka jyrkkenee: virta kasvaa alle kaksinkertaiseksi.", lambda u: 0.11 * (u / 1.5) ** 0.63)
def opt_more(): return _opt("kal63-om", "origosta lähtevä käyrä, joka loivenee: virta kasvaa yli kaksinkertaiseksi.", lambda u: 0.06 * (u / 1.5) ** 1.5)
def opt_same(): return _opt("kal63-os", "pystysuora suora: virta ei muutu.", lambda u: 0.12)


def measure():
    """The page's measuring circuit without the legend line under it (the slide says the same in words)."""
    svg = page.measure_circuit()
    svg = re.sub(r'<line x1="12" y1="296"[^>]*/>', "", svg)
    svg, k = re.subn(r'<foreignObject x="90" y="[\d.]+" width="420".*?</foreignObject>', "", svg, flags=re.S)
    assert k == 1
    return crop(svg, 10, 20, 590, 270)


def wire_l():
    """The worked example's wire: its length asked, cross-section and resistance given."""
    f = Fig("kal63-wl", 300, "Konstantaanilanka, jonka poikkipinta-ala on 0,20 neliömillimetriä ja resistanssi 12 ohmia; pituus l on kysytty.", size=36)
    _copper_defs(f, "kal63-cu3")
    f.tex(300, 8, r"R = 12\,\Omega", "middle", INK, 36, 300)
    page.cylinder(f, 60, 130, 480, 24, "kal63-cu3")
    f.tex(60, 76, r"A = 0{,}20\,\text{mm}^2", "start", INK, 36, 300)
    y = 205
    f.line(60, y - 14, 60, y + 14, MUTED, 2.5); f.line(540, y - 14, 540, y + 14, MUTED, 2.5)
    f.arrow(230, y, 64, y, MUTED, 2.5, 16); f.arrow(370, y, 536, y, MUTED, 2.5, 16)
    f.tex(300, y, r"l = {?}", "middle", INK, 36, 130)
    return crop(f.svg(), 20, -25, 560, 265)


def res_circuit():
    """Part b: a 6,0 V source, the 12 ohm resistor and an ammeter."""
    f = Fig("kal63-rc", 420, "Kytkentäkaavio: 6,0 voltin paristo, virtamittari ja 12 ohmin vastus sarjassa; virta I on kysytty.", size=40)
    L, R, T, B = 190, 440, 90, 330
    page.wire(f, [(L, 205), (L, T), (R, T), (R, B), (L, B), (L, 221)])
    page.cell_v(f, L, 210)
    f.tex(L - 36, 210, r"6{,}0\,\text{V}", "end", INK, 40, 130)
    f.circle(315, T, 32, WHITE, INK, 2.5); f.tex(315, T, r"\text{A}", "middle", w=40)
    page.resistor_v(f, R, 170, 260, 36)
    f.tex(R + 36, 215, r"12\,\Omega", "start", INK, 40, 120)
    page.current_arrow(f, 315, B, "left")
    f.tex(315, B + 42, "I = ?", "middle", page.CURRENT, 40, 120)
    return crop(f.svg(), 20, 40, 580, 370)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    '(I,U)-kuvaaja: nouseva suora origosta: virta kaksinkertaistuu.': '(I,U) graph: a rising straight line from the origin: the current doubles.',
    '(I,U)-kuvaaja: origosta lähtevä käyrä, joka jyrkkenee: virta kasvaa alle kaksinkertaiseksi.': '(I,U) graph: a curve from the origin that gets steeper: the current less than doubles.',
    '(I,U)-kuvaaja: origosta lähtevä käyrä, joka loivenee: virta kasvaa yli kaksinkertaiseksi.': '(I,U) graph: a curve from the origin that levels off: the current more than doubles.',
    '(I,U)-kuvaaja: pystysuora suora: virta ei muutu.': '(I,U) graph: a vertical line: the current does not change.',
    'Kaksi johdinta: jatkojohdon paksu kuparijohdin ja paahtimen ohut hehkuva kromnikkelilanka. Molemmissa kulkee virta.': 'Two conductors: the thick copper conductor of an extension cord and the thin glowing nichrome wire of a toaster. Both carry a current.',
    'Kaksi kuparilankaa: vasemmalla alkuperäinen lanka, jonka pituus on l ja poikkipinta-ala A, alla uusi lanka, jonka pituus on puolet ja poikkipinta-ala kaksinkertainen.': 'Two copper wires: on the left the original wire with length l and cross-sectional area A, below it a new wire with half the length and twice the cross-sectional area.',
    'Konstantaanilanka, jonka poikkipinta-ala on 0,20 neliömillimetriä ja resistanssi 12 ohmia; pituus l on kysytty.': 'A constantan wire with a cross-sectional area of 0.20 square millimetres and a resistance of 12 ohms; the length l is asked for.',
    'Kytkentäkaavio: 6,0 voltin paristo, virtamittari ja 12 ohmin vastus sarjassa; virta I on kysytty.': 'Circuit diagram: a 6.0-volt battery, an ammeter and a 12-ohm resistor in series; the current I is asked for.',
    'Kytkentäkaavio: paristo, virtamittari A1, vastus R ja virtamittari A2 ovat samassa virtapiirissä peräkkäin.': 'Circuit diagram: a battery, ammeter A1, resistor R and ammeter A2 are one after another in the same circuit.',
    'Pylväskaavio resistiivisyyksistä mittakaavassa: kupari 1,7, rauta 10, konstantaani 50 ja kromnikkeli 110 kertaa kymmenen potenssiin miinus kahdeksan ohmimetriä.': 'Bar chart of resistivities to scale: copper 1.7, iron 10, constantan 50 and nichrome 110 times ten to the power of minus eight ohm metres.',
    'jatkojohto: paksua kuparia': 'extension cord: thick copper',
    'konstantaani': 'constantan',
    'kromnikkeli': 'nichrome',
    'kupari': 'copper',
    'paahdin: ohutta kromnikkeliä': 'toaster: thin nichrome',
    'rauta': 'iron',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"measure": measure, "wire-l": wire_l, "res-circuit": res_circuit, "title": title, "two-wires": two_wires, "series": series, "rho": rho, "lengths": lengths,
           "opt-double": opt_double, "opt-less": opt_less, "opt-more": opt_more, "opt-same": opt_same}

_title = FIGURES["title"]
FIGURES["title"] = lambda: nobg(_title())
