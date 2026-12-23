"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The circuit symbols (wire, resistor,
battery, node, current arrow) and their colours are the functions of the page's figures.py."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE

_spec = importlib.util.spec_from_file_location("fy64_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _series(f, T, B, u="U", r1="R_1", r2="R_2", L=110, R=540):
    mid = (T + B) / 2
    P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
    P.battery(f, L, mid)
    f.tex(L + 40, mid, u, "start", w=140)
    a, b = (L + (R - L) * 0.33, L + (R - L) * 0.76)
    for cx, lab in ((a, r1), (b, r2)):
        P.resistor(f, cx, T); f.tex(cx, T - 38, lab, "middle", w=230)


def _parallel(f, T, M, B, u="U", r1="R_1", r2="R_2", L=110, xa=270, R=510):
    mid = (T + B) / 2
    P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
    P.wire(f, (xa, T), (xa, M), (R, M))
    P.battery(f, L, mid)
    f.tex(L + 40, mid, u, "start", w=140)
    P.node(f, xa, T); P.node(f, R, M)
    cx = (xa + R) / 2
    P.resistor(f, cx, T); f.tex(cx, T - 38, r1, "middle", w=200)
    P.resistor(f, cx, M); f.tex(cx, M - 38, r2, "middle", w=200)


def title():
    f = Fig("kal64-title", 420, "Kytkentäkaavio: vastus R1 sarjassa kahden rinnakkaisen vastuksen R2 ja R3 kanssa; virrat I, I2 ja I3.", size=32)
    L, R, T, B, xa, ym, mid = 90, 540, 100, 370, 310, 240, 235
    P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
    P.wire(f, (xa, T), (xa, ym), (R, ym))
    P.battery(f, L, mid); f.tex(L + 40, mid, "U", "start")
    P.node(f, xa, T); P.node(f, R, ym)
    P.resistor(f, 200, T); f.tex(200, T - 42, "R_1", "middle")
    cx = (xa + R) / 2
    P.resistor(f, cx, T); f.tex(cx, T - 42, "R_2", "middle")
    P.resistor(f, cx, ym); f.tex(cx, ym + 44, "R_3", "middle")
    step(f, "i", lambda: P.current(f, 290, B + 20, 230, B + 20, "I", 200, B + 20))
    step(f, "i2", lambda: P.current(f, 478, T - 18, 522, T - 18, "I_2", 500, T - 46))
    step(f, "i3", lambda: P.current(f, 478, ym - 18, 522, ym - 18, "I_3", 500, ym - 46))
    return crop(f.svg(), 20, 16, 550, 405)


def series_q():
    f = Fig("kal64-serq", 360, "Kytkentäkaavio: 6,0 voltin paristoon on kytketty sarjaan vastukset 100 ohmia ja 50 ohmia.", size=32)
    _series(f, 100, 300, r"6{,}0\,\text{V}", r"R_1 = 100\,\Omega", r"R_2 = 50\,\Omega", L=80, R=530)
    return crop(f.svg(), 20, 25, 550, 310)


def par_q():
    f = Fig("kal64-parq", 400, "Kytkentäkaavio: 6,0 voltin paristoon on kytketty vastus R1, 100 ohmia, ja sen rinnalle vastus R2, 100 ohmia.", size=32)
    _parallel(f, 100, 220, 340, r"6{,}0\,\text{V}", r"R_1 = 100\,\Omega", r"R_2 = 100\,\Omega", L=80, xa=300, R=530)
    return crop(f.svg(), 20, 25, 550, 350)


def broken_series():
    f = Fig("kal64-brs", 360, "Sarjaankytkentä, jossa toinen vastus on katkennut: virralla ei ole kulkureittiä.", size=34)
    _series(f, 100, 300, L=80, R=530)
    x = 80 + 450 * 0.76
    f.line(x - 15, 85, x + 15, 115, P.CURRENT, 6); f.line(x + 15, 85, x - 15, 115, P.CURRENT, 6)
    f.tex(x, 160, r"\text{katkos}", "middle", INK, w=200)
    return crop(f.svg(), 20, 25, 550, 310)


def broken_parallel():
    f = Fig("kal64-brp", 360, "Rinnankytkentä, jossa toisen haaran vastus on katkennut: toisen haaran kautta on yhä kulkureitti.", size=34)
    _parallel(f, 100, 220, 300, L=80, xa=270, R=530)
    f.line(385, 205, 415, 235, P.CURRENT, 6); f.line(415, 205, 385, 235, P.CURRENT, 6)
    f.tex(400, 270, r"\text{katkos}", "middle", INK, w=200)
    return crop(f.svg(), 20, 25, 550, 310)


def both():
    f = Fig("kal64-both", 600, "Ylhäällä sarjaankytkentä, jossa sama virta I kulkee vastusten R1 ja R2 läpi; alhaalla rinnankytkentä, jossa virta I jakautuu haaravirroiksi I1 ja I2.", size=36)
    def ser():
        _series(f, 80, 220, L=80, R=530)
        P.current(f, 330, 240, 282, 240, "I", 306, 268)
    def par():
        f.add('<g transform="translate(0 290)">')
        _parallel(f, 90, 190, 270, L=80, xa=270, R=530)
        P.current(f, 140, 72, 188, 72, "I", 165, 42)
        P.current(f, 462, 72, 510, 72, "I_1", 500, 42)
        P.current(f, 462, 172, 510, 172, "I_2", 500, 142)
        f.add("</g>")
    step(f, "s", ser); step(f, "r", par)
    return crop(f.svg(), 20, 16, 540, 560)


def mixed_steps():
    """The page's mixed circuit and, under it, the same with R2 and R3 replaced by R23 (the page's symbols)."""
    f = Fig("kal64-mixsteps", 660, "Kytkentä, jossa R1 on sarjassa rinnakkaisten vastusten R2 ja R3 kanssa, ja sen alla sama kytkentä, jossa R2 ja R3 on korvattu vastuksella R23.", size=36)
    def top():
        L, R, T, B, xa, ym, mid = 100, 500, 90, 300, 300, 195, 195
        P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
        P.wire(f, (xa, T), (xa, ym), (R, ym))
        P.battery(f, L, mid); f.tex(L + 36, mid, "U", "start")
        P.node(f, xa, T); P.node(f, R, ym)
        P.resistor(f, 200, T); f.tex(200, T - 46, "R_1", "middle")
        P.resistor(f, 400, T); f.tex(400, T - 46, "R_2", "middle")
        P.resistor(f, 400, ym); f.tex(400, ym + 48, "R_3", "middle")
    def low():
        L, R, T, B, mid = 100, 500, 440, 620, 530
        P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
        P.battery(f, L, mid); f.tex(L + 36, mid, "U", "start")
        P.resistor(f, 200, T); f.tex(200, T - 46, "R_1", "middle")
        P.resistor(f, R, mid, vertical=True); f.tex(R - 24, mid, "R_{23}", "end", w=100)
    top(); low()
    return crop(f.svg(), 30, 12, 500, 630)


def replace():
    f = Fig("kal64-repl", 520, "Ylhäällä paristo ja kaksi vastusta sarjassa, alhaalla sama paristo ja yksi vastus R, josta paristo antaa saman virran.", size=34)
    _series(f, 80, 220, L=110, R=510)
    P.current(f, 340, 240, 290, 240, "I", 315, 266)
    mid, T, B, L, R = 420, 350, 490, 110, 510
    P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
    P.battery(f, L, mid); f.tex(L + 40, mid, "U", "start")
    P.resistor(f, 335, T); f.tex(335, T - 38, "R", "middle")
    P.current(f, 340, B + 20, 290, B + 20, "I", 315, B + 46)
    return crop(f.svg(), 40, 8, 500, 560)


def low_high():
    f = Fig("kal64-lowhigh", 400, "Kytkentäkaavio: vastukset 10 ohmia ja 1000 ohmia on kytketty rinnan paristoon.", size=32)
    _parallel(f, 100, 220, 340, "U", r"10\,\Omega", r"1000\,\Omega", L=80, xa=280, R=530)
    return crop(f.svg(), 20, 25, 550, 350)


def two_series():
    f = Fig("kal64-tworow", 360, "Kytkentäkaavio: 6,0 voltin paristoon on kytketty sarjaan vastukset 10 ohmia ja 20 ohmia.", size=32)
    _series(f, 100, 300, r"6{,}0\,\text{V}", r"10\,\Omega", r"20\,\Omega", L=80, R=530)
    return crop(f.svg(), 20, 25, 550, 310)


def _example(f, lab):
    L, R, T, B, xa, ym, mid = 80, 540, 100, 340, 300, 220, 220
    P.wire(f, (L, mid - 14), (L, T), (R, T), (R, B), (L, B), (L, mid + 14))
    P.wire(f, (xa, T), (xa, ym), (R, ym))
    P.battery(f, L, mid); f.tex(L + 38, mid, lab["U"], "start", w=130)
    P.node(f, xa, T); P.node(f, R, ym)
    P.resistor(f, 190, T); f.tex(190, T - 40, lab["R1"], "middle", w=200)
    cx = (xa + R) / 2
    P.resistor(f, cx, T); f.tex(cx, T - 40, lab["R2"], "middle", w=200)
    P.resistor(f, cx, ym); f.tex(cx, ym + 44, lab["R3"], "middle", w=200)


VALUES = {"U": r"9{,}0\,\text{V}", "R1": r"R_1 = 60\,\Omega", "R2": r"R_2 = 90\,\Omega", "R3": r"R_3 = 45\,\Omega"}


def example():
    f = Fig("kal64-ex", 380, "Kytkentäkaavio: 9,0 voltin paristoon on kytketty 60 ohmin vastus R1 ja sen kanssa sarjaan rinnakkain vastukset R2, 90 ohmia, ja R3, 45 ohmia.", size=32)
    _example(f, VALUES)
    return crop(f.svg(), 20, 24, 550, 345)


def example_i():
    f = Fig("kal64-exi", 420, "Sama kytkentäkaavio, johon on merkitty paristosta lähtevä virta I ja vastuksen R2 läpi kulkeva virta I2.", size=32)
    _example(f, VALUES)
    P.current(f, 215, 360, 165, 360, "I", 140, 360)
    P.current(f, 462, 122, 508, 122, "I_2", 485, 156)
    return crop(f.svg(), 20, 24, 560, 370)


def _fi(x, d):
    return f"{x:.{d}f}".replace(".", "{,}")


def branches():
    """Parallel, 6,0 V, R1 = 100 ohm: the branch currents when only R2 changes (the model's values)."""
    f = Fig("kal64-branches", 470, "Kolme pylvästä: kun R2 on 200, 100 tai 50 ohmia, haaravirta I1 on aina 60 mA, I2 on 30, 60 tai 120 mA ja pariston virta niiden summa.", size=30)
    x0, k = 30, 3.0
    for i, R2 in enumerate((200, 100, 50)):
        y = 20 + 150 * i
        def row(R2=R2, y=y):
            I1, I2 = 60, 6000 / R2
            f.tex(300, y + 16, rf"R_2 = {R2}\,\Omega:\ I = {I1 + I2:.0f}\,\text{{mA}}", "middle", INK, w=540)
            f.rect(x0, y + 46, I1 * k, 70, "#a5d8ff", INK, 2.5)
            f.rect(x0 + I1 * k, y + 46, I2 * k, 70, "#ffd8a8", INK, 2.5)
            f.tex(x0 + I1 * k / 2, y + 81, rf"{I1}", "middle", INK, w=90)
            f.tex(x0 + I1 * k + I2 * k / 2, y + 81, rf"{I2:.0f}", "middle", INK, w=90)
        step(f, f"r{i}", row)
    return f.svg()

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Kolme pylvästä: kun R2 on 200, 100 tai 50 ohmia, haaravirta I1 on aina 60 mA, I2 on 30, 60 tai 120 mA ja pariston virta niiden summa.': 'Three bars: when R2 is 200, 100 or 50 ohms, the branch current I1 is always 60 mA, I2 is 30, 60 or 120 mA, and the battery current is their sum.',
    'Kytkentä, jossa R1 on sarjassa rinnakkaisten vastusten R2 ja R3 kanssa, ja sen alla sama kytkentä, jossa R2 ja R3 on korvattu vastuksella R23.': 'A connection with R1 in series with the parallel resistors R2 and R3, and below it the same connection with R2 and R3 replaced by the resistor R23.',
    'Kytkentäkaavio: 6,0 voltin paristoon on kytketty sarjaan vastukset 10 ohmia ja 20 ohmia.': 'Circuit diagram: resistors of 10 ohms and 20 ohms are connected in series to a 6.0-volt battery.',
    'Kytkentäkaavio: 6,0 voltin paristoon on kytketty sarjaan vastukset 100 ohmia ja 50 ohmia.': 'Circuit diagram: resistors of 100 ohms and 50 ohms are connected in series to a 6.0-volt battery.',
    'Kytkentäkaavio: 6,0 voltin paristoon on kytketty vastus R1, 100 ohmia, ja sen rinnalle vastus R2, 100 ohmia.': 'Circuit diagram: a 100-ohm resistor R1 is connected to a 6.0-volt battery, and a 100-ohm resistor R2 in parallel with it.',
    'Kytkentäkaavio: 9,0 voltin paristoon on kytketty 60 ohmin vastus R1 ja sen kanssa sarjaan rinnakkain vastukset R2, 90 ohmia, ja R3, 45 ohmia.': 'Circuit diagram: a 60-ohm resistor R1 is connected to a 9.0-volt battery, in series with the parallel resistors R2, 90 ohms, and R3, 45 ohms.',
    'Kytkentäkaavio: vastukset 10 ohmia ja 1000 ohmia on kytketty rinnan paristoon.': 'Circuit diagram: resistors of 10 ohms and 1000 ohms are connected in parallel to a battery.',
    'Kytkentäkaavio: vastus R1 sarjassa kahden rinnakkaisen vastuksen R2 ja R3 kanssa; virrat I, I2 ja I3.': 'Circuit diagram: resistor R1 in series with two parallel resistors R2 and R3; currents I, I2 and I3.',
    'Rinnankytkentä, jossa toisen haaran vastus on katkennut: toisen haaran kautta on yhä kulkureitti.': 'A parallel connection in which the resistor of one branch is broken: there is still a path through the other branch.',
    'Sama kytkentäkaavio, johon on merkitty paristosta lähtevä virta I ja vastuksen R2 läpi kulkeva virta I2.': 'The same circuit diagram, marked with the current I from the battery and the current I2 through resistor R2.',
    'Sarjaankytkentä, jossa toinen vastus on katkennut: virralla ei ole kulkureittiä.': 'A series connection in which one resistor is broken: there is no path for the current.',
    'Ylhäällä paristo ja kaksi vastusta sarjassa, alhaalla sama paristo ja yksi vastus R, josta paristo antaa saman virran.': 'Above, a battery and two resistors in series; below, the same battery and one resistor R that draws the same current from the battery.',
    'Ylhäällä sarjaankytkentä, jossa sama virta I kulkee vastusten R1 ja R2 läpi; alhaalla rinnankytkentä, jossa virta I jakautuu haaravirroiksi I1 ja I2.': 'Above, a series connection in which the same current I flows through resistors R1 and R2; below, a parallel connection in which the current I splits into the branch currents I1 and I2.',
    'katkos': 'break',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"mixed-steps": mixed_steps, "both": both, "branches": branches, "title": title, "series-q": series_q, "par-q": par_q, "broken-series": broken_series, "broken-parallel": broken_parallel,
           "replace": replace, "low-high": low_high, "two-series": two_series, "example": example, "example-i": example_i}
