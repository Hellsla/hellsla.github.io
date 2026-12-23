"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Plates, charges, wires, the source and
the colours are those of the page's figures (figures.py, whose pieces are called here): positive charges red, negative
blue, field lines green, energy orange."""
import re
import figlib
from figlib import translate
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, HEAT, HEAT_LIGHT, GLASS, ALUMINIUM, GOOD, PAPER, n

_spec = importlib.util.spec_from_file_location("fy613_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
PLUS, MINUS, FIELD = page.PLUS, page.MINUS, page.FIELD


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _pair(f, xl, xr, top, bot, count, r=13, inset=25):
    """Two plates with `count` charges on each inner face."""
    page.plate(f, xl, top, bot, 18); page.plate(f, xr, top, bot, 18)
    gap = (bot - top) / count
    ys = [top + gap * (k + 0.5) for k in range(count)]
    for y in ys:
        page.charge(f, xl + inset, y, +1, r); page.charge(f, xr - inset, y, -1, r)
    return ys


def _field(f, xl, xr, ys):
    for y in ys:
        f.arrow(xl + 44, y, xr - 44, y, FIELD, 4, 18)


def structure():
    """The page's figure with the dielectric's label above, so its leader line does not cross the wire."""
    svg = page.structure()
    old = re.search(r'<line x1="447" y1="294"[^>]*/>', svg)
    assert old
    svg = svg.replace(old[0], f'<line x1="447" y1="58" x2="346" y2="110" stroke="{MUTED}" stroke-width="1.5"/>')
    label = re.search(r'<foreignObject x="452" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*' + re.escape(translate(r"\text{eriste}")) + r')', svg)
    assert label
    return svg[:label.start()] + f'<foreignObject x="452" y="{float(label[1]) - 236:g}"' + svg[label.end():]


def energy():
    """The page's graph with the voltage label above the axis head instead of on it."""
    svg = page.energy()
    m = re.search(r'<foreignObject x="([\d.]+)" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*' + re.escape(translate(r"\text{jännite}")) + r')', svg)
    assert m
    svg = svg[:m.start()] + f'<foreignObject x="{m[1]}" y="{float(m[2]) - 16:g}"' + svg[m.end():]
    return crop(svg, 50, -10, 545, 346)


def title():
    f = Fig("kal-title", 420, "Levykondensaattori: vasemman levyn positiiviset ja oikean levyn negatiiviset varaukset, välissä homogeeninen sähkökenttä.", size=38)
    xl, xr, top, bot = 170, 430, 80, 340
    ys = _pair(f, xl, xr, top, bot, 5, 15)
    f.tex(xl, 40, r"+Q", "middle", PLUS, 48, 130)
    f.tex(xr, 40, r"-Q", "middle", MINUS, 48, 130)
    def field():
        _field(f, xl, xr, [(ys[k] + ys[k + 1]) / 2 for k in range(4)])
        f.tex(300, 40, r"\overline{E}", "middle", FIELD, 48, 80)
    def d():
        f.line(xl, 372, xr, 372, INK, 3)
        for x in (xl, xr): f.line(x, 360, x, 384, INK, 3)
        f.tex(300, 402, r"d", "middle", INK, 46, 80)
    step(f, "E", field); step(f, "d", d)
    return crop(f.svg(), 100, 0, 400, 435)


def neutral():
    f = Fig("kal-neutral", 400, "Ladattu levykondensaattori: toisella levyllä varaus plus Q ja toisella miinus Q.", size=40)
    xl, xr, top, bot = 190, 410, 90, 350
    ys = _pair(f, xl, xr, top, bot, 5, 15)
    _field(f, xl, xr, [(ys[k] + ys[k + 1]) / 2 for k in range(4)])
    f.tex(xl - 5, 46, r"+Q", "middle", PLUS, 52, 140)
    f.tex(xr + 5, 46, r"-Q", "middle", MINUS, 52, 140)
    return crop(f.svg(), 110, 0, 380, 385)


