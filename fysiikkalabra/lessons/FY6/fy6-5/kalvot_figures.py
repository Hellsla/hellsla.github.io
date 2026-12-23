"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The circuit symbols (wire, resistor,
source, node, meter, current arrowhead), the bird and the colours are those of the page's figures.py."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, IRON, METAL_EDGE, ICE

_spec = importlib.util.spec_from_file_location("fy65_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
CUR, POT = P.CUR, P.POT


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def fig(fid, h, label, size=32):
    f = Fig(fid, h, label, size=size)
    f.wcover = 10
    return f


def _signs(f, x, y):
    f.tex(x - 42, y - 22, "+", "middle", w=30); f.tex(x - 42, y + 26, "-", "middle", w=30)


def title():
    f = fig("kal65-title", 430, "Kytkentäkaavio: jännitelähde, vastus R1 ja sen jälkeen rinnan vastukset R2 ja R3. Pääjohtimen virta I1 jakautuu haaravirroiksi I2 ja I3.", 34)
    L, R, T, B, xj, mid = 80, 530, 100, 380, 330, 240
    P.wire(f, (L, mid - 8), (L, T), (R, T), (R, B), (L, B), (L, mid + 8))
    P.wire(f, (xj, T), (xj, B))
    P.source(f, L, mid); _signs(f, L, mid)
    f.tex(L + 36, mid, "U", "start", w=40)
    P.resistor(f, 205, T); P.resistor(f, xj, mid, True); P.resistor(f, R, mid, True)
    P.node(f, xj, T); P.node(f, xj, B)
    f.tex(205, T + 42, "R_1", "middle", w=70)
    f.tex(xj + 24, mid, "R_2", "start", w=60); f.tex(R + 24, mid, "R_3", "start", w=60)
    def i1():
        f.block_arrow(110, T - 34, 215, T - 34, CUR, 24, 40, 26)
        f.tex(250, T - 40, "I_1", "middle", CUR, w=60)
    def i2():
        f.block_arrow(xj - 30, 125, xj - 30, 200, CUR, 16, 32, 22)
        f.tex(xj - 72, 160, "I_2", "middle", CUR, w=60)
    def i3():
        f.block_arrow(R - 30, 125, R - 30, 200, CUR, 8, 22, 18)
        f.tex(R - 66, 160, "I_3", "middle", CUR, w=60)
    step(f, "1", i1); step(f, "2", i2); step(f, "3", i3)
    return crop(f.svg(), 8, 20, 612, 390)


def junction_080():
    f = fig("kal65-j080", 340, "Haarautumispisteeseen tulee virta 0,80 ampeeria, ja johdin jakautuu kahteen haaraan.", 36)
    jx, jy = 270, 170
    P.wire(f, (40, jy), (jx, jy)); P.wire(f, (560, 60), (400, 60), (jx, jy), (400, 280), (560, 280))
    P.node(f, jx, jy)
    f.block_arrow(70, jy - 34, 210, jy - 34, CUR, 24, 44, 28)
    f.tex(140, jy - 78, r"0{,}80\,\text{A}", "middle", CUR, w=190)
    f.arrow(420, 34, 520, 34, CUR, 5, 20); f.arrow(420, 306, 520, 306, CUR, 5, 20)
    f.tex(470, 98, r"0{,}50\,\text{A}\,?", "middle", CUR, w=220)
    f.tex(470, 240, r"0{,}50\,\text{A}\,?", "middle", CUR, w=220)
    return crop(f.svg(), 10, 0, 580, 340)


def meters():
    f = fig("kal65-meters", 440, "Paristoon on kytketty sarjaan lamppu ja vastus. Virtamittari ennen lamppua näyttää 0,40 ampeeria; toisen mittarin lukema lampun ja vastuksen välissä kysytään.", 36)
    L, R, T, B, mid = 90, 560, 110, 360, 235
    P.wire(f, (L, mid - 8), (L, T), (R, T), (R, B), (L, B), (L, mid + 8))
    P.source(f, L, mid); _signs(f, L, mid)
    P.meter(f, 175, T, "A")
    lx = 305
    f.circle(lx, T, 28, WHITE, INK, 3)
    f.line(lx - 20, T - 20, lx + 20, T + 20, INK, 3); f.line(lx - 20, T + 20, lx + 20, T - 20, INK, 3)
    P.meter(f, 430, T, "A")
    P.resistor(f, R, mid, True)
    f.tex(175, T - 56, r"0{,}40\,\text{A}", "middle", CUR, w=180)
    f.tex(430, T - 56, "?", "middle", CUR, w=60)
    f.tex(lx, T + 60, r"\text{lamppu}", "middle", INK, w=160)
    f.tex(R - 30, mid, r"\text{vastus}", "end", INK, w=150)
    P.current_head(f, 300, B, "l")
    return crop(f.svg(), 14, 20, 592, 370)


def zero():
    f = fig("kal65-zero", 420, "Pisteiden A, B ja F potentiaalit tasoina. Kun nollakohta on miinusnapa, ne ovat 9,0 V, 6,0 V ja 0 V; kun nollakohta on B, ne ovat 3,0 V, 0 V ja miinus 6,0 V. Tasojen väliset erot eivät muutu.", 34)
    ys = {"A": 80, "B": 160, "F": 320}
    for name, y in ys.items():
        f.line(100, y, 270, y, INK, 5)
        f.tex(70, y, name, "middle", w=40)
    for y0, y1, t in ((80, 160, r"3{,}0\,\text{V}"), (160, 320, r"6{,}0\,\text{V}")):
        f.arrow(125, y0 + 40 if False else y1 - 4, 125, y0 + 4, MUTED, 3, 14)
        f.tex(140, (y0 + y1) / 2, t, "start", MUTED, w=130)
    def col(x, head, vals):
        f.tex(x, 28, head, "middle", POT, w=200)
        for name, v in vals:
            f.tex(x, ys[name], v + r"\,\text{V}", "middle", POT, w=130)
    step(f, "f", lambda: col(370, r"\text{nolla: } F", [("A", "9{,}0"), ("B", "6{,}0"), ("F", "0")]))
    step(f, "b", lambda: col(530, r"\text{nolla: } B", [("A", "3{,}0"), ("B", "0"), ("F", "-6{,}0")]))
    return crop(f.svg(), 30, 0, 580, 355)


def _example(f, solved):
    L, R, T, B, xj, mid = 90, 500, 110, 370, 320, 240
    P.wire(f, (L, mid - 8), (L, T), (R, T), (R, B), (L, B), (L, mid + 8))
    P.wire(f, (xj, T), (xj, B))
    P.source(f, L, mid); _signs(f, L, mid)
    f.tex(L + 34, mid, r"12\,\text{V}", "start", w=110)
    P.resistor(f, 205, T); P.resistor(f, xj, mid, True); P.resistor(f, R, mid, True)
    P.node(f, xj, T); P.node(f, xj, B)
    f.tex(205, T + 44, r"R_1 = 20\,\Omega", "middle", w=190)
    f.tex(xj + 22, mid - 22, "R_2", "start", w=60); f.tex(xj + 22, mid + 22, r"60\,\Omega", "start", w=100)
    f.tex(R + 22, mid - 22, "R_3", "start", w=60); f.tex(R + 22, mid + 22, r"30\,\Omega", "start", w=100)
    f.tex(xj, T - 34, "B", "middle", POT if solved else INK, w=40)
    f.tex(215, B + 32, r"0\,\text{V}", "middle", POT, w=100)


def example():
    f = fig("kal65-ex", 440, "Kytkentäkaavio: 12 voltin lähde, vastus R1 = 20 ohmia, haarautumispiste B ja rinnan vastukset R2 = 60 ohmia ja R3 = 30 ohmia; miinusnapa on nollakohta.")
    _example(f, False)
    return crop(f.svg(), 14, 45, 586, 380)


def example_solved():
    f = fig("kal65-exs", 440, "Sama kytkentä ratkaistuna: pisteen B potentiaali 6,0 V, virrat I1 = 0,30 A, I2 = 0,10 A ja I3 = 0,20 A.")
    _example(f, True)
    f.tex(430, 76, r"6{,}0\,\text{V}", "middle", POT, w=140)
    f.block_arrow(120, 72, 190, 72, CUR, 20, 34, 22)
    f.tex(232, 68, "I_1", "middle", CUR, w=60)
    f.block_arrow(290, 284, 290, 344, CUR, 7, 20, 16)
    f.tex(256, 312, "I_2", "middle", CUR, w=60)
    f.block_arrow(470, 284, 470, 344, CUR, 14, 28, 20)
    f.tex(432, 312, "I_3", "middle", CUR, w=60)
    return crop(f.svg(), 14, 38, 586, 387)


def bird():
    f = fig("kal65-bird", 420, "Lintu istuu paljaalla suurjännitejohdolla. Jalat ovat saman johtimen kahdessa kohdassa; lähes koko virta kulkee johdinta pitkin.", 36)
    f.rect(0, 0, 600, 420, ICE, None, 0, 14)
    y = 250
    f.line(20, y, 580, y, INK, 7)
    P.bird(f, 300, y - 3, 3.0)
    for x in (285, 315):
        f.circle(x, y, 7, POT, WHITE, 2)
    f.block_arrow(50, y + 60, 550, y + 60, CUR, 22, 44, 30)
    f.tex(300, y + 118, r"\text{lähes koko virta}", "middle", CUR, w=380)
    return crop(f.svg(), 0, 40, 600, 370)


def two_series():
    f = fig("kal65-two", 360, "Yhden silmukan piiri: jännitelähde ja sarjassa vastukset R1 = 20 ohmia ja R2 = 10 ohmia.", 36)
    L, R, T, B, mid = 80, 540, 100, 300, 200
    P.wire(f, (L, mid - 8), (L, T), (R, T), (R, B), (L, B), (L, mid + 8))
    P.source(f, L, mid); _signs(f, L, mid)
    f.tex(L + 36, mid, "U", "start", w=40)
    P.resistor(f, 200, T); P.resistor(f, 440, T)
    f.tex(200, T - 40, r"R_1 = 20\,\Omega", "middle", w=190)
    f.tex(440, T - 40, r"R_2 = 10\,\Omega", "middle", w=190)
    P.current_head(f, 320, B, "l")
    f.tex(320, B - 34, "I", "middle", CUR, w=40)
    return crop(f.svg(), 8, 25, 562, 310)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Haarautumispisteeseen tulee virta 0,80 ampeeria, ja johdin jakautuu kahteen haaraan.': 'A current of 0.80 amperes arrives at a junction, and the wire splits into two branches.',
    'Kytkentäkaavio: 12 voltin lähde, vastus R1 = 20 ohmia, haarautumispiste B ja rinnan vastukset R2 = 60 ohmia ja R3 = 30 ohmia; miinusnapa on nollakohta.': 'Circuit diagram: a 12-volt source, resistor R1 = 20 ohms, junction B and the parallel resistors R2 = 60 ohms and R3 = 30 ohms; the negative terminal is the zero point.',
    'Kytkentäkaavio: jännitelähde, vastus R1 ja sen jälkeen rinnan vastukset R2 ja R3. Pääjohtimen virta I1 jakautuu haaravirroiksi I2 ja I3.': 'Circuit diagram: a voltage source, resistor R1 and after it the parallel resistors R2 and R3. The current I1 of the main wire splits into the branch currents I2 and I3.',
    'Lintu istuu paljaalla suurjännitejohdolla. Jalat ovat saman johtimen kahdessa kohdassa; lähes koko virta kulkee johdinta pitkin.': 'A bird sits on a bare high-voltage line. Its feet are at two points of the same conductor; almost all the current flows along the conductor.',
    'Paristoon on kytketty sarjaan lamppu ja vastus. Virtamittari ennen lamppua näyttää 0,40 ampeeria; toisen mittarin lukema lampun ja vastuksen välissä kysytään.': 'A lamp and a resistor are connected in series to a battery. An ammeter before the lamp reads 0.40 amperes; the reading of a second meter between the lamp and the resistor is asked for.',
    'Pisteiden A, B ja F potentiaalit tasoina. Kun nollakohta on miinusnapa, ne ovat 9,0 V, 6,0 V ja 0 V; kun nollakohta on B, ne ovat 3,0 V, 0 V ja miinus 6,0 V. Tasojen väliset erot eivät muutu.': 'The potentials of points A, B and F as levels. With the zero point at the negative terminal they are 9.0 V, 6.0 V and 0 V; with the zero point at B they are 3.0 V, 0 V and minus 6.0 V. The differences between the levels do not change.',
    'Sama kytkentä ratkaistuna: pisteen B potentiaali 6,0 V, virrat I1 = 0,30 A, I2 = 0,10 A ja I3 = 0,20 A.': 'The same circuit solved: the potential of point B is 6.0 V, the currents I1 = 0.30 A, I2 = 0.10 A and I3 = 0.20 A.',
    'Yhden silmukan piiri: jännitelähde ja sarjassa vastukset R1 = 20 ohmia ja R2 = 10 ohmia.': 'A single-loop circuit: a voltage source and in series the resistors R1 = 20 ohms and R2 = 10 ohms.',
    'lamppu': 'lamp',
    'lähes koko virta': 'almost all the current',
    'nolla: ': 'zero: ',
    'vastus': 'resistor',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"two-series": two_series, "title": title, "junction-080": junction_080, "meters": meters, "zero": zero, "example": example,
           "example-solved": example_solved, "bird": bird}
