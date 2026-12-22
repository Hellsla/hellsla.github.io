"""Figure of the Ahjo guide Yleismittari (scripts/figlib.py), drawn for this guide after nobody's picture: the same LED
circuit twice, with the meter measuring the voltage (in parallel with the battery holder) and the current (in series)."""
from figlib import Fig, INK, WHITE, HOT, RULE, n


def wire(f, *pts, color=INK, w=3):
    f.add('<polyline points="' + " ".join(f"{n(x)},{n(y)}" for x, y in pts) + f'" fill="none" stroke="{color}" '
          f'stroke-width="{w:g}" stroke-linejoin="round" stroke-linecap="round"/>')


def battery(f, cx, y):
    """The battery holder on a horizontal wire: + plate (long, thin) on the left, - plate (short, thick) on the right."""
    f.line(cx - 7, y - 24, cx - 7, y + 24, INK, 3)
    f.line(cx + 7, y - 12, cx + 7, y + 12, INK, 7)
    f.tex(cx - 18, y - 30, "+", "end")
    f.tex(cx + 18, y - 30, "-", "start")


def resistor(f, cx, y):
    f.rect(cx - 26, y - 10, 52, 20, WHITE, INK, 3)
    f.tex(cx, y - 28, r"330\,\Omega", "middle", size=20)


def led(f, x, y):
    f.path(f"M{n(x - 14)},{n(y - 12)} L{n(x + 14)},{n(y - 12)} L{n(x)},{n(y + 12)} Z", WHITE, INK, 2.5)
    f.line(x - 15, y + 12, x + 15, y + 12, INK, 3)
    for dy in (-8, 3):
        f.arrow(x + 18, y + dy, x + 34, y + dy - 13, INK, 2, 8)


def meter(f, cx, cy, unit):
    f.circle(cx, cy, 24, WHITE, INK, 3)
    f.tex(cx, cy, r"\text{" + unit + "}", "middle", size=22)


def kytkenta():
    f = Fig("ahjo-ym-kytkenta", 410, "Kaksi kytkentäkaaviota samasta piiristä: paristokotelo, 330 ohmin vastus ja LED "
            "samassa silmukassa. Vasemmalla jännitemittari V on kytketty paristokotelon rinnalle: punainen johto "
            "paristokotelon plusnapaan ja musta miinusnapaan. Oikealla virtamittari mA on kytketty silmukkaan sarjaan "
            "pariston plusnavan ja vastuksen väliin: punainen johto pariston puolelle ja musta vastuksen puolelle.")
    f.line(300, 20, 300, 390, RULE, 2, "6 6")
    yt, yb = 90, 220
    # left: voltage, the meter bridging the battery holder
    x0, x1 = 40, 250
    wire(f, (138, yb), (x0, yb), (x0, yt), (x1, yt), (x1, yb), (152, yb))
    resistor(f, 145, yt); led(f, x1, 155); battery(f, 145, yb)
    wire(f, (85, yb), (85, 305), (121, 305), color=HOT)
    wire(f, (205, yb), (205, 305), (169, 305))
    f.circle(85, yb, 5, INK); f.circle(205, yb, 5, INK)
    meter(f, 145, 305, "V")
    f.tex(80, 330, r"\text{punainen}", "middle", HOT, size=18)
    f.tex(212, 330, r"\text{musta}", "middle", size=18)
    f.tex(145, 378, r"\text{jännite: rinnan}", "middle")
    # right: current, the meter in the loop between the battery's + pole and the resistor
    x0, x1 = 360, 540
    wire(f, (443, yb), (x0, yb), (x0, 179), color=HOT)
    wire(f, (x0, 131), (x0, yt), (x1, yt), (x1, yb), (457, yb))
    resistor(f, 450, yt); led(f, x1, 155); battery(f, 450, yb)
    meter(f, x0, 155, "mA")
    f.tex(x0 + 8, 250, r"\text{punainen}", "middle", HOT, size=18)
    f.tex(x0 + 34, 120, r"\text{musta}", "start", size=18)
    f.tex(450, 378, r"\text{virta: sarjaan}", "middle")
    return f.svg()


FIGURES = {"kytkenta": kytkenta}