def double():
    f = Fig("kal-double", 520, "Sama kondensaattori kahdella jännitteellä: kun jännite kaksinkertaistuu, levyjen varaus ja kentän voimakkuus kaksinkertaistuvat.", size=42)
    for row, (top, count, u, q) in enumerate(((20, 3, r"U", r"Q"), (290, 6, r"2U", r"2Q"))):
        def draw(top=top, count=count, u=u, q=q):
            xl, xr, bot = 200, 400, top + 210
            ys = _pair(f, xl, xr, top, bot, count, 13)
            _field(f, xl, xr, ys[::1] if count == 3 else ys)
            f.tex(95, top + 105, u, "middle", INK, 52, 130)
            f.tex(505, top + 105, q, "middle", INK, 52, 130)
        draw() if row == 0 else step(f, "two", draw)
    f.line(60, 260, 540, 260, RULE, 2.5, "10 10")
    return crop(f.svg(), 30, -10, 540, 540)


def plates():
    f = Fig("kal-plates", 420, "Levykondensaattorin mitat: levyn pinta-ala A ja levyjen välinen etäisyys d.", size=40)
    for x0, col in ((130, ALUMINIUM), (340, ALUMINIUM)):
        f.path(f"M{x0},110 L{x0 + 110},50 L{x0 + 110},290 L{x0},350 Z", col, INK, 3.5)
    f.tex(185, 200, r"A", "middle", INK, 64, 90)
    f.line(195, 385, 405, 385, INK, 3.5)
    for x in (195, 405): f.line(x, 370, x, 400, INK, 3.5)
    f.line(130, 350, 195, 385, MUTED, 2, "8 6"); f.line(340, 350, 405, 385, MUTED, 2, "8 6")
    f.tex(300, 422, r"d", "middle", INK, 52, 80)
    return crop(f.svg(), 95, 20, 395, 440)


def _sw(f, x0, closed):
    """A source, a switch in the upper wire and a capacitor with a dielectric."""
    xs, xl, xr = x0 + 50, x0 + 150, x0 + 240
    f.rect(xl + 10, 120, xr - xl - 20, 190, GLASS)
    page.wire(f, (xs, 207), (xs, 60), (xs + 25, 60), w=4)
    page.wire(f, (xs + 75, 60), (xl, 60), (xl, 120), w=4)
    page.wire(f, (xs, 223), (xs, 370), (xr, 370), (xr, 310), w=4)
    f.circle(xs + 25, 60, 7, INK); f.circle(xs + 75, 60, 7, INK)
    f.line(xs + 25, 60, xs + 75, 60 if closed else 20, INK, 5)
    page.source(f, xs, 215)
    _pair(f, xl, xr, 120, 310, 4 if closed else 3, 10, 19)


def switch():
    f = Fig("kal-switch", 470, "Kaksi kytkentää, joissa levyjen välissä on eriste: vasemmalla lähde on kytkettynä kytkimen ollessa kiinni, oikealla lähde on irrotettu kytkimen ollessa auki.", size=36)
    _sw(f, 0, True); _sw(f, 310, False)
    f.line(300, 10, 300, 430, RULE, 2.5, "10 10")
    f.tex(150, 435, r"\text{kytketty}", "middle", INK, 46, 250)
    f.tex(450, 435, r"\text{irrotettu}", "middle", INK, 46, 250)
    return crop(f.svg(), 0, -10, 600, 480)


def breakdown():
    f = Fig("kal-break", 420, "Läpilyönti: kun kenttä ylittää eristeen läpilyöntilujuuden, levyjen välillä purkautuu kipinä.", size=40)
    xl, xr, top, bot = 190, 410, 70, 340
    f.rect(xl + 9, top, xr - xl - 18, bot - top, GLASS)
    _pair(f, xl, xr, top, bot, 5, 14)
    def spark():
        f.path(f"M{xl + 38},215 L262,188 L282,222 L318,182 L336,216 L{xr - 38},198", "none", HEAT, 12)
        f.path(f"M{xl + 38},215 L262,188 L282,222 L318,182 L336,216 L{xr - 38},198", "none", WHITE, 4)
    step(f, "s", spark)
    f.tex(300, 385, r"E > E_\text{max}", "middle", INK, 40, 320)
    return crop(f.svg(), 130, 30, 340, 390)


def _bars(fid, label, after, word, tag=("ennen", "jälkeen")):
    """One option: the quantity before and after as two bars, and its verdict in a word."""
    f = Fig(fid, 330, label, size=46)
    base, h = 235, 95
    for x, v, col, t in ((60, 1, MUTED, tag[0]), (185, after, HEAT, tag[1])):
        if v > 0: f.rect(x, base - h * v / 1, 65, h * v, col, INK, 3)
        else: f.line(x, base - 3, x + 65, base - 3, HEAT, 6)
    f.line(30, base, 280, base, INK, 4)
    f.tex(150, 295, r"\text{%s}" % word, "middle", INK, 44, 300)
    return crop(f.svg(), 0, 0, 310, 330)


