"""Figures of the FY9 unit fy9-lampo (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-lampo`
writes them into content/fi/units/fy9-lampo/unit.md. The unit is Finnish, so the decimal sign is a comma.

hero        the Why scene: a winter day at a lean-to shelter (laavu) in Lapland; snow melts in a sooty kettle over a
            campfire, a bucket of snow waits beside it, fells and snowy spruces behind (no text, no people)
kartta      the concept map of the review: energy is conserved, and heating, phase changes, thermal expansion and
            heat transfer hang on it, each with its laws
kayra       the heating curve of the Why question to scale: 1,00 kg of snow at -10 °C warmed, melted, the meltwater
            heated to 100 °C and the boiling begun; the melting and the heating of the water are marked as 334 kJ and 419 kJ
"""
import figlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, SAND_DARK, GRAIN, HEAT_LIGHT, HEAT,
                    HOT, COLD, COLD_LIGHT, ICE, ICE_EDGE, IRON, ALUMINIUM, METAL_EDGE, COPPER, n, fi)
import herolib as H

figlib.set_language({}, ",")

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)

# kayra: 1,00 kg of snow at -10 °C (the FY3 tables: c of ice 2100, s 334 kJ/kg, c of water 4190); kJ
C_ICE, S_ICE, C_WATER = 2.100, 334.0, 4.190          # kJ/(kg K), kJ/kg, kJ/(kg K)
Q_ICE = C_ICE * 1.00 * 10                            # 21 kJ: the snow from -10 °C to 0 °C
Q_MELT = S_ICE * 1.00                                # 334 kJ
Q_WATER = C_WATER * 1.00 * 100                       # 419 kJ: the meltwater from 0 °C to 100 °C
Q1, Q2, Q3 = Q_ICE, Q_ICE + Q_MELT, Q_ICE + Q_MELT + Q_WATER   # 21, 355, 774 kJ


def _snowy_spruce(f, x, ybase, h):
    H.spruce(f, x, ybase, h, "#2b6a3e")
    for w, top in ((0.36, 0.5), (0.28, 0.72), (0.2, 1.0)):       # a cap of snow on each tier
        yt = ybase - h * top
        f.path(f"M{n(x - h * w * 0.42)},{n(yt + h * 0.12)} L{n(x)},{n(yt)} L{n(x + h * w * 0.42)},{n(yt + h * 0.12)} "
               f"Q{n(x)},{n(yt + h * 0.08)} {n(x - h * w * 0.42)},{n(yt + h * 0.12)} Z", WHITE, ICE_EDGE, 1.5)


