"""Figures of the unit fy9-kokeellisuus (FY9, the exam review course; scripts/figlib.py, herolib.py).
`python3 scripts/units.py figures fy9-kokeellisuus` writes them into content/fi/units/fy9-kokeellisuus/unit.md.

hero   the opening illustration: a school lab bench with a pendulum on a stand, a stopwatch, a metre stick and a
       notebook with measured points and a fitted line (no text)
kartta the overview of an experimental task: plan (question, variables, instruments) and analysis (graph, result
       with its uncertainty, error sources and conclusion) as one loop
asetelma  the skill path's worked example (invented data): the specific heat of water measured with an electric heater in an
       insulated cup; the quantities measured (m, U, I, t, T) and kept constant, and the heat lost to the surroundings
       that makes the result too large
voimakuvio  the skill path's second example: a crate pulled along a floor by a rope at constant velocity, a student's wrong
       force diagram and the right one side by side (invented situation: m = 20 kg, F = 80 N at 30 degrees)
virhe  the theory graph: mass against volume of cooking oil weighed in a beaker that was not tared. The fitted line
       has the slope rho and the intercept 52 g, the beaker's mass: a systematic error moves the line, not its slope.
       Data: m = 52,0 g + 0,910 g/cm^3 * V plus small invented scatter (example data)."""
import math
from figlib import (Fig, Axes, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, WATER, WATER_LIGHT, COLD, COLD_LIGHT, HOT, HEAT, HEAT_LIGHT,
                    SAND, SAND_LIGHT, SAND_DARK, GRAIN, ALUMINIUM, METAL_EDGE, IRON, COPPER, GOOD, GOOD_LIGHT, PAPER, n)
import herolib as H
from fbd import FBD, ground

# the theory graph's data (example data, invented and rounded)
V_OIL = [20, 40, 60, 80, 100]                    # cm^3
M_OIL = [70.4, 88.6, 106.9, 124.5, 143.3]        # g, beaker included (52,0 g) + 0,910 g/cm^3 * V + scatter