def _opt(fid, factor, word):
    f = Fig(fid, 330, "Pylväskuvio: energia ennen ja jälkeen, %s." % word, size=46)
    base, unit = 235, 52
    for x, v, col in ((60, 1, MUTED), (185, factor, HEAT)):
        f.rect(x, base - unit * v, 65, unit * v, col, INK, 3)
    f.line(30, base, 280, base, INK, 4)
    f.tex(150, 295, r"\text{%s}" % word, "middle", INK, 44, 300)
    return crop(f.svg(), 0, 0, 310, 330)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    '2-kertainen': '2 times',
    '4-kertainen': '4 times',
    'Jännite häviää.': 'The voltage vanishes.',
    'Jännite kasvaa.': 'The voltage increases.',
    'Jännite pienenee.': 'The voltage decreases.',
    'Jännite pysyy samana.': 'The voltage stays the same.',
    'Kaksi kytkentää, joissa levyjen välissä on eriste: vasemmalla lähde on kytkettynä kytkimen ollessa kiinni, oikealla lähde on irrotettu kytkimen ollessa auki.': 'Two circuits with an insulator between the plates: on the left the source is connected with the switch closed, on the right the source is disconnected with the switch open.',
    'Ladattu levykondensaattori: toisella levyllä varaus plus Q ja toisella miinus Q.': 'A charged parallel plate capacitor: charge plus Q on one plate and minus Q on the other.',
    'Levykondensaattori: vasemman levyn positiiviset ja oikean levyn negatiiviset varaukset, välissä homogeeninen sähkökenttä.': 'Parallel plate capacitor: positive charges on the left plate and negative on the right, a uniform electric field between them.',
    'Levykondensaattorin mitat: levyn pinta-ala A ja levyjen välinen etäisyys d.': 'Dimensions of a parallel plate capacitor: plate area A and distance d between the plates.',
    'Läpilyönti: kun kenttä ylittää eristeen läpilyöntilujuuden, levyjen välillä purkautuu kipinä.': 'Breakdown: when the field exceeds the dielectric strength of the insulator, a spark discharges between the plates.',
    'Pylväskuvio: energia ennen ja jälkeen, 2-kertainen.': 'Bar chart: energy before and after, 2 times.',
    'Pylväskuvio: energia ennen ja jälkeen, 4-kertainen.': 'Bar chart: energy before and after, 4 times.',
    'Pylväskuvio: energia ennen ja jälkeen, puolet.': 'Bar chart: energy before and after, half.',
    'Pylväskuvio: energia ennen ja jälkeen, sama.': 'Bar chart: energy before and after, the same.',
    'Sama kondensaattori kahdella jännitteellä: kun jännite kaksinkertaistuu, levyjen varaus ja kentän voimakkuus kaksinkertaistuvat.': 'The same capacitor at two voltages: when the voltage doubles, the charge on the plates and the field strength double.',
    'häviää': 'vanishes',
    'irrotettu': 'disconnected',
    'kasvaa': 'increases',
    'kytketty': 'connected',
    'max': 'max',
    'pienenee': 'decreases',
    'puolet': 'half',
    'sama': 'same',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {
    "structure": structure, "energy": energy, "title": title, "neutral": neutral, "double": double, "plates": plates, "switch": switch, "breakdown": breakdown,
    "e-two": lambda: _opt("kal-e2", 2, "2-kertainen"), "e-four": lambda: _opt("kal-e4", 4, "4-kertainen"),
    "e-same": lambda: _opt("kal-e1", 1, "sama"), "e-half": lambda: _opt("kal-eh", 0.5, "puolet"),
    "u-down": lambda: _bars("kal-ud", "Jännite pienenee.", 0.18, "pienenee"),
    "u-same": lambda: _bars("kal-us", "Jännite pysyy samana.", 1, "sama"),
    "u-up": lambda: _bars("kal-uu", "Jännite kasvaa.", 1.8, "kasvaa"),
    "u-zero": lambda: _bars("kal-uz", "Jännite häviää.", 0, "häviää"),
}
