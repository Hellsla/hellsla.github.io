"""Pictures of the slide deck of fy14-fotoni (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import importlib.util, pathlib, re
from figlib import Fig, INK, WHITE

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

_here = pathlib.Path(__file__)
k = _load("fy14e5_kit_fotoni", _here.parents[1] / "fy14-fusion-society" / "kalvot_figures.py")     # the drawing helpers of erä 4
page = _load("fy14e5_page_fotoni", _here.with_name("figures.py"))
tex, word, arrow, box, table, cards, photo = k.tex, k.word, k.arrow, k.box, k.table, k.cards, k.photo
RED, BLUE, GREEN, VIOLET, SUN = k.RED, k.BLUE, k.GREEN, k.VIOLET, k.SUN


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def led():
    f = Fig("fy14ft-kv-led", 420, "A LED shines on the metal plate of a photocell; the counter-voltage is set so that the current meter shows zero.", width=900)
    f.circle(130, 140, 60, "#ffa8a8", RED, 7); word(f, 130, 250, "red LED", 40, INK, 250, 50)
    for dy in (-40, 0, 40):
        arrow(f, 215, 140 + dy, 390, 140 + dy, RED, 7, 24)
    box(f, 420, 40, 140, 200, "none", INK, 6); box(f, 450, 70, 24, 140, "#adb5bd", INK, 3, 4)
    word(f, 490, 280, "photocell", 40, INK, 260, 50)
    f.line(560, 140, 690, 140, INK, 6)
    f.circle(765, 140, 70, "none", INK, 7); tex(f, 765, 140, r"0\ \text{A}", 46, INK, 130, 60)
    word(f, 765, 280, "current", 40, INK, 230, 50)
    word(f, 450, 370, "counter-voltage = stopping voltage", 38, VIOLET, 800, 60)
    return f.svg()


def slits():
    f = Fig("fy14ft-kv-sl", 470, "A dim lamp sends single photons towards two slits; behind them is a detector with a question mark.", width=900)
    f.circle(90, 210, 46, "#b2f2bb", GREEN, 7)
    for x in (190, 260):
        f.circle(x, 210, 9, GREEN)
    for a, b in ((20, 150), (180, 240), (270, 400)):
        f.line(360, a, 360, b, INK, 14)
    f.line(720, 30, 720, 390, "#868e96", 20)
    tex(f, 560, 210, "?", 140, VIOLET, 160, 170)
    word(f, 90, 300, "dim lamp", 36, INK, 200, 50); word(f, 360, 440, "two slits", 34, INK, 240, 50)
    word(f, 825, 210, "detector", 34, INK, 160, 50)
    return f.svg()


def bulb():
    f = Fig("fy14ft-kv-bl", 440, "A filament lamp at 7 and at 10 volts.", width=900)
    for x, v, col in ((240, "7", "#ffa94d"), (660, "10", "#ffe066")):
        f.circle(x, 180, 130, "none", INK, 6)
        f.add(f'<path d="M{x - 70},200 q20,-55 35,0 t35,0 t35,0 t35,0" fill="none" stroke="{col}" stroke-width="12"/>')
        box(f, x - 45, 308, 90, 55, "#adb5bd", INK, 4, 8)
        tex(f, x, 405, v + r"\ \text{V}", 50, INK, 200, 60)
    arrow(f, 400, 180, 500, 180, INK, 9, 30)
    return f.svg()


def meter():
    f = Fig("fy14ft-kv-mt", 340, "A digital voltmeter shows 0.93 volts; its smallest step is 0.01 volts.", width=700)
    box(f, 130, 20, 440, 200, "#e9ecef", INK, 7)
    box(f, 170, 55, 360, 130, "none", INK, 4, 8)
    tex(f, 350, 120, r"0.93\ \text{V}", 76, INK, 340, 100)
    word(f, 350, 280, "smallest step 0.01 V", 40, INK, 560, 60)
    return f.svg()


def fitplain():
    """The page's graph without the slope label: the slope is what the next slide asks for."""
    s, n = re.subn(r"<foreignObject(?:(?!</foreignObject>).)*?fit: slope(?:(?!</foreignObject>).)*</foreignObject>", "", own("fit")(), flags=re.S)
    assert n == 1, n
    return s


def data():
    widths, rh = [260, 320, 240], 72
    head = [r"\text{LED}", r"f\ (10^{14}\,\text{Hz})", r"U_\text{s}\ (\text{V})"]
    rows = [["red", "4.80", "0.55"], ["yellow", "5.08", "0.69"], ["green", "5.71", "0.93"], ["blue", "6.38", "1.17"], ["violet", "7.40", "1.60"]]
    w = sum(widths)
    f = Fig("fy14ft-kv-dt", rh * 6 + 6, "Five LEDs: wavelength, frequency and stopping voltage, an invented example.", width=w)
    for r, row in enumerate([head] + [[r"\text{" + a + "}", b, c] for a, b, c in rows]):
        y, x = 3 + r * rh, 0
        if r == 0:
            f.add(f'<rect x="0" y="{y}" width="{w}" height="{rh}" fill="#e9ecef"/>')
        f.line(0, y + rh, w, y + rh, "#adb5bd", 3)
        for c, cell in enumerate(row):
            tex(f, x + widths[c] / 2, y + rh / 2, cell, 38, INK, widths[c], rh - 8)
            x += widths[c]
    return f.svg()


FIGURES = {"hero": hero, "em": own("em"), "fit": own("fit"), "fitplain": fitplain, "data": data, "led": led, "slits": slits, "bulb": bulb, "meter": meter,
           "stations": table("fy14ft-kv-st", "The stations and what they measure.", ["station", "you find"],
                             [["photoelectric", "Planck's constant"], ["electron beam", "e/m"], ["double slit", "single photons"], ["hot filament", "spectrum, temperature"],
                              ["spectra", "lines or continuous"], ["oil drops", "charge steps"]], [320, 420], rh=74),
           "safety": table("fy14ft-kv-sf", "Safety at the stations.", ["at the station", "rule"],
                           [["high voltage", "ask before wiring"], ["thin glass tube", "do not touch"], ["hot lamps", "do not touch"], ["bright LED", "no close look"], ["alpha source", "instructor only"]], [360, 420], rh=76),
           "report": table("fy14ft-kv-rp", "The parts of a lab report in order.", ["part", "says"],
                           [["title, aim", "the question"], ["background", "physics, equation"], ["method", "what you did"], ["results", "tables, graph"],
                            ["analysis", "fit, uncertainty"], ["discussion", "compare, sources"], ["conclusion", "the answer"]], [300, 440], size=36, rh=66)}