def fit(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return k, my - k * mx


def hero():
    """The lab bench of an experimental task: a pendulum swinging on a stand, a stopwatch, a metre stick and an
    open notebook with measured points and the straight line fitted through them."""
    f = H.hero("fy9ko-hero", "Kuvitus: koulun laboratorion pöytä. Vasemmalla teräksisessä telineessä riippuu langan "
               "varassa kuparinen heilurin punnus, joka on heilahtanut sivuun; katkoviivakaari näyttää heilahduksen. "
               "Pöydällä on metrimitta ja sekuntikello. Oikealla on avoin vihko, jonka ruudukolla on mittauspisteitä "
               "ja niiden lomitse vedetty suora. Kuvassa ei ole tekstiä.")
    f.rect(0, 0, 1200, 600, PAPER)
    f.rect(0, 0, 1200, 430, H.grad(f, "fy9ko-wall", "#fbf8f1", PAPER))
    for x in range(0, 1201, 100): f.line(x, 0, x, 430, RULE_LIGHT, 1.5)          # a tiled lab wall, faint
    H.window(f, 860, 60, 240, 200, "fy9ko-win")
    # the bench
    f.rect(0, 430, 1200, 170, H.grad(f, "fy9ko-bench", SAND_DARK, SAND))
    f.line(0, 430, 1200, 430, INK, 3)
    for k in range(1, 4): f.path(f"M0,{430 + 40 * k} q300,-8 600,0 t600,0", stroke=GRAIN, w=1.5, extra='stroke-opacity="0.5"')
    # the stand: base, rod, arm and clamp
    st = H.steel(f, "fy9ko-steel", vertical=False)
    f.rect(150, 410, 220, 24, IRON, INK, 2.5, 4)
    f.rect(196, 80, 14, 332, st, INK, 2)
    f.rect(196, 92, 250, 14, H.steel(f, "fy9ko-steel2", vertical=True), INK, 2)
    f.rect(420, 84, 30, 30, IRON, INK, 2, 3)
    # the pendulum: the string from the clamp, swung out by 14 degrees; the dashed arc of the swing
    px, py, L = 435, 114, 250
    a = math.radians(14)
    bx, by = px + L * math.sin(a), py + L * math.cos(a)
    f.path(f"M{n(px - L * math.sin(a))},{n(py + L * math.cos(a))} A{L},{L} 0 0 0 {n(bx)},{n(by)}", stroke=MUTED, w=2, extra='stroke-dasharray="8 7"')
    f.line(px, py, px, py + L, RULE, 2, "6 6")                                   # the rest position, faint
    f.line(px, py, bx, by, INK, 2.5)
    f.defs_add(f'<radialGradient id="fy9ko-bob" cx="0.35" cy="0.35" r="0.7"><stop offset="0" stop-color="#e2a06d"/><stop offset="1" stop-color="{COPPER}"/></radialGradient>')
    f.circle(bx, by + 20, 24, "url(#fy9ko-bob)", INK, 2.5)
    # the metre stick on the bench, with its scale
    f.rect(120, 470, 520, 30, "#f7e7a6", INK, 2.5, 3)
    for k in range(0, 51):
        x = 130 + k * 10
        f.line(x, 470, x, 470 + (14 if k % 10 == 0 else 9 if k % 5 == 0 else 6), INK, 1.5)
    # the stopwatch
    H.stopwatch(f, 720, 500, 46, 0.31)
    # the notebook: two pages, a grid, points and a fitted line
    f.path("M800,560 L815,330 L1000,322 L1000,552 Z", WHITE, INK, 2.5)
    f.path("M1000,552 L1000,322 L1185,330 L1170,560 Z", "#fbfbf7", INK, 2.5)
    f.line(1000, 322, 1000, 552, MUTED, 2)
    for k in range(1, 11):                                                       # grid on the right page
        y = 330 + k * 21
        f.line(1004, y, 1181 - k * 0.6, y, COLD_LIGHT, 1.5)
    for k in range(1, 9):
        x = 1000 + k * 20
        f.line(x, 326, x - k * 0.4, 552, COLD_LIGHT, 1.5)
    for k in range(1, 9):                                                        # lines of text on the left page
        y = 350 + k * 22
        f.line(830, y, 980 - (40 if k % 3 == 0 else 0), y, RULE, 2)
    f.line(1018, 536, 1018, 340, INK, 2); f.line(1018, 536, 1168, 536, INK, 2)    # the axes
    f.line(1022, 520, 1162, 372, COLD, 3, cap="round")                           # the fitted line
    for (x, y) in [(1040, 503), (1065, 470), (1090, 452), (1112, 418), (1138, 404), (1156, 375)]:
        f.circle(x, y, 5.5, INK, WHITE, 1.5)
    # a pencil beside the notebook
    f.path("M770,585 L905,566 L912,575 L777,594 Z", HEAT_LIGHT, INK, 2)
    f.path("M905,566 L924,569 L912,575 Z", SAND_LIGHT, INK, 1.5)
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


def _nl(f, y=50):
    _arr(f, 8, y, 138, y, INK, "motion")


def _dots(f, xs, y=44, col=COLD):
    for x in xs: f.circle(x, y, 3.8, col, INK, 1.5)


MEAS = (44, 56, 62, 70, 78, 92)


def _da_toisto(f):
    _nl(f, 54); _dots(f, MEAS, 44)
    xm = sum(MEAS) / len(MEAS)
    f.line(xm, 18, xm, 58, HEAT, 2, "4 3"); _t(f, xm, 10, r"\bar{x}", HEAT)


def _da_suhteellinen(f):
    f.rect(14, 34, 96, 16, COLD_LIGHT, INK, 2, 2); _t(f, 62, 42, r"\bar{x}", INK)
    f.line(96, 20, 124, 20, HEAT, 2.5); f.line(96, 15, 96, 25, HEAT, 2.5); f.line(124, 15, 124, 25, HEAT, 2.5)
    _t(f, 110, 8, r"\Delta x", HEAT)


def _da_karkea(f):
    _nl(f, 54); _dots(f, (50, 58, 62, 68, 74), 44); _dots(f, (122,), 44, HEAT_LIGHT)
    f.circle(122, 44, 9, "none", HEAT, 1.8)


def _da_systemaattinen(f):
    _nl(f, 54); _dots(f, (70, 76, 82, 90, 96), 44)
    f.line(36, 18, 36, 58, INK, 2, "4 3"); _t(f, 36, 10, r"x_0", INK)
    _arr(f, 38, 28, 80, 28, HEAT, "motion")


PTS = ((30, 50), (46, 44), (60, 40), (74, 30), (90, 28), (104, 18), (118, 14))


def _scatter(f, xl=r"x", yl=r"y", line=True):
    _axes(f, 20, 62, 134, 6, xl, yl)
    if line: f.line(20, 56, 128, 10, COLD, 2.2)
    for x, y in PTS: f.circle(x, y + 2, 3.2, WHITE, INK, 1.8)


def _da_suora(f): _scatter(f)


def _da_kulmakerroin(f):
    _scatter(f)
    f.line(30, 52, 118, 52, INK, 1.5, "4 3"); f.line(118, 52, 118, 14, INK, 1.5, "4 3")
    _t(f, 100, 43, r"\Delta x", INK, "middle", 18); _t(f, 124, 34, r"\Delta y", INK, "start", 18)


def _da_aariviivat(f):
    _scatter(f, line=False)
    f.line(20, 60, 128, 8, COLD, 2, "5 3"); f.line(20, 52, 128, 24, HEAT, 2, "5 3")
    _t(f, 130, 8, r"k_1", COLD, "start", 14); _t(f, 130, 28, r"k_2", HEAT, "start", 14)


def _da_st2(f):
    _axes(f, 20, 62, 134, 6, r"t^2", r"s")
    f.line(20, 62, 126, 12, COLD, 2.2)
    for x, y in ((32, 56), (50, 46), (68, 38), (86, 29), (104, 20), (118, 15)): f.circle(x, y, 3.2, WHITE, INK, 1.8)


def _da_vaihtelu(f):
    _nl(f, 54); _dots(f, MEAS, 44)
    for x in (44, 92): f.line(x, 22, x, 40, MUTED, 1.5, "3 3")
    f.line(44, 20, 92, 20, INK, 1.5); f.line(44, 15, 44, 25, INK, 1.5); f.line(92, 15, 92, 25, INK, 1.5); _t(f, 68, 8, r"2\Delta x", INK)


def _da_tulos(f):
    _nl(f, 54); f.circle(68, 40, 4.5, HEAT, INK, 1.5)
    f.line(40, 40, 96, 40, HEAT, 2.5); f.line(40, 34, 40, 46, HEAT, 2.5); f.line(96, 34, 96, 46, HEAT, 2.5)
    _t(f, 68, 22, r"\bar{x} \pm \Delta x", INK, "middle", 70)


def _da_origo(f):
    _axes(f, 20, 62, 134, 6, r"x", r"y")
    f.line(20, 62, 128, 20, MUTED, 1.8, "5 3")
    f.line(20, 46, 128, 8, COLD, 2.2)
    for x, y in ((34, 44), (56, 35), (80, 27), (104, 17), (120, 12)): f.circle(x, y + 1, 3.2, WHITE, INK, 1.8)
    f.circle(20, 46, 3.5, HEAT, INK, 1.5); _t(f, 28, 52, r"b", HEAT, "start", 8)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words: the sign on top, the choice it leads to and, as the result in a pill in the
    site's dark green, the method (no list of formulas), and under them a picture of the sign (work queue 44.7, teacher
    2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own). Stacked for a phone:
    a spine down the left from the start box."""
    rows = [
        (r"\text{mittaustuloksia on monta}", [r"\to\ \text{paras arvio}"], r"\bar{x} = \sum x_i / n", 150, _da_toisto, False),
        (r"\text{kuinka paljon tulos vaihtelee?}", [r"\to\ \text{vaihteluvälin puolikas}"], r"\Delta x = \tfrac{x_\text{max} - x_\text{min}}{2}", 160, _da_vaihtelu, True),
        (r"\text{ilmoita lopullinen tulos}", [r"\to\ \text{virhearvio mukaan}"], r"\bar{x} \pm \Delta x", 100, _da_tulos, False),
        (r"\text{onko epävarmuus pieni?}", [r"\to\ \text{suhteellinen epävarmuus}"], r"\varepsilon = \Delta x / \bar{x}", 150, _da_suhteellinen, True),
        (r"\text{suureet riippuvat lineaarisesti}", [r"\to\ \text{sovita suora}"], r"y = kx + b", 100, _da_suora, False),
        (r"\text{tulos kulmakertoimesta}", [r"\to\ \text{kaukaiset pisteet}"], r"k = \Delta y / \Delta x", 130, _da_kulmakerroin, False),
        (r"\text{malli origon kautta, suora ei}", [r"\to\ \text{systemaattinen virhe}"], r"b \neq 0", 80, _da_origo, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9ko-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan menetelmän?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{tehtävä kysyy, menetelmä vastaa}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mikä menetelmä sopii kokeellisen tehtävän kysymykseen? Jokaisen tunnusmerkin alla on kuva. '
               'Mittaustuloksia on monta: paras arvio on keskiarvo, eli tulosten summa jaettuna lukumäärällä. Kuvassa tulokset ovat lukusuoralla ja keskiarvo on katkoviivalla. '
               'Kuinka paljon tulos vaihtelee: vaihteluvälin puolikas, suurin miinus pienin tulos jaettuna kahdella. Kuvassa pienimmän ja suurimman tuloksen väli on merkitty kahdella delta x. '
               'Ilmoita lopullinen tulos: keskiarvo plus miinus virhearvio. Kuvassa keskiarvon ympärillä on virhearvion väli. '
               'Onko epävarmuus pieni: suhteellinen epävarmuus on virhearvio jaettuna keskiarvolla. Kuvassa keskiarvoa kuvaavan palkin päässä on virhearvion delta x väli. '
               'Suureet riippuvat lineaarisesti: sovita suora y on k x plus b. Kuvassa mittauspisteet ovat lähellä suoraa. '
               'Tulos kulmakertoimesta: kulmakerroin luetaan suoran kahdesta kaukana toisistaan olevasta pisteestä, k on delta y per delta x. Kuvassa on suoran kulmakertoimen kolmio, jonka sivut ovat delta x ja delta y. '
               'Malli kulkee origon kautta, mutta suora ei: vakio b ei ole nolla, mikä viittaa systemaattiseen virheeseen. Kuvassa suora leikkaa y-akselin pisteessä b ja katkoviiva origon kautta kulkeva suora jää sen alle.')


def virhe():
    """Mass against volume of oil weighed in an untared beaker: points, the fitted line extended (dashed) to the
    vertical axis, the intercept b = 52 g (the beaker) and a slope triangle k = rho."""
    k, b = fit(V_OIL, M_OIL)
    f = Fig("fy9ko-virhe", 420, "Kuvaaja mittakaavassa: dekantterilasissa punnitun ruokaöljyn massa m tilavuuden V "
            "funktiona. Viisi mittauspistettä tilavuuksilla 20, 40, 60, 80 ja 100 kuutiosenttimetriä on lähes suoralla. "
            "Pisteisiin sovitettu suora on jatkettu katkoviivana pystyakselille, jonka se leikkaa kohdassa b noin 52 g, "
            "ei origossa. Tämä vakiotermi on punnitsematta jääneen lasin massa eli systemaattinen virhe. Suoran "
            "kulmakerroin k on öljyn tiheys noin 0,91 grammaa kuutiosenttimetrille, ja se näkyy suoran kolmiosta.")
    ax = Axes(f, (80, 370), (480, 70), x=(0, 110), y=(0, 160), xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 40, 80, 120, 160],
              xlabel=r"V\ (\text{cm}^3)", ylabel=r"m\ (\text{g})")
    ax.line([(0, b), (20, b + 20 * k)], INK, 2.5, dash="8 6")
    ax.line([(20, b + 20 * k), (106, b + 106 * k)], INK, 3)
    for v, m in zip(V_OIL, M_OIL): ax.point(v, m)
    # the intercept, marked on the axis and named
    f.circle(ax.X(0), ax.Y(b), 7, HOT, WHITE, 2)
    f.tex(ax.X(3), ax.Y(34), r"b \approx 52\,\text{g} = \text{lasin massa}", "start", HOT)
    f.tex(ax.X(3), ax.Y(12), r"\text{systemaattinen virhe}", "start", INK)
    # the slope triangle between 40 and 90 cm^3 on the line
    a1, a2 = 40, 90
    f.line(ax.X(a1), ax.Y(b + a1 * k), ax.X(a2), ax.Y(b + a1 * k), COLD, 2)
    f.line(ax.X(a2), ax.Y(b + a1 * k), ax.X(a2), ax.Y(b + a2 * k), COLD, 2)
    f.tex(ax.X((a1 + a2) / 2), ax.Y(b + a1 * k) + 20, r"\Delta V", "middle", COLD)
    f.tex(ax.X(a2) + 10, ax.Y(b + (a1 + a2) / 2 * k), r"\Delta m", "start", COLD)
    f.tex(ax.X(28), ax.Y(150), r"k = \tfrac{\Delta m}{\Delta V} = \rho", "start", COLD, bg=True)
    return f.svg()


# ---- the skill path (Taitopolku): invented data ------------------------------------------------------------------
# Specific heat of water with a 60 W immersion heater (12,0 V, 5,00 A) in an open cup, 0,200 kg, 300 s, room 20,0 C.
# Heat leaks to the surroundings, P_loss = h (T - T_room) with h = 0,73 W/K, so the water warms less than c = 4190 J/(kg K)
# promises. All numbers of the unit text (stages of the example) are computed here.
W_M, W_U, W_I, W_T, W_ROOM, W_C = 0.200, 12.0, 5.00, 300.0, 20.0, 4190.0
W_P = W_U * W_I                                                  # 60,0 W
W_Q = W_P * W_T                                                  # 18,0 kJ
W_H = 0.73                                                       # W/K, the leak of the open cup
W_DT = [18.9, 19.3, 18.6]                                        # K, three runs (the first is the modelled one)
W_CS = [W_Q / (W_M * d) for d in W_DT]                           # J/(kg K): 4762, 4663, 4839
W_CMEAN = sum(W_CS) / 3
W_CDEL = (max(W_CS) - min(W_CS)) / 2


def warm(h, T0, t):
    """Water temperature (C) after t seconds in the cup that leaks h W/K: m c dT/dt = P - h (T - T_room)."""
    Te = W_ROOM + W_P / h
    return Te - (Te - T0) * math.exp(-h * t / (W_M * W_C))


assert abs((warm(W_H, 20.0, W_T) - 20.0) - W_DT[0]) < 0.05
W_MIN = [warm(W_H, 20.0, 60.0 * (i + 1)) - warm(W_H, 20.0, 60.0 * i) for i in range(5)]   # K per minute: 4,19 3,97 3,77 3,58 3,40
W_MIN2 = [round(d, 2) for d in W_MIN]
assert abs(sum(W_MIN2) - W_DT[0]) < 0.05, (W_MIN2, sum(W_MIN2))                                  # the minutes add up to the table's 18,9 K
W_DT_ONE = warm(W_H / 3, 10.0, W_T) - 10.0                      # a lid and insulation (h/3), start 10 C below the room
W_C_BETTER = W_Q / (W_M * W_DT_ONE)                              # 4205: 0,35 % above the table value


def asetelma():
    """The measurement set-up of the example: insulated cup with water, heater, thermometer, meters, stopwatch, the heat
    leaking out, and a legend of what is measured and what is kept constant."""
    f = Fig("fy9ko-asetelma", 440, "Koejärjestely, keksitty esimerkki: avoimessa kupissa on 0,200 kg vettä, jossa on sähkövastus ja lämpömittari. "
            "Vastus on kytketty jännitelähteeseen, jonka jännite U ja virta I luetaan mittareista; teho on P = UI. Sekuntikello mittaa ajan t. "
            "Oranssit nuolet kupin seinästä ja pinnasta näyttävät ympäristöön siirtyvän lämpömäärän, joka tekee tuloksesta systemaattisesti liian suuren. "
            "Alareunan selitteessä mitattavat suureet U, I, t ja T on merkitty ympyrällä ja vakiona pidettävät m, P ja alkulämpötila neliöllä.", size=24)
    # cup with water
    f.path("M120,150 L136,330 Q138,342 150,342 L270,342 Q282,342 284,330 L300,150", fill=GLASS, stroke=INK, w=3)
    f.path("M126,190 L137,328 Q139,336 150,336 L270,336 Q281,336 283,328 L294,190 Z", fill=WATER_LIGHT, stroke="none")
    f.line(126, 190, 294, 190, WATER, 2.5)
    # the immersion heater: a coil, wires up to the supply
    pts = " ".join(f"{n(150 + 4 * k)},{n(300 + (14 if k % 2 else -14))}" for k in range(0, 17))
    f.add(f'<polyline points="{pts}" fill="none" stroke="{HOT}" stroke-width="4" stroke-linejoin="round"/>')
    f.line(150, 300, 150, 120, INK, 3); f.line(214, 300, 214, 120, INK, 3)
    f.path("M150,120 L150,96 L384,96", stroke=INK, w=3); f.path("M214,120 L214,80 L384,80", stroke=INK, w=3)
    f.line(120, 304, 146, 304, MUTED, 1.5, "5 4"); f.tex(14, 304, r"\text{vastus}", "start", HOT, w=90)
    f.line(110, 236, 128, 236, MUTED, 1.5, "5 4"); f.tex(14, 236, r"m", "start", INK, w=40)
    # thermometer
    f.rect(246, 110, 14, 210, WHITE, INK, 2.5, 7); f.rect(250, 190, 6, 130, HOT, "none", 0); f.circle(253, 326, 12, HOT, INK, 2.5)
    for k in range(7): f.line(260, 126 + 28 * k, 268, 126 + 28 * k, INK, 1.5)
    f.tex(272, 108, r"T", "start", INK, w=30)
    # supply with the two meters
    f.rect(384, 60, 190, 150, SAND_LIGHT, INK, 3, 10)
    for cx, sym in ((430, r"V"), (528, r"A")):
        f.circle(cx, 108, 30, WHITE, INK, 2.5); f.tex(cx, 108, sym, "middle", INK, w=30)
    f.tex(430, 156, r"U", "middle", INK, w=30); f.tex(528, 156, r"I", "middle", INK, w=30)
    f.tex(479, 190, r"P = UI", "middle", INK, size=22, w=100)
    # stopwatch and its time
    H.stopwatch(f, 520, 270, 34, 0.0)
    f.tex(520, 330, r"t", "middle", INK, w=30)
    # the heat leaving the cup
    f.arrow(302, 250, 344, 250, HEAT, 4, 16); f.arrow(290, 330, 332, 330, HEAT, 4, 16)
    f.arrow(180, 186, 180, 150, HEAT, 4, 16)
    f.tex(352, 250, r"Q_\text{häviö}", "start", HEAT, w=90)
    # legend
    f.line(20, 372, 580, 372, RULE_LIGHT, 1.5)
    f.circle(32, 394, 8, COLD, WHITE, 1.5); f.tex(50, 394, r"\text{mitataan: } U,\ I,\ t,\ T", "start", INK, size=22, w=320)
    f.rect(24, 414, 16, 16, GOOD, WHITE, 1.5); f.tex(50, 422, r"\text{vakiona: } m,\ P,\ T_\text{alku}", "start", INK, size=22, w=320)
    return f.svg()


# the second example: a crate of 20 kg pulled by a rope at 30 degrees above the floor with 80 N, at constant velocity
C_M, C_F, C_ANG = 20.0, 80.0, 30.0
C_G = C_M * 9.81                                                 # 196 N
C_FX, C_FY = C_F * math.cos(math.radians(C_ANG)), C_F * math.sin(math.radians(C_ANG))   # 69,3 N and 40,0 N
C_N = C_G - C_FY                                                 # 156 N: the rope lifts the crate a little
C_MU = C_FX / C_N                                                # 0,444: the friction coefficient, with f = F cos(30)


def voimakuvio():
    """A crate pulled along a floor at constant velocity: the student's diagram (N drawn as long as G, and a "force of
    motion" that does not exist) and the right diagram (G, N, T, f cancel: N = G - T sin 30, f = T cos 30)."""
    f = Fig("fy9ko-voimakuvio", 312, "Kaksi voimakuviota samasta tilanteesta: 20 kg:n laatikkoa vedetään köydellä lattialla tasaisella nopeudella. "
            "Vasemmalla opiskelijan virheellinen kuvio: laatikko on suorakulmio, jonka keskipisteestä lähtee paino G alas ja alapinnasta tukivoima N ylös yhtä pitkänä kuin paino, "
            "vaikka köysi nostaa laatikkoa. Lisäksi laatikon etupinnasta lähtee eteenpäin nuoli, jota ei ole olemassa, koska liikkeen suuntaan ei vaikuta mitään omaa voimaa. "
            "Oikealla oikea kuvio: paino 196 N alas, tukivoima 156 N ylös eli lyhyempi kuin paino, köyden jännitysvoima 80 N ylös oikealle 30 asteen kulmassa ja kitka 69 N vasemmalle laatikon vasemmasta alakulmasta. "
            "Sininen nopeusnuoli osoittaa oikealle laatikon yläpuolella.", size=24)
    S = 0.5
    f.line(300, 12, 300, 300, RULE, 1.5, "6 6")
    f.tex(150, 22, r"\text{opiskelijan piirros}", "middle", MUTED); f.tex(450, 22, r"\text{oikea voimakuvio}", "middle", MUTED)
    for cx, wrong in ((130, True), (430, False)):
        cy = 140
        FBD(f, S).motion(r"\overline{v}", (1, 0), (cx + 30, cy + 72), 60, lab=(24, 0))
        if wrong:
            d = FBD(f, S, body=(cx, cy, 100, 56), wrong="N drawn as long as G, although the rope lifts the crate (N = G - F sin 30); an extra force of motion in the direction of v does not exist (no force carries the crate on)")
            d.force("G", (0, -C_G), (cx, cy), "gravity", lab=(22, 0))
            d.force("N", (0, C_G), (cx - 30, cy + 28), "normal", surface=0, lab=(-22, 0))
            d.force("F_\\text{liike}", (C_FX * 0.8, 0), (cx + 50, cy + 14), "other", tex=r"\overline{F}_\text{liike}", lab=(34, 4))
        else:
            d = FBD(f, S, body=(cx, cy, 100, 56), m=C_M, a=(0, 0))
            d.force("G", (0, -C_G), (cx, cy), "gravity", lab=(22, 0))
            d.force("N", (0, C_N), (cx - 30, cy + 28), "normal", surface=0, lab=(-22, 0))
            d.force("T", (C_FX, C_FY), (cx + 50, cy), "tension", rope=(C_FX, C_FY), lab=(22, -8))
            d.force("F_mu", (-C_FX, 0), (cx - 50, cy + 28), "friction", surface=0, tex=r"\overline{F}_{\mu}", lab=(-8, -22))
        if wrong:
            d.force("T", (C_FX, C_FY), (cx + 50, cy - 10), "tension", rope=(C_FX, C_FY), lab=(22, -8))
            d.force("F_mu", (-C_FX, 0), (cx - 50, cy + 28), "friction", surface=0, tex=r"\overline{F}_{\mu}", lab=(-8, -22))
        d.draw()
    f.tex(150, 286, r"N = G\ \text{on väärin}", "middle", HOT, size=22, w=270)
    f.tex(450, 286, r"\Sigma\overline{F} = \overline{0}", "middle", GOOD, size=22, w=270)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "virhe": virhe, "asetelma": asetelma, "voimakuvio": voimakuvio}
