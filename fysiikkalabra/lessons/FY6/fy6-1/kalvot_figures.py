"""Figures only the lesson slides of fy6-1 use ("kalvo/<name>"). The circuit symbols are those of the page's figures.py,
whose functions are called here; colours as there (current violet, electrons blue, energy orange)."""
import importlib.util
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, COLD, RULE

_spec = importlib.util.spec_from_file_location("fy61_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def heavy(svg, k=1.6):
    """The strokes as inline styles, times k: the slide's option cards set one width for every line, which would make
    the two plates of a cell look alike."""
    return re.sub(r'<(line|path|circle|rect|polyline)\b([^>]*?) stroke-width="([\d.]+)"',
                  lambda m: f'<{m[1]} style="stroke-width:{float(m[3]) * k:g}"{m[2]} stroke-width="{m[3]}"', svg)


def title():
    """The page's opening illustration, cut to the flashlight."""
    return crop(page.hero(), 305, 0, 640, 600)


def _bars(fid, a, b, label):
    """Two bars: the charge through A and through B in the same time."""
    f = Fig(fid, 330, label, width=260, size=38)
    base = 260
    f.line(20, base, 240, base, INK, 4)
    for x, h, name in ((48, a, r"Q_A"), (148, b, r"Q_B")):
        if h: f.rect(x, base - h, 64, h, COLD, INK, 3)
        else: f.tex(x + 32, base - 34, "0", "middle", INK, w=40)
        f.tex(x + 32, 298, name, "middle", INK, w=70)
    return heavy(f.svg(), 1.2)


def bars_more_a(): return _bars("kal-qa", 190, 110, "Pylväät: Q A on suurempi kuin Q B.")
def bars_equal(): return _bars("kal-qeq", 170, 170, "Pylväät: Q A ja Q B ovat yhtä suuret.")
def bars_zero(): return _bars("kal-qz", 170, 0, "Pylväät: Q B on nolla.")
def bars_more_b(): return _bars("kal-qb", 110, 190, "Pylväät: Q B on suurempi kuin Q A.")


def _loop(fid, label, cells=2, load="lamp", closed=True):
    f = Fig(fid, 300, label, width=300)
    L, R, T, B = 34, 266, 70, 220
    page.wire(f, [(L, T), (R, T), (R, B), (L, B), (L, T)])
    xs = (78, 122) if cells == 2 else (100,)
    for x in xs: page.cell(f, x, B, vertical=False, plus_first=False)
    page.switch(f, 176, 236, B, closed=closed)
    (page.lamp if load == "lamp" else page.resistor)(f, 150, T)
    return heavy(crop(f.svg(), 14, 20, 272, 250))


def loop_open(): return _loop("kal-la", "Kaksi paristokennoa, lamppu ja avoin kytkin samassa silmukassa.", closed=False)
def loop_resistor(): return _loop("kal-lb", "Kaksi paristokennoa, vastus ja suljettu kytkin samassa silmukassa.", load="resistor")
def loop_right(): return _loop("kal-lc", "Kaksi paristokennoa, lamppu ja suljettu kytkin samassa silmukassa.")
def loop_one(): return _loop("kal-ld", "Yksi paristokenno, lamppu ja suljettu kytkin samassa silmukassa.", cells=1)


def spread():
    """Just after the switch closes: electrons everywhere in the loop, all set moving, against the current."""
    f = Fig("kal-spread", 420, "Suljettu virtapiiri: paristo, kytkin ja lamppu. Vapaita elektroneja on koko johdossa, "
            "ja siniset nuolet näyttävät, että ne liikkuvat kaikkialla yhtä aikaa.", size=34)
    L, R, T, B = 80, 520, 80, 340
    page.wire(f, [(L, T), (R, T), (R, B), (L, B), (L, T)])
    page.cell(f, L, 210, vertical=True, plus_first=True, gap=16)
    page.switch(f, 260, 340, B, closed=True)
    page.lamp(f, 300, T, 30)
    dots = [(x, T) for x in (125, 175, 225, 385, 435, 485)] + [(x, B) for x in (125, 175, 225, 385, 435, 485)]
    dots += [(R, y) for y in (125, 175, 225, 275)] + [(L, y) for y in (125, 295)]
    for x, y in dots: f.circle(x, y, 10, COLD, WHITE, 2)
    f.arrow(230, T - 36, 130, T - 36, COLD, 7, 22)      # top: leftwards
    f.arrow(480, T - 36, 380, T - 36, COLD, 7, 22)
    f.arrow(130, B + 36, 230, B + 36, COLD, 7, 22)      # bottom: rightwards
    f.arrow(380, B + 36, 480, B + 36, COLD, 7, 22)
    f.arrow(R + 36, 260, R + 36, 160, COLD, 7, 22)      # right side: up
    f.tex(L - 36, 186, "+", "middle", w=30); f.tex(L - 36, 236, "-", "middle", w=30)
    f.tex(300, 210, r"\text{elektronit}", "middle", COLD, w=200)
    return crop(f.svg(), 14, 10, 576, 400)


def two_batteries():
    """Two sources of different voltage, 1,5 V and 3,0 V, side by side."""
    f = Fig("kal-batt", 420, "Kaksi paristoa vierekkäin: 1,5 voltin paristo ja 3,0 voltin paristo.", size=40)
    for x, lab in ((90, r"1{,}5\,\text{V}"), (350, r"3{,}0\,\text{V}")):
        f.rect(x + 50, 62, 60, 24, "#aeb6bf", INK, 3, rx=5)
        f.rect(x, 84, 160, 250, "#c4ccd4", INK, 3.5, rx=18)
        f.rect(x, 84, 160, 62, "#f1dfb5", INK, 3.5, rx=18)
        f.tex(x + 80, 114, "+", "middle", w=40)
        f.tex(x + 80, 306, "-", "middle", w=40)
        f.tex(x + 80, 222, lab, "middle", w=150)
    return crop(f.svg(), 55, 30, 490, 340)


def symbols():
    """The page's table of symbols with the right column's five rows evenly apart: on the slide the junction's stub
    would run into the voltmeter."""
    f = Fig("kal-symbols", 410, "Kytkentäkaavion piirrosmerkit: paristo, lamppu, vastus, ampeerimittari, avoin kytkin, "
            "suljettu kytkin, johdin, liitoskohta ja volttimittari.")
    f.line(306, 22, 306, 394, RULE, 1.5, "6 6")
    c1, c2 = 64, 362
    def lead(c, y): page.wire(f, [(c - 44, y), (c + 44, y)])
    for y, name, draw in ((62, r"\text{paristo}", lambda y: page.cell(f, c1, y, vertical=False, plus_first=True)),
                          (152, r"\text{lamppu}", lambda y: page.lamp(f, c1, y)),
                          (242, r"\text{vastus}", lambda y: page.resistor(f, c1, y)),
                          (332, r"\text{ampeerimittari}", lambda y: page.meter(f, c1, y, r"\text{A}"))):
        lead(c1, y); draw(y); f.tex(120, y, name, "start")
    f.tex(c1 - 22, 30, "+", "middle", w=22); f.tex(c1 + 18, 30, "-", "middle", w=22)
    for y, name, draw in ((46, r"\text{avoin kytkin}", lambda y: page.switch(f, c2 - 26, c2 + 26, y)),
                          (122, r"\text{suljettu kytkin}", lambda y: page.switch(f, c2 - 26, c2 + 26, y, closed=True)),
                          (198, r"\text{johdin}", lambda y: None),
                          (274, r"\text{liitoskohta}", lambda y: (page.wire(f, [(c2, y), (c2, y + 34)]), page.node(f, c2, y))),
                          (368, r"\text{volttimittari}", lambda y: page.meter(f, c2, y, r"\text{V}"))):
        lead(c2, y); draw(y); f.tex(416, y, name, "start")
    return f.svg()


def lamp_current():
    """The example's situation: the lamp's circuit with the given current and time."""
    f = Fig("kal-lampi", 440, "Paristo, suljettu kytkin ja lamppu samassa silmukassa. Virta on 0,25 ampeeria, ja lamppu palaa "
            "12 minuuttia.", width=420, size=32)
    L, R, T, B = 50, 370, 140, 340
    page.wire(f, [(L, T), (R, T), (R, B), (L, B), (L, T)])
    for x in (110, 160): page.cell(f, x, B, vertical=False, plus_first=False)
    page.switch(f, 250, 320, B, closed=True)
    page.lamp(f, 210, T, 30)
    page.i_arrow(f, 350, T - 34, 260, T - 34)
    f.tex(305, T - 82, r"I = 0{,}25\,\text{A}", "middle", page.CURRENT, w=200)
    f.tex(210, 240, r"t = 12\,\text{min}", "middle", w=200)
    return crop(f.svg(), 25, 20, 370, 370)


def voltage():
    """The page's figure with the voltage label wide enough to stay on one line when it is enlarged."""
    svg = page.jannite()
    svg, k = re.subn(r'<foreignObject x="12" y="([\d.]+)" width="106"', r'<foreignObject x="-42" y="\1" width="160"', svg)
    assert k == 1
    return crop(svg, -45, 0, 645, 346)


def everyday():
    """The three voltages of the table: an AA cell, a phone battery and a car battery."""
    f = Fig("kal61-everyday", 560, "AA-paristo 1,5 volttia, puhelimen akku 3,7 volttia ja auton akku 12 volttia.", size=36)
    # AA cell
    f.rect(80, 70, 90, 190, "#2f6fbf", INK, 3, 10)
    f.rect(108, 50, 34, 20, "#d0d5db", INK, 3, 3)
    f.rect(80, 215, 90, 45, "#d0d5db", INK, 3, 6)
    f.tex(125, 130, r"+", "middle", WHITE, 46)
    f.tex(125, 305, r"1{,}5\,\text{V}", "middle", INK, 40, 170)
    # phone
    f.rect(245, 60, 120, 205, "#1f2933", INK, 3, 20)
    f.rect(255, 78, 100, 160, "#eef0f2", None, 0, 6)
    f.rect(284, 130, 42, 66, "none", INK, 4, 6); f.rect(296, 120, 18, 10, INK)
    f.rect(290, 165, 30, 26, "#2f9e44")
    f.circle(305, 251, 6, "#eef0f2")
    f.tex(305, 305, r"3{,}7\,\text{V}", "middle", INK, 40, 170)
    # car battery
    f.rect(420, 110, 170, 150, "#3a414b", INK, 3, 8)
    f.rect(440, 85, 36, 25, "#c92a2a", INK, 3, 3); f.rect(534, 85, 36, 25, "#1f2933", INK, 3, 3)
    f.tex(458, 140, r"+", "middle", WHITE, 46); f.tex(552, 140, r"-", "middle", WHITE, 46)
    f.tex(505, 305, r"12\,\text{V}", "middle", INK, 40, 170)
    return crop(f.svg(), 60, 30, 550, 310)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'AA-paristo 1,5 volttia, puhelimen akku 3,7 volttia ja auton akku 12 volttia.': 'AA battery 1.5 volts, phone battery 3.7 volts and car battery 12 volts.',
    'Kaksi paristoa vierekkäin: 1,5 voltin paristo ja 3,0 voltin paristo.': 'Two batteries side by side: a 1.5-volt battery and a 3.0-volt battery.',
    'Kaksi paristokennoa, lamppu ja avoin kytkin samassa silmukassa.': 'Two battery cells, a lamp and an open switch in the same loop.',
    'Kaksi paristokennoa, lamppu ja suljettu kytkin samassa silmukassa.': 'Two battery cells, a lamp and a closed switch in the same loop.',
    'Kaksi paristokennoa, vastus ja suljettu kytkin samassa silmukassa.': 'Two battery cells, a resistor and a closed switch in the same loop.',
    'Kytkentäkaavion piirrosmerkit: paristo, lamppu, vastus, ampeerimittari, avoin kytkin, suljettu kytkin, johdin, liitoskohta ja volttimittari.': 'Circuit diagram symbols: battery, lamp, resistor, ammeter, open switch, closed switch, wire, junction and voltmeter.',
    'Paristo, suljettu kytkin ja lamppu samassa silmukassa. Virta on 0,25 ampeeria, ja lamppu palaa 12 minuuttia.': 'A battery, a closed switch and a lamp in the same loop. The current is 0.25 amperes, and the lamp is lit for 12 minutes.',
    'Pylväät: Q A ja Q B ovat yhtä suuret.': 'Bars: Q A and Q B are equal.',
    'Pylväät: Q A on suurempi kuin Q B.': 'Bars: Q A is greater than Q B.',
    'Pylväät: Q B on nolla.': 'Bars: Q B is zero.',
    'Pylväät: Q B on suurempi kuin Q A.': 'Bars: Q B is greater than Q A.',
    'Suljettu virtapiiri: paristo, kytkin ja lamppu. Vapaita elektroneja on koko johdossa, ja siniset nuolet näyttävät, että ne liikkuvat kaikkialla yhtä aikaa.': 'A closed circuit: a battery, a switch and a lamp. There are free electrons all along the wire, and blue arrows show that they move everywhere at the same time.',
    'Yksi paristokenno, lamppu ja suljettu kytkin samassa silmukassa.': 'One battery cell, a lamp and a closed switch in the same loop.',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"everyday": everyday, "symbols": symbols, "lamp-current": lamp_current, "voltage": voltage,
           "title": title, "bars-more-a": bars_more_a, "bars-equal": bars_equal, "bars-zero": bars_zero, "bars-more-b": bars_more_b,
           "loop-open": loop_open, "loop-resistor": loop_resistor, "loop-right": loop_right, "loop-one": loop_one,
           "spread": spread, "two-batteries": two_batteries}
