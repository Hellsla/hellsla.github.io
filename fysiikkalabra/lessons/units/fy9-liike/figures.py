"""Figures of the FY9 unit fy9-liike (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-liike`
writes them into content/fi/units/fy9-liike/unit.md. The unit is Finnish, so the decimal sign is a comma.

hero        the Why scene: a tram between two stops on a city street, overhead wires, apartment blocks (no text, no people)
kartta      the concept map: the (t,x), (t,v) and (t,a) graphs, slope leading down and area leading up
kuvaajat    one motion in two graphs on one time axis: accelerate from rest, constant speed, brake to a stop; the
            tangent of the (t,x) curve and the area under the (t,v) graph, symbols only
puolisuunnikas  for "Johda itse": the (t,v) line of uniformly accelerated motion from v_0 to v in the time t; the
            trapezium under it is the displacement, symbols only
ratikka     the Tutki graph, not in unit.md: `PYTHONPATH=scripts python3 lessons/units/fy9-liike/figures.py` pastes it into
            the Tutki text of inquiry.json (figcat ids cannot name a unit's figure)
"""
import figlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT, HEAT_LIGHT, HOT, COLD,
                    COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, GOOD, GOOD_LIGHT, n, fi)
import herolib as H

figlib.set_language({}, ",")

# ratikka: the tram of the hook and the Tutki task (the numbers are computed here and quoted in inquiry.json)
TRAM = [(0, 0), (10, 10), (40, 10), (60, 0)]      # (s, m/s): 1,0 m/s^2 for 10 s, 30 s at 10 m/s, 0,50 m/s^2 of braking
AREAS = [0.5 * 10 * 10, 30 * 10, 0.5 * 20 * 10]     # 50, 300, 100 m
DIST = sum(AREAS)                                   # 450 m
MEAN = DIST / 60                                     # 7,5 m/s


def tram(f, x, y, length=600, pre="t"):
    """A three-section low-floor tram seen from the side, facing right; (x, y) is the left end at rail level."""
    h, sec = 118, length / 3
    body = H.grad(f, f"{pre}-body", WHITE, "#dfe6ec")
    f.path(f"M{n(x + 12)},{n(y - 14)} L{n(x + 6)},{n(y - h + 18)} Q{n(x + 10)},{n(y - h)} {n(x + 34)},{n(y - h)} "
           f"L{n(x + length - 46)},{n(y - h)} Q{n(x + length - 6)},{n(y - h + 6)} {n(x + length)},{n(y - h + 46)} "
           f"L{n(x + length)},{n(y - 14)} Z", body, INK, 3)
    f.rect(x + 12, y - 44, length - 12, 18, COLD)                         # the blue band
    f.rect(x + 20, y - h - 14, length - 70, 14, ALUMINIUM, INK, 2, 3)     # roof equipment
    for k in (1, 2):                                                       # joints between the sections
        f.rect(x + k * sec - 9, y - h + 6, 18, h - 22, "#c9d2da", INK, 2)
    for k in range(3):
        x0 = x + k * sec
        for j in range(3):                                                 # windows
            wx = x0 + 26 + j * (sec - 52) / 3
            f.rect(wx, y - h + 22, (sec - 52) / 3 - 10, 46, GLASS, INK, 2, 6)
        f.rect(x0 + sec / 2 - 18, y - h + 22, 36, h - 40, "#9fb8c8", INK, 2, 4)   # door
        f.line(x0 + sec / 2, y - h + 24, x0 + sec / 2, y - 20, INK, 1.5)
    f.path(f"M{n(x + length - 40)},{n(y - h + 6)} Q{n(x + length - 8)},{n(y - h + 12)} {n(x + length - 4)},{n(y - h + 46)} "
           f"L{n(x + length - 40)},{n(y - h + 46)} Z", GLASS, INK, 2)    # driver's window
    f.circle(x + length - 10, y - 30, 6, HEAT_LIGHT, INK, 1.5)            # head light
    for k in range(3):                                                     # bogies and wheels
        cx = x + (k + 0.5) * sec
        f.rect(cx - 50, y - 18, 100, 12, IRON, INK, 2, 3)
        for dx in (-30, 30): f.circle(cx + dx, y - 6, 11, INK); f.circle(cx + dx, y - 6, 4, ALUMINIUM)
    # pantograph to the wire
    px = x + length / 2 + 40
    f.line(px - 30, y - h - 14, px, y - h - 52, INK, 2.5); f.line(px + 30, y - h - 14, px, y - h - 52, INK, 2.5)
    f.line(px - 24, y - h - 52, px + 24, y - h - 52, INK, 3, cap="round")