def hero():
    """A bright winter day in Lapland: a log lean-to on the left, a campfire in the middle with a sooty kettle full of
    snow hanging over it from a tripod, steam rising, a bucket of snow beside the fire, fells and snowy spruces."""
    f = H.hero("fy9la-hero", "Kuvitus: aurinkoinen talvipäivä Lapissa. Vasemmalla hirsinen laavu, jonka katolla on lunta. Laavun edessä "
               "palaa nuotio kivien keskellä, ja sen päällä riippuu kolmijalasta noessa musta pannu, joka on täynnä lunta. Pannusta "
               "nousee höyryä. Nuotion vieressä on sanko lunta. Taustalla on lumisia tuntureita ja kuusia.")
    f.rect(0, 0, 1200, 600, H.grad(f, "fy9la-sky", COLD_LIGHT, GLASS))
    f.add(f'<circle cx="930" cy="214" r="92" fill="{WHITE}" fill-opacity="0.55"/>')
    f.circle(930, 214, 46, SAND_LIGHT)
    H.hills(f, "fy9la-fell", 300, ["#c3d3e0", "#dfe9f1"], amp=70, seed=3)
    H.forest(f, 392, 46, 26, "#2f4a3c", seed=5, depth=16)
    f.path("M0,400 Q300,384 600,396 T1200,392 V600 H0 Z", H.grad(f, "fy9la-snow", WHITE, "#e6eff5"))
    f.path("M0,520 Q360,500 720,514 T1200,506 V600 H0 Z", "#e6eff5")
    for x, h in ((70, 190), (150, 150), (1060, 200), (1150, 160)):
        _snowy_spruce(f, x, 470, h)
    # the lean-to: back wall and roof of logs sloping down to the back, two posts, a log bench, snow on the roof
    f.path("M232,300 L560,262 L560,470 L232,470 Z", "#6b4a2b")                 # the dark inside
    for k in range(7):                                                          # logs of the back wall
        y = 330 + k * 20
        f.rect(240, y, 312, 18, H.grad(f, f"fy9la-log{k}", SAND_DARK, SAND, horizontal=False), INK, 2, 9)
    for k in range(6):                                                          # roof logs, seen from below
        y0 = 300 - k * 8; x0 = 222 + k * 2
        f.path(f"M{x0},{y0} L{570 - k * 2},{262 - k * 8} L{570 - k * 2},{276 - k * 8} L{x0},{y0 + 14} Z", COPPER if k % 2 else "#a0552a", INK, 1.5)
    f.path("M216,258 Q390,226 576,214 L576,222 Q390,236 216,268 Z", WHITE, ICE_EDGE, 2)   # snow on the roof
    for x in (236, 548):                                                         # posts
        f.rect(x - 8, 262 if x > 400 else 296, 16, 470 - (262 if x > 400 else 296), SAND, INK, 2.5, 4)
    f.rect(258, 440, 276, 22, H.grad(f, "fy9la-bench", SAND_DARK, SAND, horizontal=False), INK, 2.5, 10)
    # the fire: glow on the snow, stones, crossed logs, flames
    f.add(f'<ellipse cx="660" cy="508" rx="170" ry="34" fill="{HEAT_LIGHT}" fill-opacity="0.35"/>')
    for k in range(9):
        x = 590 + k * 17.5; f.add(f'<ellipse cx="{n(x)}" cy="{n(510 + 4 * ((k % 2) - 0.5))}" rx="13" ry="9" fill="{IRON if k % 3 else ALUMINIUM}" stroke="{INK}" stroke-width="2"/>')
    f.path("M612,500 L708,470 L714,480 L618,510 Z", COPPER, INK, 2)
    f.path("M606,472 L702,504 L696,512 L600,482 Z", "#a0552a", INK, 2)
    f.path("M624,490 Q620,450 642,424 Q644,446 656,452 Q652,420 668,396 Q676,430 690,444 Q700,428 698,410 Q718,446 704,492 Z",
           H.grad(f, "fy9la-flame", HEAT_LIGHT, HEAT), HOT, 2)
    f.path("M646,490 Q644,466 656,450 Q662,468 672,470 Q676,456 680,448 Q690,470 682,492 Z", HEAT_LIGHT)
    # the tripod and the sooty kettle full of snow, steam rising
    for x0, x1 in ((566, 664), (764, 664), (650, 664)):
        f.line(x0, 520 if x0 != 650 else 528, x1, 246, "#7a5230", 6, cap="round")
    f.line(664, 250, 664, 318, INK, 2.5)
    f.path("M624,322 Q664,300 704,322", stroke=INK, w=3)                        # the handle
    f.path("M618,330 L710,330 L702,392 Q664,404 626,392 Z", INK, INK, 2)        # the kettle
    f.path("M706,346 Q732,342 742,322", stroke=INK, w=7, extra='stroke-linecap="round"')   # spout
    f.path("M614,332 Q626,300 652,306 Q664,288 684,300 Q708,296 714,332 Z", WHITE, ICE_EDGE, 2)   # the heap of snow
    f.add(f'<ellipse cx="664" cy="331" rx="48" ry="5" fill="{ICE}" fill-opacity="0.8"/>')
    H.smoke(f, 676, 262, 0.55, WHITE, 0.85)
    H.smoke(f, 738, 300, 0.4, WHITE, 0.75)
    # a bucket of snow by the fire
    f.path("M842,454 L906,454 L898,520 L850,520 Z", H.steel(f, "fy9la-bucket"), INK, 2.5)
    f.path("M838,456 Q852,426 872,434 Q890,420 910,456 Z", WHITE, ICE_EDGE, 2)
    f.path("M844,454 Q874,404 904,454", stroke=METAL_EDGE, w=2.5)
    return f.svg()


