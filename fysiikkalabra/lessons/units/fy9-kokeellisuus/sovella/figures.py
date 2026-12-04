"""Model graphs of the fy9-kokeellisuus task set (scripts/figlib.py); `python3 scripts/practice.py figures
units/fy9-kokeellisuus` writes them into content/fi/units/fy9-kokeellisuus/sovella/solutions.md.

The data are the task data (answers.py): s4 simulated from T = 2 pi sqrt((l + r)/g) with r = 2,5 cm and g = 9,81 m/s^2
plus small noise in t10; s6 simulated from s = v^2/(2a) with a = 4,2 m/s^2 plus noise in s."""
import math
from figlib import Fig, Axes, fi, INK, MUTED, WHITE, HOT, COLD, GLASS, SAND_LIGHT, n

L4 = [0.250, 0.400, 0.550, 0.700, 0.850, 1.000]
T10 = [10.55, 13.04, 15.23, 17.06, 18.81, 20.28]
VK = [10, 15, 20, 25, 30]
S6 = [1.0, 2.0, 3.8, 5.6, 8.5]


def _fit(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return k, my - k * mx


def pendulum():
    """s4: T^2 against l, the six points, the fitted line extended (dashed) to the vertical axis, the two points the
    slope is read from and the intercept b."""
    T2 = [(t / 10) ** 2 for t in T10]
    k, b = _fit(L4, T2)
    f = Fig("fy9ko-s4-graph", 440, "Kuvaaja: heilurin jaksonajan neliö T² langan pituuden l funktiona. Kuusi mittauspistettä "
            "pituuksilla 0,25–1,00 m on lähes suoralla. Pisteisiin sovitettu suora on jatkettu katkoviivana pystyakselille, ja se "
            "leikkaa pystyakselin kohdassa noin 0,10 s², ei origossa. Suoralta on merkitty kaksi pistettä, joista kulmakerroin "
            "luetaan: (0,200 m; 0,91 s²) ja (1,000 m; 4,12 s²). Kulmakerroin on noin 4,01 s²/m.")
    ax = Axes(f, (80, 390), (490, 70), x=(0, 1.1), y=(0, 4.5), xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 1, 2, 3, 4],
              xlabel=r"l\ (\text{m})", ylabel=r"T^2\ (\text{s}^2)")
    ax.line([(0, b), (0.2, b + 0.2 * k)], INK, 2.5, dash="8 6")
    ax.line([(0.2, b + 0.2 * k), (1.06, b + 1.06 * k)], INK, 3)
    for l, t in zip(L4, T2): ax.point(l, t)
    for a, v in [(0.200, 0.91), (1.000, 4.12)]:
        f.circle(ax.X(a), ax.Y(v), 11, "none", COLD, 2)
    f.line(ax.X(0.2), ax.Y(0.91), ax.X(1.0), ax.Y(0.91), COLD, 2, "6 5")
    f.line(ax.X(1.0), ax.Y(0.91), ax.X(1.0), ax.Y(4.12), COLD, 2, "6 5")
    f.tex(ax.X(0.62), ax.Y(0.91) - 20, r"\Delta l = 0{,}80\,\text{m}", "middle", COLD)
    f.tex(ax.X(1.0) - 10, ax.Y(2.0), r"\Delta (T^2) = 3{,}21\,\text{s}^2", "end", COLD)
    f.circle(ax.X(0), ax.Y(b), 7, HOT, WHITE, 2)
    f.line(ax.X(0) + 8, ax.Y(b) - 4, ax.X(0.3) - 6, ax.Y(0.42), HOT, 1.5)
    f.tex(ax.X(0.3), ax.Y(0.42), r"b \approx 0{,}10\,\text{s}^2", "start", HOT)
    return f.svg()