def shelter(f, x, y):
    """A tram stop: a glass shelter with a roof and a pole, standing on the platform edge at (x, y)."""
    f.rect(x - 70, y - 150, 140, 12, IRON, INK, 2, 3)
    f.rect(x - 64, y - 138, 128, 138, GLASS, INK, 2.5)
    f.line(x - 64, y - 70, x + 64, y - 70, METAL_EDGE, 2)
    f.rect(x - 50, y - 44, 100, 10, SAND, INK, 1.5, 2)                    # bench
    f.rect(x + 86, y - 176, 8, 176, ALUMINIUM, INK, 2)                    # stop pole with a sign plate
    f.rect(x + 74, y - 206, 32, 32, COLD, INK, 2, 6)
    f.circle(x + 90, y - 190, 8, WHITE)


def hero():
    """A summer morning on a city street: a tram runs between two stops under the overhead wire; apartment blocks and
    birches behind. Speed streaks behind the tram say that it moves; nothing tells how far it is between the stops."""
    f = H.hero("fy9li-hero", "Kuvitus: kaupungin katu kesäaamuna. Kadun keskellä kulkee raitiovaunu kiskoja pitkin oikealle, "
               "ja sen takana on liikeviivoja. Vasemmalla ja oikealla on lasiset raitiovaunupysäkit. Vaunun yllä kulkee ajojohdin "
               "pylväiden välissä. Taustalla on kerrostaloja ja koivuja. Kuvassa ei ole tekstiä eikä ihmisiä.")
    H.sky(f, "fy9li", 420, "#bfdcf2", GLASS)
    H.cloud(f, 240, 90, 0.9); H.cloud(f, 860, 70, 1.1); H.cloud(f, 1080, 140, 0.6)
    # apartment blocks
    for x, w, h, col in ((20, 220, 250, SAND_LIGHT), (250, 180, 300, "#e9dcc8"), (450, 240, 230, "#f3e6d0"),
                         (720, 200, 280, SAND_LIGHT), (940, 240, 250, "#e9dcc8")):
        f.rect(x, 400 - h, w, h, col, INK, 2.5)
        for r in range(int((h - 40) // 52)):
            for c in range(int((w - 30) // 46)):
                f.rect(x + 22 + c * 46, 400 - h + 26 + r * 52, 26, 30, GLASS, INK, 1.5)
    for x, h in ((200, 150), (690, 170), (1160, 160)):
        H.birch(f, x, 410, h)
    # pavement, platforms, street
    f.rect(0, 400, 1200, 34, "#d8d2c4")
    f.line(0, 400, 1200, 400, INK, 2)
    f.rect(0, 434, 1200, 166, "#8a939c")
    f.rect(0, 434, 1200, 166, "none", INK, 2)
    f.rect(0, 524, 1200, 14, "#6c757d")                                     # the track bed
    for y in (528, 536): f.line(0, y, 1200, y, ALUMINIUM, 3)
    for x in range(10, 1200, 40): f.rect(x, 538, 20, 6, IRON)
    for x in range(40, 1200, 180): f.rect(x, 572, 90, 8, WHITE)             # lane marks
    # overhead wire and poles
    for x in (110, 600, 1090):
        f.rect(x - 5, 230, 10, 204, IRON, INK, 2)
        f.line(x, 318, x + (60 if x < 600 else -60), 318, INK, 3)
    H.wire(f, (0, 336), (1200, 336), 8, INK, 2.5)
    # stops on both sides
    shelter(f, 150, 434)
    shelter(f, 1040, 434)
    # the tram and its speed streaks
    tram(f, 330, 528, 560, "fy9li-tram")
    for y, x0, L in ((440, 200, 110), (468, 230, 90), (496, 190, 120)):
        f.line(x0, y, x0 + L, y, WHITE, 5, cap="round")
    return f.svg()


ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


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


def _car(f, cx, yb=52, ghost=False):
    """A small car on the track line yb (its wheels touch it); a ghost is the earlier place, dashed."""
    kw = dict(fill="none", stroke=MUTED, sw=1.5, extra='stroke-dasharray="3 3"') if ghost else dict(fill=COLD_LIGHT, stroke=INK, sw=2)
    f.rect(cx - 13, yb - 17, 26, 11, rx=3, **kw)
    for x in (cx - 7, cx + 7):
        f.circle(x, yb - 3, 3.5, "none" if ghost else INK, MUTED if ghost else None, 1.5)


def _li_tasainen(f):
    _arr(f, 6, 52, 138, 52, INK, "motion")
    _car(f, 34, ghost=True); _car(f, 100)
    for x, lab in ((34, r"x_0"), (100, r"x")):
        f.line(x, 50, x, 55, INK, 1.5); _t(f, x, 63, lab)
    _arr(f, 88, 22, 120, 22, VELOCITY, "motion"); _t(f, 126, 22, r"\overline{v}", VELOCITY, "start")


def _li_kiihtyva(f, ticks=False):
    _arr(f, 6, 52, 138, 52, INK, "motion")
    _car(f, 28, ghost=True); _car(f, 88)
    _arr(f, 28, 30, 48, 30, VELOCITY, "motion"); _t(f, 53, 30, r"\overline{v}_0", VELOCITY, "start")
    _arr(f, 88, 30, 120, 30, VELOCITY, "motion"); _t(f, 124, 30, r"\overline{v}", VELOCITY, "start")
    _arr(f, 88, 12, 112, 12, ACCEL, "motion"); _t(f, 117, 12, r"\overline{a}", ACCEL, "start")
    if ticks:
        for x, lab in ((28, r"x_0"), (88, r"x")):
            f.line(x, 50, x, 55, INK, 1.5); _t(f, x, 63, lab)


def _li_matka(f): _li_kiihtyva(f, True)


def _graph(f, xl, yl):
    _axes(f, 20, 60, 134, 6, xl, yl)


def _li_keskinopeus(f):
    _graph(f, r"t", r"v")
    f.path("M20,60 L20,42 L112,16 L112,60 Z", HEAT_LIGHT, None, 0, 'fill-opacity="0.45"')
    f.line(20, 42, 112, 16, COLD, 2.5)
    f.line(20, 29, 112, 29, INK, 1.5, "4 3")
    _t(f, 14, 42, r"v_0", INK, "end"); _t(f, 118, 14, r"v", INK, "start")
    _t(f, 66, 43, r"\tfrac{v_0+v}{2}", INK, "middle", 40)


def _li_xt(f):
    _graph(f, r"t", r"x")
    f.line(20, 56, 118, 14, COLD, 2.5)
    f.line(46, 45, 96, 45, INK, 1.5, "4 3"); f.line(96, 45, 96, 24, INK, 1.5, "4 3")
    _t(f, 71, 54, r"\Delta t"); _t(f, 102, 35, r"\Delta x", INK, "start")


def _li_vt(f):
    _graph(f, r"t", r"v")
    f.line(20, 50, 118, 14, COLD, 2.5)
    f.line(46, 40.5, 96, 40.5, INK, 1.5, "4 3"); f.line(96, 40.5, 96, 22, INK, 1.5, "4 3")
    _t(f, 71, 49, r"\Delta t"); _t(f, 102, 31, r"\Delta v", INK, "start")


def _li_ala(f):
    _graph(f, r"t", r"v")
    f.path("M30,60 L30,44 L110,16 L110,60 Z", HEAT_LIGHT, None, 0, 'fill-opacity="0.55"')
    f.line(30, 44, 110, 16, COLD, 2.5)
    _t(f, 70, 46, r"\Delta x")


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words: the sign on top, the choice it leads to and, as the result in a pill in the
    site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign (work
    queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{vakionopeus}", [r"\to\ \text{paikka ajan mukaan}"], r"x = x_0 + vt", 120, _li_tasainen, False),
        (r"\text{kiihtyvyys on vakio}", [r"\to\ \text{nopeus ajan mukaan}"], r"v = v_0 + at", 120, _li_kiihtyva, False),
        (r"\text{kiihtyvyys on vakio, matka?}", [r"\to\ \text{paikka ajan mukaan}"], r"x = x_0 + v_0 t + \tfrac12 at^2", 220, _li_matka, True),
        (r"\text{vakiokiihtyvyys, a ei tiedossa}", [r"\to\ \text{keskinopeus}"], r"\Delta x = \tfrac{v_0 + v}{2}\,t", 150, _li_keskinopeus, False),
        (r"\text{nopeus paikkakuvaajasta}", [r"\to\ \text{kulmakerroin}"], r"v = \Delta x/\Delta t", 130, _li_xt, False),
        (r"\text{kiihtyvyys nopeuskuvaajasta}", [r"\to\ \text{kulmakerroin}"], r"a = \Delta v/\Delta t", 130, _li_vt, False),
        (r"\text{matka nopeuskuvaajasta}", [r"\to\ \text{kuvaajan alla}"], r"\text{pinta-ala}", 120, _li_ala, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9li-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{kuvaaja vai kaava? katso, mitä tiedät}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso, mitä tehtävässä tiedetään tai mikä kuvaaja on annettu. Jokaisen tunnusmerkin alla on tilannekuva. '
               'Vakionopeus: paikka ajan mukaan on x on x nolla plus v t. Kuvassa auto on aika-akselilla paikassa x nolla ja myöhemmin paikassa x, ja nopeus osoittaa oikealle. '
               'Kiihtyvyys on vakio: nopeus ajan mukaan on v on v nolla plus a t. Kuvassa auto on alussa nopeudella v nolla ja myöhemmin suuremmalla nopeudella v, ja kiihtyvyys osoittaa oikealle. '
               'Kiihtyvyys on vakio ja matkaa kysytään: paikka on x nolla plus v nolla t plus puolet a t toiseen. Kuvassa auto lähtee paikasta x nolla nopeudella v nolla ja kiihtyy paikkaan x. '
               'Vakiokiihtyvyys, a ei tiedossa: keskinopeus, jolloin siirtymä on alku- ja loppunopeuden keskiarvo kertaa aika. Kuvassa on nopeuskuvaaja, jossa suora nousee arvosta v nolla arvoon v ja katkoviiva näyttää keskiarvon. '
               'Nopeus paikkakuvaajasta: kulmakerroin, v on delta x per delta t. Kuvassa on paikkakuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta x. '
               'Kiihtyvyys nopeuskuvaajasta: kulmakerroin, a on delta v per delta t. Kuvassa on nopeuskuvaajan suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta t ja delta v. '
               'Matka nopeuskuvaajasta: kuvaajan ja aika-akselin väliin jäävä pinta-ala. Kuvassa nopeuskuvaajan suoran alle jäävä alue on väritetty ja siihen on merkitty delta x.')


def kuvaajat():
    """One motion in two graphs that share the time axis: from rest the speed grows (0..t1), stays (t1..t2) and falls to
    zero (t2..t3). Top: the (t,x) curve with the tangent at a point of the first phase; bottom: the (t,v) graph with the
    area under it shaded green and the velocity at that point marked. Symbols only (a schematic, not to scale in x)."""
    f = Fig("fy9li-kuvaajat", 650, "Kaavakuva yhdestä liikkeestä kahtena kuvaajana, joilla on sama aika-akseli. Alhaalla nopeuden "
            "kuvaaja: nopeus kasvaa nollasta tasaisesti hetkeen t1, pysyy vakiona hetkeen t2 ja pienenee tasaisesti nollaan hetkellä "
            "t3. Kuvaajan alle jäävä alue on väritetty vihreäksi, ja sen pinta-ala on siirtymä Δx. Ylhäällä paikan kuvaaja: ensin "
            "ylöspäin kaartuva käyrä, sitten nouseva suora ja lopuksi käyrä, joka loivenee vaakasuoraksi. Paikka kasvaa koko "
            "liikkeen ajan yhteensä Δx. Käyrän pisteeseen P on piirretty sininen tangentti, jonka kulmakerroin k on nopeus v_P; sama "
            "arvo on merkitty alempaan kuvaajaan.", width=440, size=21)
    t1, t2, t3, V = 2.0, 5.0, 7.0, 4.0
    def v(t): return V * t / t1 if t < t1 else V if t < t2 else V * (t3 - t) / (t3 - t2)
    def x(t):
        if t < t1: return 0.5 * V / t1 * t * t
        x1 = 0.5 * V * t1
        if t < t2: return x1 + V * (t - t1)
        x2 = x1 + V * (t2 - t1); u = t - t2
        return x2 + V * u - 0.5 * V / (t3 - t2) * u * u
    X3 = x(t3)
    ticks = dict(xticks=[t1, t2, t3], xfmt=lambda t: "", grid=False, origin_label=False, arrow_room=22)
    top = Axes(f, (50, 280), (360, 70), x=(0, 8), y=(0, X3 * 1.08), yticks=[], xlabel=r"t", ylabel=r"x", **ticks)
    bot = Axes(f, (50, 590), (360, 410), x=(0, 8), y=(0, V * 1.3), yticks=[], xlabel=r"t", ylabel=r"v", **ticks)
    bot.area([(0, 0), (t1, V), (t2, V), (t3, 0)], GOOD_LIGHT, 0.8)
    for t in (t1, t2):                                                           # the phase borders through both graphs
        f.line(top.X(t), top.Y(x(t)), top.X(t), bot.Y(v(t)), MUTED, 1.5, "6 5")
    f.line(top.X(t3), top.Y(X3), top.X(t3), bot.y0, MUTED, 1.5, "6 5")
    top.curve(x, 0, t3, INK, 3)
    top.line([(t3, X3), (7.8, X3)], INK, 3)
    bot.line([(0, 0), (t1, V), (t2, V), (t3, 0), (7.8, 0)], COLD, 3.5)
    tp = 1.4                                                                     # the tangent at P
    s = V * tp / t1
    top.line([(tp - 0.35, x(tp) - s * 0.35), (tp + 1.4, x(tp) + s * 1.4)], COLD, 2.5, dash="8 6")   # slope = velocity: blue
    f.line(top.X(tp), top.Y(x(tp)), top.X(tp), bot.Y(v(tp)), COLD, 1.5, "3 4")
    top.point(tp, x(tp), INK, 7)
    f.tex(top.X(tp) - 12, top.Y(x(tp)) - 4, r"P", "end")
    f.tex(top.X(2.95), top.Y(X3 * 0.15), r"k = v_\text{P}", "start", COLD)                       # right of the tangent's end, under the curve
    bot.point(tp, v(tp), INK, 7)
    f.tex(bot.X(tp) - 12, bot.Y(v(tp)) - 14, r"v_\text{P}", "end", INK)
    f.tex(bot.X(3.5), bot.Y(V * 0.45), r"\Delta x", "middle", GOOD)
    # Δx on the top graph: a bracket from 0 to X3 at the right
    xb = top.X(7.9)
    f.line(xb - 6, top.Y(0), xb, top.Y(0), GOOD, 2); f.line(xb - 6, top.Y(X3), xb, top.Y(X3), GOOD, 2)
    f.line(xb, top.Y(0), xb, top.Y(X3), GOOD, 2.5)
    f.tex(xb + 8, top.Y(X3 / 2), r"\Delta x", "start", GOOD)
    for t, lab in ((t1, "t_1"), (t2, "t_2"), (t3, "t_3")):
        f.tex(bot.X(t), bot.y0 + 24, lab, "middle")
    f.tex(bot.X(0) - 10, bot.y0 + 20, "0", "end")
    f.tex(top.X(0) - 10, top.y0 + 20, "0", "end")
    return f.svg()


def ratikka():
    """The Tutki graph (pasted into inquiry.json by `python3 lessons/units/fy9-liike/figures.py`): the tram's (t,v) graph
    between two stops on 10 s and 2 m/s gridlines, every corner on a grid crossing, nothing shaded or computed."""
    f = Fig("fy9li-ratikka", 360, "Kuvaaja mittakaavassa: raitiovaunun nopeus v ajan t funktiona pysäkiltä seuraavalle. Ruudukon "
            "väli on 10 s ja 2 m/s. Nopeus kasvaa tasaisesti nollasta nopeuteen 10 m/s hetkeen 10 s, pysyy 10 metrissä sekunnissa "
            "hetkeen 40 s ja pienenee tasaisesti nollaan hetkellä 60 s.", width=440, size=21)
    ax = Axes(f, (64, 300), (336, 52), x=(0, 60), y=(0, 12), xticks=list(range(10, 61, 10)), yticks=list(range(2, 13, 2)),
              xlabel=r"t\ (\text{s})", ylabel=r"v\ (\text{m/s})", xfmt=lambda v: fi(v) if v % 20 == 0 else "")
    ax.line(TRAM, COLD, 3.5)
    for p in TRAM: ax.point(*p, COLD)
    return f.svg()


def paste_ratikka():
    """Put ratikka() into the Tutki text of inquiry.json in place of the graph there."""
    import json, pathlib, re
    p = pathlib.Path(__file__).resolve().parents[3] / "content" / "fi" / "units" / "fy9-liike" / "inquiry.json"
    raw = p.read_text(); d = json.loads(raw)
    a = next(a for a in d["activities"] if a["id"] == "aineisto")
    svg = ratikka()
    a["text"] = re.sub(r"<svg .*?</svg>", lambda m: svg, a["text"], flags=re.S) if "<svg" in a["text"] else a["text"] + "\n\n" + svg
    new = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
    if new != raw: p.write_text(new); print("pasted ratikka into inquiry.json")


def puolisuunnikas():
    """The (t,v) graph of uniformly accelerated motion for "Johda itse": a straight line from the initial velocity v_0
    at 0 to the velocity v at the time t, the trapezium under it shaded green (the displacement), its parallel sides
    v_0 and v and its width t. Symbols only (teacher 2026-11-12: a derived result is a task, not a formula)."""
    f = Fig("fy9li-puolisuunnikas", 330, "Kaavakuva tasaisesti kiihtyvän liikkeen nopeuden kuvaajasta, ei lukuarvoja. "
            "Nopeus kasvaa tasaisesti alkunopeudesta v0 hetkellä 0 nopeuteen v hetkellä t, joten kuvaaja on nouseva suora. "
            "Kuvaajan ja aika-akselin väliin jää vihreä puolisuunnikas, jonka pinta-ala on siirtymä Δx. Puolisuunnikkaan "
            "yhdensuuntaiset sivut ovat v0 ja v, ja niiden välimatka on t.", width=440, size=21)
    v0, v1, T = 2.0, 5.0, 6.0
    ax = Axes(f, (60, 280), (360, 50), x=(0, 7), y=(0, 6.2), xticks=[T], yticks=[], xlabel=r"t", ylabel=r"v",
              xfmt=lambda t: "", grid=False, origin_label=False, arrow_room=22)
    ax.area([(0, 0), (0, v0), (T, v1), (T, 0)], GOOD_LIGHT, 0.8)
    ax.guide(T, v1)
    ax.line([(0, v0), (T, v1)], COLD, 3.5)
    ax.point(0, v0, INK, 7); ax.point(T, v1, INK, 7)
    f.tex(ax.X(0) - 12, ax.Y(v0), r"v_0", "end")
    f.tex(ax.X(0) - 12, ax.Y(v1), r"v", "end")
    f.tex(ax.X(T), ax.y0 + 24, r"t", "middle")
    f.tex(ax.X(0) - 10, ax.y0 + 20, "0", "end")
    f.tex(ax.X(T / 2), ax.Y(v0 * 0.6), r"\Delta x", "middle", GOOD)
    return f.svg()


if __name__ == "__main__":
    paste_ratikka()


FIGURES = {"hero": hero, "kartta": kartta, "kuvaajat": kuvaajat, "puolisuunnikas": puolisuunnikas}
REUSE = {"kartta": "reveals: slope and area links between the (t,x), (t,v) and (t,a) graphs",
         "kuvaajat": "reveals: the tangent as velocity and the area under (t,v) as displacement (schematic)",
         "puolisuunnikas": "safe: the trapezium under a (t,v) line from v_0 to v in the time t, no numbers"}