# ---- the situation pictures of the recognition chart (work queue 44.7): the same kit and card in every FY9 unit ----------------
# A picture is drawn in its own frame of PW x PH figure units, local coordinates; symbols only (no words), vectors with an
# overline, force red and solid, velocity blue and acceleration orange with an open head (scripts/fbd.py conventions), and
# a quantity is always named by its label, never by its colour alone.
import math
from fbd import FORCE, VELOCITY, ACCEL
PW, PH, S, FLOOR = 322, 74, 1.6, "#fbfaf6"      # the frame, the local height of a picture and its scale (144 x 74 local units)
PHF = round(PH * S) + 8


def _pic(f, x, y, draw):
    """The picture's frame, the whole width of the card; the picture is drawn 144 x 74 local units, scaled by S and centred."""
    f.rect(x, y, PW, PHF, FLOOR, RULE, 1.5, 8)
    f.add(f'<g transform="translate({n(x + (PW - 144 * S) / 2)},{n(y + 4)}) scale({S})">'); draw(f); f.add("</g>")


def _t(f, x, y, tex, col=INK, anchor="middle", w=None):
    return f.tex(x, y, tex, anchor, col, size=11, w=w)


def _arr(f, x1, y1, x2, y2, col=FORCE, kind="force"):
    """A force (solid head) or a velocity or acceleration (open head) from (x1, y1) to the tip (x2, y2)."""
    if kind == "force": return f.arrow(x1, y1, x2, y2, col, 2.5, 8)
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, 2)
    for s in (1, -1):
        f.line(x2, y2, x2 - 8 * ux - s * 4.5 * uy, y2 - 8 * uy + s * 4.5 * ux, col, 2, cap="round")


def _floor(f, y, rough=False, x0=8, x1=136):
    f.line(x0, y, x1, y, INK, 2.5, cap="round")
    if rough:
        for x in range(x0 + 4, x1 - 4, 9): f.line(x, y + 1, x - 5, y + 7, MUTED, 1.5, cap="round")


def _box(f, cx, yb, w=28, h=20, fill=SAND_LIGHT):
    f.rect(cx - w / 2, yb - h, w, h, fill, "#a97a35", 2, 2)


def _dim(f, x1, x2, y, tex, col=INK, label_dy=9):
    """A dimension line with ticks between x1 and x2 at height y, its label under it."""
    f.line(x1, y, x2, y, col, 1.5)
    for x in (x1, x2): f.line(x, y - 4, x, y + 4, col, 1.5)
    _t(f, (x1 + x2) / 2, y + label_dy, tex, col)


def _axes(f, x0, y0, x1, y1, xl, yl):
    """Two axes from the origin (x0, y0) to their ends (x1 right, y1 up), each named at its tip."""
    _arr(f, x0, y0, x1, y0, INK, "motion"); _arr(f, x0, y0, x0, y1, INK, "motion")
    _t(f, x1 - 1, y0 + 9, xl, INK, "end"); _t(f, x0 + 5, y1 - 2, yl, INK, "start")


def _layout(rows, top=98, gap=14):
    """The top and height of each card; a row is (sign, choice lines, law, pill width, picture, wide); `wide` puts the law's pill on a row of its own under the choice."""
    hs = []
    for r in rows:
        body = max(1, len(r[1])) * 22 + (30 if r[5] else 0)
        hs.append(46 + body + 6 + PHF + 8)
    ys = [top + sum(hs[:k]) + gap * k for k in range(len(rows))]
    return ys, hs, ys[-1] + hs[-1] + 8