def braking():
    """s6: braking distance against v^2 (v in m/s), five points, a line through the origin and the point it is read at."""
    v2 = [(v / 3.6) ** 2 for v in VK]
    k = sum(x * y for x, y in zip(v2, S6)) / sum(x * x for x in v2)
    f = Fig("fy9ko-s6-graph", 430, "Kuvaaja: polkupyörän jarrutusmatka s nopeuden neliön v² funktiona, kun nopeus on muunnettu "
            "yksikköön metriä sekunnissa. Viisi mittauspistettä nopeuden neliöillä 7,7–69,4 m²/s² on lähellä origon kautta "
            "kulkevaa suoraa. Suoralta on luettu piste (60 m²/s²; 7,2 m), joten kulmakerroin on 0,12 s²/m.")
    ax = Axes(f, (80, 380), (430, 70), x=(0, 80), y=(0, 10), xticks=[0, 10, 20, 30, 40, 50, 60, 70, 80], yticks=[0, 2, 4, 6, 8, 10],
              xlabel=r"v^2\ (\text{m}^2/\text{s}^2)", ylabel=r"s\ (\text{m})", xfmt=lambda v: fi(v) if v % 20 == 0 else "")
    ax.line([(0, 0), (v2[0], v2[0] * k)], INK, 2.5, dash="8 6")
    ax.line([(v2[0], v2[0] * k), (v2[-1], v2[-1] * k)], INK, 3)
    ax.line([(v2[-1], v2[-1] * k), (77, 77 * k)], INK, 2.5, dash="8 6")
    for x, s in zip(v2, S6): ax.point(x, s)
    ax.guide(60, 7.2, COLD)
    f.circle(ax.X(60), ax.Y(7.2), 9, "none", COLD, 2)
    f.tex(ax.X(60) + 14, ax.Y(7.2) + 26, r"(60\,\tfrac{\text{m}^2}{\text{s}^2};\ 7{,}2\,\text{m})", "start", COLD, bg=True)
    f.tex(ax.X(4), ax.Y(9.2), r"k = \tfrac{7{,}2\,\text{m}}{60\,\text{m}^2/\text{s}^2} = 0{,}12\,\tfrac{\text{s}^2}{\text{m}}", "start", COLD, bg=True)
    return f.svg()


def _wire(f, pts, w=3):
    f.add(f'<polyline points="{" ".join(f"{n(x)},{n(y)}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="miter" stroke-linecap="square"/>')


def circuit():
    """s9 a: the student's circuit: battery, ammeter in the wire between the battery and the variable resistor, voltmeter
    across the variable resistor (IEC symbols: a cell with a long thin plus plate, circles with A and V, a rectangle
    with a slanted arrow)."""
    f = Fig("fy9ko-s9-kaavio", 320, "Kytkentäkaavio mittauksesta. Suorakulmion muotoisessa silmukassa on vasemmalla pystyssä paristo, plusnapa ylhäällä, "
            "yläreunassa ampeerimittari eli ympyrä, jossa on A, ja oikeassa reunassa muuttuva vastus eli suorakulmio, jonka läpi on piirretty vino nuoli. "
            "Volttimittari eli ympyrä, jossa on V, on omalla johdollaan muuttuvan vastuksen rinnalla: sen johdot liittyvät pisteissä ampeerimittarin "
            "oikealla puolella olevaan yläreunan johtoon ja alareunan johtoon. Ampeerimittari on siis pariston ja muuttuvan vastuksen välissä sarjassa, "
            "eikä se ole volttimittarin ja pariston välissä.")
    L, R, T, B, XA, XV = 160, 470, 80, 270, 260, 380
    _wire(f, [(L, T), (R, T), (R, B), (L, B), (L, T)])
    _wire(f, [(XV, T), (XV, B)])
    for x, y in ((XV, T), (XV, B)): f.circle(x, y, 6, INK)
    f.rect(L - 30, 170 - 8, 60, 16, WHITE); f.line(L - 24, 164, L + 24, 164, INK, 3); f.line(L - 11, 176, L + 11, 176, INK, 7)
    for cx, cy, sym in ((XA, T, r"\text{A}"), (XV, 175, r"\text{V}")):
        f.circle(cx, cy, 21, WHITE, INK, 3); f.tex(cx, cy, sym, "middle", INK, w=30)
    f.rect(R - 10, 150, 20, 50, WHITE, INK, 3); f.arrow(R - 24, 214, R + 24, 138, INK, 2.5, 12)
    f.tex(L - 44, 150, "+", "middle", INK, w=22); f.tex(L - 44, 190, "-", "middle", INK, w=22)
    f.tex(L + 36, 170, r"\text{paristo}", "start", MUTED, w=90)
    f.tex(R, 298, r"\text{muuttuva vastus}", "middle", MUTED, w=210)
    return f.svg()


