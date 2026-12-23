"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The circuit symbols (wire, source,
resistor, meter, terminals, current arrowhead) and the colours are those of the page's figures.py."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, GOOD, GOOD_LIGHT, HEAT, HEAT_LIGHT, SAND_LIGHT, IRON, ALUMINIUM

_spec = importlib.util.spec_from_file_location("fy69_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
CUR, POT = P.CUR, P.POT


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def fig(fid, h, label, size=34):
    f = Fig(fid, h, label, size=size)
    f.wcover = 10
    return f


TOP, BOT, XC, XB, MID = 90, 370, 100, 450, 230
VALUES = {"U": r"4{,}20\,\text{V}", "R": r"0{,}15\,\Omega", "Rs": r"0{,}10\,\Omega", "E": r"3{,}70\,\text{V}"}
LOW = {"U": r"3{,}6\,\text{V}", "R": r"0{,}40\,\Omega", "Rs": r"0{,}10\,\Omega", "E": r"4{,}04\,\text{V}"}
SYMBOLS = {"U": r"U_\text{lat}", "R": "R", "Rs": r"R_\text{s}", "E": "E"}


def _loop(f, val):
    """The charging circuit of the page (charger, R, battery E and R_s), larger and without current arrows."""
    P.wire(f, (XC, MID - 8), (XC, TOP), (XB, TOP), (XB, 180))
    P.wire(f, (XC, MID + 8), (XC, BOT), (XB, BOT), (XB, 288))
    P.wire(f, (XB, 180), (XB, 272))
    f.rect(XC - 42, MID - 54, 84, 108, SAND_LIGHT, INK, 2.5, rx=8)
    P.wire(f, (XC, MID - 54), (XC, MID - 8)); P.wire(f, (XC, MID + 8), (XC, MID + 54))
    P.source(f, XC, MID)
    f.tex(XC + 54, MID, val["U"], "start", w=170)
    f.rect(245, TOP - 15, 80, 30, WHITE, INK, 3)
    f.tex(285, TOP - 44, val["R"], "middle", w=170)
    f.rect(XB - 46, 130, 92, 200, "none", MUTED, 2, rx=6, extra='stroke-dasharray="7 6"')
    P.resistor(f, XB, 180, vertical=True, length=60, width=26)
    P.source(f, XB, 280)
    f.tex(XB - 58, 180, val["Rs"], "end", w=170)
    f.tex(XB - 58, 280, val["E"], "end", w=170)
    P.terminal(f, XB, 130); P.terminal(f, XB, 330)


def _arrows(f):
    P.head(f, 180, TOP, "r", 13); P.head(f, 390, TOP, "r", 13); P.head(f, 275, BOT, "l", 13)
    f.tex(180, TOP - 40, "I", "middle", CUR, w=36)


def title():
    f = fig("kal69-title", 440, "Latauspiiri: laturi, resistanssi R ja akku, jonka mallissa ovat lähdejännite E ja sisäinen resistanssi Rs. Virta kulkee laturin plusnavasta akun plusnapaan.", 36)
    _loop(f, SYMBOLS)
    f.tex(XC, 424, r"\text{laturi}", "middle", w=130); f.tex(XB, 424, r"\text{akku}", "middle", w=130)
    step(f, "1", lambda: _arrows(f))
    return crop(f.svg(), 25, 15, 500, 435)


def example():
    f = fig("kal69-ex", 440, "Latauspiiri: laturin jännite 4,20 V, laturin ja johtojen resistanssi 0,15 ohmia, kennon sisäinen resistanssi 0,10 ohmia ja lähdejännite 3,70 V.")
    _loop(f, VALUES)
    return crop(f.svg(), 25, 10, 500, 390)


def example_i():
    f = fig("kal69-exi", 440, "Sama latauspiiri: virta I kulkee laturin plusnavasta akun plusnapaan.")
    _loop(f, VALUES); _arrows(f)
    return crop(f.svg(), 25, 10, 500, 390)


def low():
    f = fig("kal69-low", 440, "Kenno, jonka lähdejännite on 4,04 V ja sisäinen resistanssi 0,10 ohmia, on kytketty 0,40 ohmin resistanssin kautta laturiin, jonka jännite on 3,6 V.")
    _loop(f, LOW)
    return crop(f.svg(), 25, 10, 500, 390)


def _opt(key, desc, pts):
    """One graph of the prediction: charging current against time, no numbers."""
    f = fig("kal69-opt-" + key, 520, "Latausvirta ajan funktiona: " + desc + ".", 72)
    X = lambda t: 90 + t * 430
    Y = lambda i: 450 - i * 350
    f.arrow(90, 450, 560, 450, INK, 5, 24); f.arrow(90, 450, 90, 40, INK, 5, 24)
    f.tex(45, 70, "I", "middle", w=50); f.tex(565, 405, "t", "middle", w=50)
    f.path("M" + " L".join(f"{X(t):.1f},{Y(i):.1f}" for t, i in pts), "none", CUR, 10)
    return crop(f.svg(), 5, 20, 595, 470)


T = [k / 40 for k in range(41)]
OPTS = {
    "const": ("virta pysyy samana", [(t, 0.75) for t in T]),
    "rise": ("virta kasvaa", [(t, 0.3 + 0.65 * t) for t in T]),
    "fall": ("virta pienenee, aluksi nopeasti ja sitten hitaammin", [(t, 0.92 * math.exp(-1.5 * t)) for t in T]),
    "hump": ("virta kasvaa ensin ja pienenee sitten", [(t, 0.2 + 0.7 * math.sin(math.pi * t)) for t in T]),
}


def current():
    """The model's charging current of the empty cell (4,5 V, 0,40 ohm): 2,2 A e^(-0,8 t/h) until full."""
    f = fig("kal69-it", 460, "Mallin latausvirta ajan funktiona: tyhjä kenno, laturi 4,5 V. Virta on alussa 2,2 A, tunnin kuluttua noin 1,0 A ja juuri ennen täyttymistä 0,60 A, jolloin laturi katkaisee virran.", 34)
    X = lambda t: 100 + t / 2.0 * 450
    Y = lambda i: 380 - i / 2.5 * 320
    for i in (1, 2):
        f.line(100, Y(i), 550, Y(i), "#e3dccb", 2)
        f.tex(82, Y(i), str(i), "end", w=40)
    for t in (1, 2):
        f.line(X(t), 380, X(t), 390, INK, 3)
        f.tex(X(t), 418, str(t), "middle", w=40)
    f.arrow(100, 380, 590, 380, INK, 3, 18); f.arrow(100, 380, 100, 30, INK, 3, 18)
    f.tex(122, 34, r"I\ (\text{A})", "start", w=120)
    f.tex(590, 336, r"t\ (\text{h})", "end", w=120)
    tf = 1.25 * math.log(1.1 / 0.3)
    pts = [(tf * k / 60, 2.2 * math.exp(-0.8 * tf * k / 60)) for k in range(61)]
    f.path("M" + " L".join(f"{X(t):.1f},{Y(i):.1f}" for t, i in pts) + f" L{X(tf):.1f},{Y(0):.1f}", "none", CUR, 6)
    f.circle(X(0), Y(2.2), 9, CUR)
    f.tex(X(0) + 26, Y(2.2) - 4, r"2{,}2\,\text{A}", "start", CUR, w=140)
    f.tex(X(tf) + 8, Y(0.75), r"\text{täysi}", "start", w=110)
    return crop(f.svg(), 45, 5, 560, 440)


def banks():
    f = fig("kal69-banks", 460, "Varavirtalähde, 10 000 mAh ja 3,7 V, sekä kannettavan tietokoneen akku, 4000 mAh ja 11,4 V.", 36)
    f.rect(70, 70, 170, 240, IRON, INK, 3, rx=24)
    f.rect(132, 92, 46, 14, ALUMINIUM, INK, 2, rx=4)
    for k in range(4): f.circle(116 + 26 * k, 278, 7, GOOD_LIGHT)
    f.tex(155, 34, r"\text{varavirtalähde}", "middle", w=270)
    f.tex(155, 355, r"10\,000\,\text{mAh}", "middle", w=260)
    f.tex(155, 405, r"3{,}7\,\text{V}", "middle", POT, w=160)
    f.rect(335, 100, 230, 160, ALUMINIUM, INK, 3, rx=12)
    f.rect(352, 116, 196, 128, "#1f2933", None, 0, rx=4)
    f.path("M305,270 L595,270 L575,310 L325,310 Z", ALUMINIUM, INK, 3)
    f.tex(450, 34, r"\text{kannettava}", "middle", w=240)
    f.tex(450, 355, r"4000\,\text{mAh}", "middle", w=220)
    f.tex(450, 405, r"11{,}4\,\text{V}", "middle", POT, w=160)
    return crop(f.svg(), 0, 0, 620, 440)


def fast():
    """Full charge from empty at three charger voltages (lesson-answers.py, koe3): stored 7,6 Wh and the rest."""
    f = fig("kal69-fast", 480, "Pylväät: täysi lataus tyhjästä laturin jännitteillä 4,4 V, 4,6 V ja 5,0 V. Akkuun varastoituu joka kerta 7,6 Wh; laturi antaa 8,8 Wh, 9,2 Wh ja 10 Wh.", 34)
    Y = lambda w: 390 - w * 31
    for x, u, w in ((100, r"4{,}4\,\text{V}", 8.8), (270, r"4{,}6\,\text{V}", 9.2), (440, r"5{,}0\,\text{V}", 10.0)):
        f.rect(x, Y(7.6), 100, 390 - Y(7.6), GOOD_LIGHT, INK, 2.5)
        f.rect(x, Y(w), 100, Y(7.6) - Y(w), HEAT_LIGHT, INK, 2.5)
        f.tex(x + 50, 424, u, "middle", w=140)
    f.line(70, 390, 570, 390, INK, 3)
    f.rect(70, 22, 30, 30, GOOD_LIGHT, INK, 2.5); f.tex(112, 37, r"\text{akkuun}", "start", w=170)
    f.rect(300, 22, 30, 30, HEAT_LIGHT, INK, 2.5); f.tex(342, 37, r"\text{sisäenergiaksi}", "start", w=260)
    return crop(f.svg(), 40, 0, 570, 455)


def potential():
    """The page's potential graph without the top gridline, which struck through the labels of the four parts."""
    return re.sub(r'<line x1="9[67]" y1="82\.5" x2="500"[^>]*/>', "", P.potential())

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Kenno, jonka lähdejännite on 4,04 V ja sisäinen resistanssi 0,10 ohmia, on kytketty 0,40 ohmin resistanssin kautta laturiin, jonka jännite on 3,6 V.': 'A cell with a source voltage of 4.04 V and an internal resistance of 0.10 ohms is connected through a resistance of 0.40 ohms to a charger with a voltage of 3.6 V.',
    'Latauspiiri: laturi, resistanssi R ja akku, jonka mallissa ovat lähdejännite E ja sisäinen resistanssi Rs. Virta kulkee laturin plusnavasta akun plusnapaan.': 'Charging circuit: a charger, a resistance R and a battery whose model has the source voltage E and the internal resistance Rs. The current flows from the positive terminal of the charger to the positive terminal of the battery.',
    'Latauspiiri: laturin jännite 4,20 V, laturin ja johtojen resistanssi 0,15 ohmia, kennon sisäinen resistanssi 0,10 ohmia ja lähdejännite 3,70 V.': 'Charging circuit: charger voltage 4.20 V, resistance of charger and wires 0.15 ohms, internal resistance of the cell 0.10 ohms and source voltage 3.70 V.',
    'Latausvirta ajan funktiona: virta kasvaa ensin ja pienenee sitten.': 'Charging current as a function of time: the current first increases and then decreases.',
    'Latausvirta ajan funktiona: virta kasvaa.': 'Charging current as a function of time: the current increases.',
    'Latausvirta ajan funktiona: virta pienenee, aluksi nopeasti ja sitten hitaammin.': 'Charging current as a function of time: the current decreases, quickly at first and then more slowly.',
    'Latausvirta ajan funktiona: virta pysyy samana.': 'Charging current as a function of time: the current stays the same.',
    'Mallin latausvirta ajan funktiona: tyhjä kenno, laturi 4,5 V. Virta on alussa 2,2 A, tunnin kuluttua noin 1,0 A ja juuri ennen täyttymistä 0,60 A, jolloin laturi katkaisee virran.': 'Charging current of the model as a function of time: an empty cell, a 4.5 V charger. The current is 2.2 A at the start, about 1.0 A after an hour and 0.60 A just before the cell is full, when the charger cuts off the current.',
    'Pylväät: täysi lataus tyhjästä laturin jännitteillä 4,4 V, 4,6 V ja 5,0 V. Akkuun varastoituu joka kerta 7,6 Wh; laturi antaa 8,8 Wh, 9,2 Wh ja 10 Wh.': 'Bars: a full charge from empty with charger voltages of 4.4 V, 4.6 V and 5.0 V. Each time 7.6 Wh is stored in the battery; the charger supplies 8.8 Wh, 9.2 Wh and 10 Wh.',
    'Sama latauspiiri: virta I kulkee laturin plusnavasta akun plusnapaan.': 'The same charging circuit: the current I flows from the positive terminal of the charger to the positive terminal of the battery.',
    'Varavirtalähde, 10 000 mAh ja 3,7 V, sekä kannettavan tietokoneen akku, 4000 mAh ja 11,4 V.': 'A power bank, 10,000 mAh and 3.7 V, and a laptop battery, 4000 mAh and 11.4 V.',
    'akkuun': 'to battery',
    'kannettava': 'laptop',
    'sisäenergiaksi': 'to internal energy',
    'täysi': 'full',
    'varavirtalähde': 'power bank',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"potential": potential, "title": title, "ex": example, "ex-i": example_i, "low": low, "it": current, "banks": banks, "fast": fast,
           **{"opt-" + k: (lambda k=k: _opt(k, *OPTS[k])) for k in OPTS}}