def _cards(f, rows, ys, hs, x0=30, x1=372):
    """One card per sign: the sign on top, then the choice and the law's pill, and under them the situation picture the width of the card."""
    for (sign, choice, law, pw, pic, wide), y, h in zip(rows, ys, hs):
        f.line(14, y + h / 2, x0, y + h / 2, RULE, 3)
        f.rect(x0, y, x1 - x0, h, WHITE, MUTED, 2, 10)
        f.tex(x0 + 14, y + 22, sign, "start", INK, size=19, w=x1 - x0 - 28)
        f.line(x0 + 10, y + 40, x1 - 10, y + 40, RULE_LIGHT, 1.5)
        for k, c in enumerate(choice): f.tex(x0 + 14, y + 56 + 22 * k, c, "start", MUTED, size=17, w=168)
        body = max(1, len(choice)) * 22 + (30 if wide else 0)
        py = y + 56 + 22 * len(choice) + 6 if wide else y + 56
        px = x0 + 14 if wide else x1 - 10 - pw
        f.rect(px, py - 12, pw, 24, ACCENT, ACCENT, 2, 8)
        f.tex(px + pw / 2, py + 1, law, "middle", WHITE, size=17, w=pw - 8)
        _pic(f, x0 + 10, y + 46 + body + 6, pic)


def _la_block(f, x, y, w, h, fill=SAND_LIGHT): f.rect(x, y, w, h, fill, "#a97a35", 2, 3)


def _la_therm(f, x, y0=10, y1=52, level=0.6):
    f.rect(x - 4, y0, 8, y1 - y0, WHITE, INK, 2, 4); f.circle(x, y1 + 4, 7, FORCE, INK, 2)
    f.rect(x - 2, y1 - (y1 - y0) * level, 4, (y1 - y0) * level, FORCE, None, 0)


def _la_lampeneminen(f):
    _la_block(f, 44, 26, 40, 28); _t(f, 64, 40, r"m", INK, "middle", 8)
    _arr(f, 6, 40, 40, 40, HEAT, "force"); _t(f, 22, 28, r"Q", HEAT, "middle", 8)
    _la_therm(f, 112)
    _t(f, 126, 32, r"\Delta T", INK, "start", 20)


def _la_sulaminen(f):
    f.rect(16, 24, 30, 30, "#d0ebff", INK, 2, 3); f.line(22, 32, 30, 28, WHITE, 2, cap="round")
    _arr(f, 52, 40, 76, 40, HEAT, "force"); _t(f, 64, 28, r"Q", HEAT, "middle", 8)
    f.path("M84,54 Q100,40 122,48 Q136,52 128,56 L88,58 Z", "#a5d8ff", INK, 2)
    _t(f, 32, 62, r"m", INK, "middle", 8)


def _la_kiehuminen(f):
    f.path("M30,26 L30,58 L96,58 L96,26", "none", INK, 2.5)
    f.rect(31, 36, 64, 21, "#cfe5f5", None, 0); f.line(30, 36, 96, 36, COLD, 2)
    for x, y in ((48, 48), (62, 50), (78, 46)): f.circle(x, y, 2.5, WHITE, COLD, 1.5)
    for x in (46, 64, 82): f.path(f"M{x},22 q-4,-5 0,-10 q4,-5 0,-10", "none", MUTED, 2)
    _arr(f, 112, 64, 112, 38, HEAT, "force"); _t(f, 124, 52, r"Q", HEAT, "start", 8)


def _la_tasapaino(f):
    f.rect(26, 4, 92, 50, "none", INK, 3, 4); f.rect(32, 10, 80, 38, "none", MUTED, 1.5, 3)
    f.rect(40, 18, 24, 24, "#ffc9c9", INK, 2, 3); f.rect(80, 18, 24, 24, "#d0ebff", INK, 2, 3)
    _arr(f, 66, 30, 78, 30, HEAT, "force")
    _t(f, 52, 66, r"Q_\text{l}", INK, "middle", 14); _t(f, 92, 66, r"Q_\text{v}", INK, "middle", 14)


def _la_pituus(f):
    f.rect(14, 18, 70, 10, "#adb5bd", INK, 2, 2); _t(f, 49, 8, r"l_0", INK)
    f.rect(14, 42, 78, 10, "#adb5bd", INK, 2, 2)
    f.line(84, 20, 84, 50, MUTED, 1.2, "3 3")
    f.line(84, 58, 92, 58, INK, 1.5); _t(f, 88, 68, r"\Delta l", INK, "middle", 14)
    _t(f, 50, 66, r"l", INK, "middle", 8)
    _la_therm(f, 124, 10, 46, 0.7)