def rays():
    """s10 b: a ray from air into acrylic (n = 1,49) at 50° from the normal; the refracted ray at 30,9° from the normal."""
    a1, a2 = 50.0, math.degrees(math.asin(math.sin(math.radians(50)) / 1.49))
    f = Fig("fy9ko-s10-kuvio", 350, "Sädekuvio: valonsäde tulee ilmasta akryylilevyyn. Levyn pinta on vaakasuora viiva ja levy sen alapuolella. Pinnan "
            "normaali on pystysuora katkoviiva säteen osumapisteessä. Tuleva säde saapuu ylävasemmalta ja muodostaa normaalin kanssa kulman alfa yksi, 50 astetta. "
            "Taittunut säde jatkuu levyssä alaoikealle ja muodostaa normaalin kanssa pienemmän kulman alfa kaksi, noin 31 astetta. Molemmat kulmat on mitattu "
            "normaalista eikä pinnasta, ja säteissä on nuolet etenemissuuntaan. Ilma on pinnan yläpuolella ja akryyli alapuolella.")
    x0, y0, R = 300, 170, 150
    f.rect(60, y0, 480, 170, GLASS, "none", 0); f.line(60, y0, 540, y0, INK, 3)
    f.line(x0, 30, x0, 340, MUTED, 2, "7 6")
    for ang, sgn, lab, col in ((a1, -1, r"\alpha_1", COLD), (a2, 1, r"\alpha_2", COLD)):
        t = math.radians(ang); r = 80 if sgn < 0 else 70
        xe, ye = x0 + sgn * r * math.sin(t), y0 + (-1 if sgn < 0 else 1) * r * math.cos(t)
        xs, ys = x0, y0 + (-1 if sgn < 0 else 1) * r
        sweep = 1 if sgn < 0 else 0
        f.path(f"M{n(xs)},{n(ys)} A{r},{r} 0 0 {sweep} {n(xe)},{n(ye)}", stroke=col, w=2.5)
    ti = math.radians(a1); tr = math.radians(a2)
    f.arrow(x0 - R * math.sin(ti), y0 - R * math.cos(ti), x0 - 2, y0 - 2, INK, 4, 18)
    f.arrow(x0, y0, x0 + 150 * math.sin(tr), y0 + 150 * math.cos(tr), INK, 4, 18)
    f.tex(x0 - 62, y0 - 108, r"\alpha_1", "middle", COLD); f.tex(x0 + 40, y0 + 120, r"\alpha_2", "middle", COLD)
    f.tex(x0 + 14, 40, r"\text{normaali}", "start", MUTED, w=110)
    f.tex(70, y0 - 22, r"\text{ilma}", "start", MUTED, w=60); f.tex(70, y0 + 24, r"\text{akryyli}", "start", MUTED, w=90)
    return f.svg()


FIGURES = {"fy9ko-s4-graph": pendulum, "fy9ko-s6-graph": braking, "fy9ko-s9-kaavio": circuit, "fy9ko-s10-kuvio": rays}
REUSE = {"fy9ko-s4-graph": "reveals: the fitted line, its slope and intercept", "fy9ko-s6-graph": "reveals: the line and its slope", "fy9ko-s9-kaavio": "reveals: the circuit of the answer (a model diagram)", "fy9ko-s10-kuvio": "reveals: the ray picture of the answer (a model diagram)"}
