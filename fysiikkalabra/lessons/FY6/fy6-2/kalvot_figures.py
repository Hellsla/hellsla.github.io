"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Circuit symbols and colours are those
of the page's figures (figures.py of this chapter is loaded and its battery, lamp, meter and wires are used)."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, WHITE, RULE_LIGHT, IRON, GLASS, HOT

_spec = importlib.util.spec_from_file_location("fy62_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
CURRENT = page.CURRENT


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    f = Fig("kal62-title", 440, "Piiri, jossa virtamittari A on sarjassa ja jännitemittari V lampun rinnalla.", size=30)
    x0, x1, yt, yb = 70, 450, 190, 370
    page.wire(f, (248, yb), (x0, yb), (x0, yt), (x1, yt), (x1, yb), (272, yb))
    page.lamp(f, 330, yt, True, "kal62t", r=30)
    page.battery(f, 260, yb)
    page.current_arrow(f, x0, 290, 0, -1, "I")

    def amp():
        page.meter(f, 160, yt, "A", r=34)

    def volt():
        page.wire(f, (260, yt), (260, 90), (400, 90), (400, yt))
        page.node(f, 260, yt); page.node(f, 400, yt)
        page.meter(f, 330, 90, "V", r=34)
    step(f, "A", amp); step(f, "V", volt)
    return crop(f.svg(), 36, 26, 448, 400)


def gaps():
    f = Fig("kal62-gaps", 360, "Paristo, lamppu ja vastus peräkkäin. Kohta 1 on pariston ja lampun välissä, kohta 2 lampun ja vastuksen välissä.", size=32)
    x0, x1, yt, yb = 60, 440, 110, 300
    page.wire(f, (238, yb), (x0, yb), (x0, yt), (x1, yt), (x1, yb), (262, yb))
    page.lamp(f, 250, yt, False, "kal62g", r=28)
    f.rect(x1 - 15, 165, 30, 80, WHITE, INK, 3)
    page.battery(f, 250, yb)
    for x, k in ((140, "1"), (355, "2")):
        f.circle(x, yt, 26, WHITE, HOT, 4)
        f.tex(x, yt, r"\text{" + k + "}", "middle", HOT, 32)
    f.tex(140, 55, r"\text{A?}", "middle", INK, 32)
    f.tex(355, 55, r"\text{A?}", "middle", INK, 32)
    return crop(f.svg(), 26, 24, 448, 338)


def readings():
    """The page's model (three cells, 200 mA range): the same reading in both gaps."""
    f = Fig("kal62-read", 420, "Virtamittari näyttää 97,8 mA sekä kohdassa 1 että kohdassa 2.", size=32)
    x0, x1, yt, yb = 60, 440, 130, 310
    page.wire(f, (238, yb), (x0, yb), (x0, yt), (x1, yt), (x1, yb), (262, yb))
    page.lamp(f, 248, yt, True, "kal62q", r=28)
    f.rect(x1 - 15, 180, 30, 80, WHITE, INK, 3)
    page.battery(f, 250, yb)
    for x, k in ((130, "1"), (366, "2")):
        f.circle(x, yt, 26, WHITE, HOT, 4)
        f.tex(x, yt, r"\text{" + k + "}", "middle", HOT, 32)

    def values():
        for x in (130, 366):
            f.tex(x, 56, r"97{,}8\,\text{mA}", "middle", CURRENT, 34, 200)
    step(f, "v", values)
    return crop(f.svg(), 26, 24, 448, 340)


def _resistor(f, x1, yt, yb):
    """The model's 30 ohm resistor in series with the lamp, on the right side of the loop."""
    y = (yt + yb) / 2
    f.rect(x1 - 15, y - 34, 30, 68, WHITE, INK, 3)


def _meter_loop(fid, label, parallel):
    f = Fig(fid, 420, label, size=36)
    x0, x1, yt, yb = 70, 430, 210, 330
    _lamp_loop(f, fid, x0, x1, yt, yb)
    _resistor(f, x1, yt, yb)
    if parallel:
        page.lamp(f, 250, yt, True, fid, r=28)
        page.wire(f, (170, yt), (170, 104), (330, 104), (330, yt))
        page.node(f, 170, yt); page.node(f, 330, yt)
        page.meter(f, 250, 104, "V", r=36)
    else:
        page.lamp(f, 330, yt, False, fid, r=28)
        page.meter(f, 165, yt, "V", r=36)

    def value():
        f.tex(250, 36, r"1{,}50\,\text{V}" if parallel else r"4{,}50\,\text{V}", "middle", INK, 44, 220)
    step(f, "v", value)
    return crop(f.svg(), 36, 0, 428, 380)


def across():
    return _meter_loop("kal62-par", "Jännitemittari lampun rinnalla näyttää 1,50 V, ja lamppu palaa. Sarjassa lampun kanssa on vastus.", True)


def _opt(fid, label, h1, h2):
    f = Fig(fid, 300, label, size=40)
    base = 230
    f.line(90, base, 510, base, INK, 5)
    for x, h, k in ((200, h1, "1"), (400, h2, "2")):
        if h: f.rect(x - 55, base - h, 110, h, CURRENT, INK, 3, 4)
        else: f.line(x - 55, base - 4, x + 55, base - 4, CURRENT, 10)
        f.tex(x, base + 36, r"\text{" + k + "}", "middle")
    return crop(f.svg(), 60, 30, 480, 270)


def opt_a(): return _opt("kal62-oa", "Lukema 2 on pienempi kuin lukema 1.", 170, 95)
def opt_b(): return _opt("kal62-ob", "Lukemat 1 ja 2 ovat yhtä suuret.", 140, 140)
def opt_c(): return _opt("kal62-oc", "Lukema 2 on suurempi kuin lukema 1.", 95, 170)
def opt_d(): return _opt("kal62-od", "Lukema 2 on nolla.", 140, 0)


def _lamp_loop(f, fid, x0, x1, yt, yb):
    page.wire(f, (238, yb), (x0, yb), (x0, yt), (x1, yt), (x1, yb), (262, yb))
    page.battery(f, 250, yb)


def reversed_leads():
    f = Fig("kal62-rev", 380, "Jännitemittari lampun rinnalla. Punainen johto on lampun siinä navassa, joka on kauempana pariston plusnavasta.", size=32)
    x0, x1, yt, yb = 70, 430, 200, 330
    _lamp_loop(f, "kal62r", x0, x1, yt, yb)
    page.lamp(f, 250, yt, True, "kal62r", r=28)
    f.path(f"M222,86 L170,86 L170,{yt}", "none", INK, 7)
    f.path(f"M278,86 L330,86 L330,{yt}", "none", HOT, 7)
    f.path(f"M170,{yt} L222,{yt} M278,{yt} L330,{yt}", "none", INK, 3)
    f.circle(170, yt, 8, INK); f.circle(330, yt, 8, HOT)
    # the meter's black lead starts at the left terminal of the meter, the red lead at the right one
    page.meter(f, 250, 86, "V", r=36)
    f.tex(152, 130, r"\text{musta}", "end", INK, 30, 110)
    f.tex(348, 130, r"\text{punainen}", "start", HOT, 30, 160)
    return crop(f.svg(), 20, 20, 500, 362)


def ammeter_across():
    f = Fig("kal62-across", 380, "Virtamittari A on kytketty lampun rinnalle. Sarjassa lampun kanssa on vastus.", size=32)
    x0, x1, yt, yb = 70, 430, 200, 330
    _lamp_loop(f, "kal62x", x0, x1, yt, yb)
    _resistor(f, x1, yt, yb)
    page.lamp(f, 250, yt, False, "kal62x", r=28)
    page.wire(f, (160, yt), (160, 80), (340, 80), (340, yt))
    page.node(f, 160, yt); page.node(f, 340, yt)
    page.meter(f, 250, 80, "A", r=36)

    def flow():
        page.current_arrow(f, 160, 130, 0, -1, None, big=True)
        page.current_arrow(f, 340, 140, 0, 1, None, big=True)
        page.current_arrow(f, x0, 252, 0, -1, r"\text{suuri }I", big=True)
    step(f, "v", flow)
    return crop(f.svg(), 36, 14, 428, 366)


def volt_series():
    f = Fig("kal62-vser", 380, "Jännitemittari V on sarjassa lampun ja vastuksen kanssa, pariston jännite on 4,5 volttia.", size=32)
    x0, x1, yt, yb = 70, 430, 130, 290
    _lamp_loop(f, "kal62v", x0, x1, yt, yb)
    _resistor(f, x1, yt, yb)
    page.lamp(f, 330, yt, False, "kal62v", r=28)
    page.meter(f, 165, yt, "V", r=36)
    f.tex(250, yb + 62, r"4{,}5\,\text{V}", "middle", INK, 34, 180)

    def none():
        f.tex(250, 210, r"I \approx 0", "middle", CURRENT, 38, 180)
    step(f, "v", none)
    return crop(f.svg(), 36, 66, 428, 318)


def _display(f, x, y, w, h, value, unit, name):
    f.rect(x, y, w, h, IRON, INK, 3, 16)
    f.rect(x + 16, y + 14, w - 32, h - 80, RULE_LIGHT, INK, 2, 8)
    f.tex(x + w - 98, y + 14 + (h - 80) / 2, value, "end", INK, 64, 260)
    f.tex(x + w - 80, y + 24 + (h - 80) / 2, r"\text{" + unit + "}", "start", INK, 36)
    f.tex(x + w / 2, y + h - 34, name, "middle", WHITE, 34, w - 20)


def ranges():
    f = Fig("kal62-ranges", 620, "Kolme näyttöä: alueella 20 V lukema 1,50 V, alueella 2 V lukema 1,500 V, ja yli alueen menevä jännite näkyy merkintänä OL.", size=34)
    _display(f, 100, 20, 400, 180, r"1{,}50", "V", r"\text{alue }20\,\text{V}")
    _display(f, 100, 220, 400, 180, r"1{,}500", "V", r"\text{alue }2\,\text{V}")
    _display(f, 100, 420, 400, 180, r"\text{OL}", "V", r"\text{alue }2\,\text{V, yli alueen}")
    return crop(f.svg(), 70, -10, 460, 640)


def two_displays():
    f = Fig("kal62-two", 420, "Saman lampun jännite kahdella alueella: 1,50 V alueella 20 V ja 1,500 V alueella 2 V.", size=34)
    _display(f, 100, 20, 400, 180, r"1{,}50", "V", r"\text{alue }20\,\text{V}")
    _display(f, 100, 220, 400, 180, r"1{,}500", "V", r"\text{alue }2\,\text{V}")
    return crop(f.svg(), 70, -10, 460, 440)


def small_reading():
    f = Fig("kal62-small", 260, "Näyttö: alueella 2 V lukema 0,100 V.", size=34)
    _display(f, 100, 30, 400, 190, r"0{,}100", "V", r"\text{alue }2\,\text{V}")
    return crop(f.svg(), 70, 0, 460, 250)


def big_range():
    f = Fig("kal62-big", 260, "Näyttö: alueella 10 A lukema 0,02 A.", size=34)
    _display(f, 100, 30, 400, 190, r"0{,}02", "A", r"\text{alue }10\,\text{A}")
    return crop(f.svg(), 70, 0, 460, 250)


def limit():
    f = Fig("kal62-limit", 260, "Lukuakselilla lukema x ja sen molemmin puolin virheraja: väli x miinus delta x, x plus delta x.", size=34)
    y = 80
    f.arrow(30, y + 60, 490, y + 60, INK, 3, 16)
    f.rect(100, y - 20, 300, 40, GLASS, INK, 3, 5)
    for x in (100, 400): f.line(x, y - 34, x, y + 72, INK, 3)
    f.circle(250, y, 11, INK, WHITE, 3)
    f.line(250, y + 12, 250, y + 72, INK, 3)
    f.tex(100, y + 108, r"x-\Delta x", "middle", INK, 34, 130)
    f.tex(250, y + 108, r"x", "middle", INK, 34, 50)
    f.tex(400, y + 108, r"x+\Delta x", "middle", INK, 34, 130)
    return crop(f.svg(), 20, 30, 490, 190)


def multimeter():
    """The page's multimeter with the outer jack names moved apart, so they do not run together when enlarged."""
    svg = page.multimeter()
    for old, new in (('x="87.5" y="307.5"', 'x="74" y="307.5"'), ('x="221" y="307.5"', 'x="237" y="307.5"')):
        assert old in svg, old
        svg = svg.replace(old, new)
    return svg


def wrong():
    """The page's figure of the two wrong connections with room for "I ≈ 0" on one line."""
    svg = page.wrong()
    old = 'x="427.5" y="141.5" width="45"'
    assert old in svg
    return svg.replace(old, 'x="395" y="141.5" width="110"')


def bands():
    """The page's error-band figure with the range names a little higher, clear of the end marks."""
    svg = page.error_bands()
    for old, new in (('y="27.5"', 'y="19.5"'), ('y="125.5"', 'y="117.5"')):
        assert old in svg, old
        svg = svg.replace(old, new)
    return svg

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Jännitemittari V on sarjassa lampun ja vastuksen kanssa, pariston jännite on 4,5 volttia.': 'The voltmeter V is in series with the lamp and the resistor; the battery voltage is 4.5 volts.',
    'Jännitemittari lampun rinnalla näyttää 1,50 V, ja lamppu palaa. Sarjassa lampun kanssa on vastus.': 'A voltmeter in parallel with the lamp reads 1.50 V, and the lamp is lit. There is a resistor in series with the lamp.',
    'Jännitemittari lampun rinnalla. Punainen johto on lampun siinä navassa, joka on kauempana pariston plusnavasta.': 'A voltmeter in parallel with the lamp. The red lead is at the lamp terminal that is farther from the positive terminal of the battery.',
    'Kolme näyttöä: alueella 20 V lukema 1,50 V, alueella 2 V lukema 1,500 V, ja yli alueen menevä jännite näkyy merkintänä OL.': 'Three displays: on the 20 V range the reading is 1.50 V, on the 2 V range 1.500 V, and a voltage over the range is shown as OL.',
    'Lukema 2 on nolla.': 'Reading 2 is zero.',
    'Lukema 2 on pienempi kuin lukema 1.': 'Reading 2 is smaller than reading 1.',
    'Lukema 2 on suurempi kuin lukema 1.': 'Reading 2 is greater than reading 1.',
    'Lukemat 1 ja 2 ovat yhtä suuret.': 'Readings 1 and 2 are equal.',
    'Lukuakselilla lukema x ja sen molemmin puolin virheraja: väli x miinus delta x, x plus delta x.': 'On a number line, the reading x with the error limit on both sides: the interval from x minus delta x to x plus delta x.',
    'Näyttö: alueella 10 A lukema 0,02 A.': 'Display: on the 10 A range the reading is 0.02 A.',
    'Näyttö: alueella 2 V lukema 0,100 V.': 'Display: on the 2 V range the reading is 0.100 V.',
    'Piiri, jossa virtamittari A on sarjassa ja jännitemittari V lampun rinnalla.': 'A circuit with the ammeter A in series and the voltmeter V in parallel with the lamp.',
    'Saman lampun jännite kahdella alueella: 1,50 V alueella 20 V ja 1,500 V alueella 2 V.': 'The voltage of the same lamp on two ranges: 1.50 V on the 20 V range and 1.500 V on the 2 V range.',
    'V, yli alueen': 'V, over range',
    'Virtamittari A on kytketty lampun rinnalle. Sarjassa lampun kanssa on vastus.': 'The ammeter A is connected in parallel with the lamp. There is a resistor in series with the lamp.',
    'Virtamittari näyttää 97,8 mA sekä kohdassa 1 että kohdassa 2.': 'The ammeter reads 97.8 mA both at point 1 and at point 2.',
    'musta': 'black',
    'punainen': 'red',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "gaps": gaps, "readings": readings, "across": across, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d,
           "reversed": reversed_leads, "ammeter-across": ammeter_across, "volt-series": volt_series, "ranges": ranges,
           "two-displays": two_displays, "small": small_reading, "big": big_range, "multimeter": multimeter, "wrong": wrong, "bands": bands, "limit": limit}