def _la_tilavuus(f):
    f.circle(48, 50, 14, "#cfe5f5", INK, 2.5); f.rect(42, 10, 12, 38, "#cfe5f5", INK, 2.5, 2)
    f.rect(44, 28, 8, 22, COLD, None, 0)
    f.line(56, 30, 70, 30, MUTED, 1.2, "3 3"); f.line(56, 14, 70, 14, INK, 1.5)
    _t(f, 78, 34, r"V_0", INK, "start", 8); _t(f, 78, 14, r"V", INK, "start", 8)
    _la_therm(f, 118, 10, 46, 0.7); _t(f, 130, 36, r"\Delta T", INK, "start", 20)


def _la_johtuminen(f):
    f.rect(52, 6, 36, 62, "#dee2e6", INK, 2.5, 1); _t(f, 70, 42, r"A", INK, "middle", 8)
    _arr(f, 8, 37, 50, 37, HEAT, "force"); _t(f, 24, 24, r"P", HEAT, "middle", 8)
    _arr(f, 90, 37, 132, 37, HEAT, "force")
    _t(f, 16, 58, r"T_1", INK, "middle", 14); _t(f, 124, 58, r"T_2", INK, "middle", 14)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign
    (work queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{lämpötila muuttuu, olomuoto ei}", [r"\to\ \text{lämpeneminen}"], r"Q = cm\Delta T", 130, _la_lampeneminen, False),
        (r"\text{jää sulaa tai vesi jäätyy}", [r"\to\ \text{sulamislämpö}"], r"Q = sm", 100, _la_sulaminen, False),
        (r"\text{vesi kiehuu tai höyry tiivistyy}", [r"\to\ \text{höyrystymislämpö}"], r"Q = rm", 100, _la_kiehuminen, False),
        (r"\text{eristetty astia, sekoitus}", [r"\to\ \text{lämpötasapaino}"], r"Q_\text{luovutettu} = Q_\text{vastaanotettu}", 250, _la_tasapaino, True),
        (r"\text{kappaleen pituus muuttuu}", [r"\to\ \text{lämpölaajeneminen}"], r"l = l_0(1 + \alpha\Delta T)", 190, _la_pituus, True),
        (r"\text{nesteen tilavuus muuttuu}", [r"\to\ \text{lämpölaajeneminen}"], r"V = V_0(1 + \gamma\Delta T)", 190, _la_tilavuus, True),
        (r"\text{lämpö johtuu seinän läpi}", [r"\to\ \text{U-arvo}"], r"P = UA\Delta T", 140, _la_johtuminen, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9la-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{mitä aineelle tapahtuu?}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Kysy, mitä aineelle tapahtuu, ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. '
               'Lämpötila muuttuu, olomuoto ei: lämpeneminen, lämpömäärä on ominaislämpökapasiteetti kertaa massa kertaa lämpötilan muutos. Kuvassa kappaleeseen, massa m, tuodaan lämpöä Q ja lämpömittarin lämpötila nousee määrän delta T. '
               'Jää sulaa tai vesi jäätyy: sulamislämpö, lämpömäärä on ominaissulamislämpö kertaa massa. Kuvassa massan m jääpala sulaa vedeksi, kun siihen tuodaan lämpöä Q. '
               'Vesi kiehuu tai höyry tiivistyy: höyrystymislämpö, lämpömäärä on ominaishöyrystymislämpö kertaa massa. Kuvassa kattilassa oleva vesi kiehuu, kuplia nousee ja höyryä muodostuu, kun siihen tuodaan lämpöä Q. '
               'Eristetty astia, sekoitus: lämpötasapaino, luovutettu lämpömäärä on yhtä suuri kuin vastaanotettu. Kuvassa eristetyssä astiassa kuuma kappale luovuttaa lämpöä Q l kylmälle kappaleelle, joka vastaanottaa lämpöä Q v. '
               'Kappaleen pituus muuttuu: lämpölaajeneminen, pituus on alkuperäinen pituus kertaa yksi plus pituuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa tanko on aluksi pituudeltaan l nolla ja lämmetessään pidempi, pituudeltaan l, pituuden muutos on delta l. '
               'Nesteen tilavuus muuttuu: lämpölaajeneminen, tilavuus on alkuperäinen tilavuus kertaa yksi plus tilavuuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa nesteen pinta nousee tilavuudesta V nolla tilavuuteen V, kun lämpötila muuttuu määrän delta T. '
               'Lämpö johtuu seinän läpi: U-arvo, teho on U-arvo kertaa pinta-ala kertaa lämpötilaero. Kuvassa lämpöä virtaa teholla P seinän läpi, seinän pinta-ala on A ja seinän puolten lämpötilat ovat T yksi ja T kaksi.')


def kayra():
    """The heating curve of 1,00 kg of snow to scale: T against the energy Q in kJ. The ice warms (0–21 kJ), melts
    (21–355 kJ), the water warms to 100 °C (355–774 kJ) and boiling begins; boiling would go on for 2260 kJ more,
    so the curve ends in an arrow. Brackets mark Q = sm = 334 kJ and Q = cmΔT = 419 kJ."""
    f = Fig("fy9la-kayra", 380, "Kuvaaja mittakaavassa: kilogramman lumen lämpötila T celsiusasteina siirretyn energian Q "
            "funktiona kilojouleina. Lumi lämpenee −10 asteesta 0 asteeseen, kun energiaa on siirtynyt 21 kJ. Sitten lämpötila pysyy "
            "0 asteessa, kunnes energiaa on siirtynyt 355 kJ: sulamiseen kuluu Q = s m = 334 kJ. Sulamisvesi lämpenee 100 asteeseen, "
            "kun energiaa on siirtynyt 774 kJ: tähän kuluu Q = c m ΔT = 419 kJ. Sen jälkeen vesi kiehuu 100 asteessa, ja kuvaaja "
            "jatkuu vaakasuorana nuolena, koska höyrystyminen Q = r m vaatisi vielä 2260 kJ.")
    ax = Axes(f, (96, 318), (480, 64), x=(0, 900), y=(-30, 120), xticks=list(range(100, 901, 100)),
              yticks=list(range(-20, 121, 20)), xlabel=r"Q\ (\text{kJ})", ylabel=r"T\ ({}^\circ\text{C})",
              xfmt=lambda v: fi(v) if v % 200 == 0 else "", yfmt=lambda v: (r"-" + str(-v)) if v < 0 else fi(v),
              origin_label=False)
    f.tex(ax.X(0), ax.y0 + 24, "0", "middle")
    ax.line([(0, -10), (Q1, 0), (Q2, 0), (Q3, 100), (868, 100)], HOT, 3)
    f.arrow(ax.X(868), ax.Y(100), ax.X(900) + 4, ax.Y(100), HOT, 3, 13)
    for q, t in ((0, -10), (Q1, 0), (Q2, 0), (Q3, 100)):
        ax.point(q, t, HOT)
    # brackets: the melting (above the flat part) and the heating of the water (under the rising part)
    def bracket(a, b, t, up):
        y = ax.Y(t); s = -7 if up else 7
        f.path(f"M{n(ax.X(a))},{n(y + s)} V{n(y)} H{n(ax.X(b))} V{n(y + s)}", stroke=MUTED, w=1.5)
    bracket(Q1, Q2, 12, False)
    f.tex(ax.X((Q1 + Q2) / 2), ax.Y(44), r"Q = sm", "middle")
    f.tex(ax.X((Q1 + Q2) / 2), ax.Y(25), r"= 334\,\text{kJ}", "middle")
    bracket(Q2, Q3, -8, True)
    f.tex(ax.X((Q2 + Q3) / 2) + 20, ax.Y(-19), r"Q = cm\Delta T = 419\,\text{kJ}", "middle")
    f.tex(ax.X(900), ax.Y(114), r"Q = rm", "end", HOT)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "kayra": kayra}
REUSE = {"kartta": "reveals: the key laws of FY3 heat, phase changes, thermal expansion and heat transfer",
         "kayra": "reveals: the heats of melting and heating 1,00 kg of snow, the answer to the unit's Why question"}
