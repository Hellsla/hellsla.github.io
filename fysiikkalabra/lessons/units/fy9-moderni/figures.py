"""Figures of the FY9 unit fy9-moderni (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-moderni`
writes them into content/fi/units/fy9-moderni/unit.md. The unit is Finnish, so the decimal sign is a comma.

hero        the Why scene: a greenhouse on a snowy winter night, its red and blue LED grow lights glowing over rows of
            tomato plants, spruces and a starry sky behind (no text, no people)
kartta      the recognition chart of the review (Mistä tunnistan, mitä lakia käytän?): task signs -> the law or method
fotonit     the hook to scale: photon energies on a logarithmic axis from 0,1 eV to 10 MeV, the visible band, the
            red LED (1,9 eV), the ionisation energy of water (12,6 eV), a dental X-ray (60 keV) and the Cs-137 gamma
            (662 keV), with the electron-level and nuclear-level ranges
puolitus    the one law of halving: the fraction left after n half-lives (decay) or n half-value layers (shielding),
            1/2, 1/4 and 1/8 marked
pallo       the model of the dose rate at a distance: a point source, two sphere surfaces at r_1 and r_2, a cone of
            rays through both, the dose rates at the two distances, no numbers
"""
import math
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT_LIGHT, HEAT, HOT, HOT_LIGHT,
                    COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, ICE, ICE_EDGE, IRON, METAL_EDGE, COPPER, n, fi)
from figlib import Axes
import herolib as H

figlib.set_language({}, ",")

# the hook (computed here and quoted in unit.md and inquiry.json)
h, c, e = 6.626e-34, 2.998e8, 1.602e-19
E_RED = h * c / 660e-9 / e          # 1,88 eV, the red grow light
E_ION = 12.6                        # eV, the ionisation energy of a water molecule (luku Ionisoiva säteily ja elimistö)
E_XRAY = 60e3                       # eV, the mean photon energy of a dental X-ray (luku Säteily lääketieteessä ja teknologiassa)
E_CS = 662e3                        # eV, the Cs-137 (Ba-137m) gamma

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def hero():
    """A greenhouse on a snowy winter night. The sky darkens upwards with a few stars; spruces stand behind; the
    greenhouse in the middle third glows pink from rows of red and blue LED bars under its roof, and inside are rows
    of tomato plants with red fruit; the snow in front catches the light."""
    f = H.hero("fy9mo-hero", "Kuvitus: lasinen kasvihuone lumisena talviyönä. Tummalla taivaalla on tähtiä, ja taustalla on "
               "kuusimetsää. Kasvihuoneen katon alla on rivissä punaisia ja sinisiä LED-valaisimia, joiden valo täyttää "
               "kasvihuoneen vaaleanpunaisena hehkuna. Sisällä kasvaa riveittäin tomaatintaimia, joissa on punaisia tomaatteja. "
               "Valo heijastuu kasvihuoneen edessä olevalle lumelle.")
    f.rect(0, 0, 1200, 600, H.grad(f, "fy9mo-sky", INK, "#2f74b5", y1=0, y2=470))
    for k in range(46):
        x, y = H.rnd(k, 3) * 1200, H.rnd(k + 300, 3) * 300
        if 340 < x < 860 and y > 120: continue
        f.circle(x, y, 1.2 + 1.6 * H.rnd(k + 700, 3), WHITE)
    f.add(f'<circle cx="1040" cy="92" r="34" fill="{WHITE}" fill-opacity="0.9"/>')
    f.add(f'<circle cx="1056" cy="82" r="30" fill="{INK}" fill-opacity="0.85"/>')           # a crescent moon
    # spruces behind, dark against the sky
    for k, x in enumerate(range(-20, 1240, 58)):
        hh = 150 + 70 * H.rnd(k, 5)
        f.path(f"M{x - 40},430 L{x},{430 - hh} L{x + 40},430 Z", "#1f3b2d" if k % 2 else "#24452f")
    # the snow field with a soft pink light in front of the greenhouse
    f.rect(0, 420, 1200, 180, H.grad(f, "fy9mo-snow", "#eef5f9", ICE, y1=420, y2=600))
    f.add(f'<ellipse cx="600" cy="470" rx="420" ry="60" fill="{HOT_LIGHT}" fill-opacity="0.35"/>')
    # the greenhouse: a glass box with a gabled roof
    x0, x1, yb, ye, yr = 330, 870, 440, 270, 170
    f.defs_add('<linearGradient id="fy9mo-glow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2a69c"/>'
               '<stop offset="1" stop-color="#ffc078"/></linearGradient>')
    f.path(f"M{x0},{yb} V{ye} L600,{yr} L{x1},{ye} V{yb} Z", "url(#fy9mo-glow)", INK, 3)
    # the LED bars under the roof: red and blue alternating, with light cones
    for k, x in enumerate(range(370, 840, 52)):
        col = HOT if k % 3 else COLD
        y = ye + 6 + (abs(600 - (x + 18)) < 140) * 0
        f.add(f'<path d="M{x},{ye + 10} L{x + 36},{ye + 10} L{x + 58},{yb - 40} L{x - 22},{yb - 40} Z" fill="{col}" fill-opacity="0.12"/>')
        f.rect(x, ye + 2, 36, 9, col, INK, 1.5, 2)
    # tomato plants in three rows
    for row, (yy, sc) in enumerate(((410, 1.0), (392, 0.82), (378, 0.66))):
        for k, x in enumerate(range(360 + row * 14, 850, 46 - row * 4)):
            hgt = 80 * sc
            f.line(x, yy, x, yy - hgt, "#2b8a3e", 3 * sc + 1)
            for j in range(3):
                ly = yy - hgt * (0.3 + 0.3 * j)
                f.add(f'<ellipse cx="{n(x - 9 * sc)}" cy="{n(ly)}" rx="{n(10 * sc)}" ry="{n(5 * sc)}" fill="#2b8a3e" transform="rotate(-25 {n(x - 9 * sc)} {n(ly)})"/>')
                f.add(f'<ellipse cx="{n(x + 9 * sc)}" cy="{n(ly - 6 * sc)}" rx="{n(10 * sc)}" ry="{n(5 * sc)}" fill="#2b8a3e" transform="rotate(25 {n(x + 9 * sc)} {n(ly - 6 * sc)})"/>')
            if (k + row) % 2 == 0: f.circle(x + 6 * sc, yy - hgt * 0.45, 6.5 * sc, HOT, INK, 1)
            if (k + row) % 3 == 0: f.circle(x - 7 * sc, yy - hgt * 0.62, 5.5 * sc, HOT, INK, 1)
    # the planter boxes
    for yy, w in ((410, 520), (392, 470), (378, 430)):
        f.rect(600 - w / 2, yy, w, 8, COPPER, INK, 1.5, 2)
    # the glass frame: mullions and the ridge, drawn last over the light
    for x in range(x0, x1 + 1, 90):
        top = ye if x in (x0, x1) else ye - (yr - ye) * (abs(600 - x) / 270 - 1) * -1
        top = ye - (ye - yr) * (1 - abs(600 - x) / 270)
        f.line(x, yb, x, top, INK, 2.5)
    f.line(x0, ye, x1, ye, INK, 2.5)
    f.line(x0, 355, x1, 355, INK, 1.5)
    f.add(f'<path d="M{x0},{ye} L600,{yr} L{x1},{ye}" fill="none" stroke="{WHITE}" stroke-opacity="0.45" stroke-width="6"/>')
    f.path(f"M{x0},{yb} V{ye} L600,{yr} L{x1},{ye} V{yb} Z", "none", INK, 3)
    # snow on the roof edges and the ground line
    f.path(f"M{x0 - 6},{ye + 4} L600,{yr - 6} L{x1 + 6},{ye + 4} L{x1 - 4},{ye + 8} L600,{yr + 4} L{x0 + 4},{ye + 8} Z", WHITE, ICE_EDGE, 1.5)
    f.rect(x0 - 10, yb, x1 - x0 + 20, 10, IRON, INK, 2, 2)
    # a snow drift and footprints-free path; a small red shed on the left
    H.red_house(f, 120, 440, 150, 110, snow=True)
    f.path("M0,520 Q300,480 600,500 T1200,505 V600 H0 Z", WHITE, extra='fill-opacity="0.8"')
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


def _sine(f, x0, x1, y, amp, period, col=COLD, w=2.5):
    pts = [f"{n(x0 + (x1 - x0) * i / 100)},{n(y - amp * math.sin(2 * math.pi * (x1 - x0) * i / 100 / period))}" for i in range(101)]
    f.path("M" + " L".join(pts), "none", col, w)


def _mo_fotoni(f):
    _sine(f, 10, 100, 37, 12, 30)
    f.path("M112,37 l-10,-6 l0,12 z", COLD)
    _dim(f, 10, 40, 62, r"\lambda", INK, 0)
    _t(f, 126, 20, r"hf", INK, "middle", 24)


def _mo_valosahko(f):
    f.rect(6, 52, 132, 12, "#adb5bd", INK, 2, 1)
    for x in range(14, 132, 14): f.line(x, 64, x - 5, 70, MUTED, 1.5, cap="round")
    f.add('<g transform="translate(38,14) rotate(42)">'); _sine(f, 0, 46, 0, 5, 18, COLD, 2)   # the light meets the metal
    f.path("M54,0 l-8,-4 l0,8 z", COLD); f.add("</g>")
    _t(f, 12, 18, r"hf", INK, "start", 20)
    f.circle(96, 40, 6, COLD_LIGHT, VELOCITY, 2); f.line(93, 40, 99, 40, INK, 2)
    _arr(f, 96, 33, 96, 8, VELOCITY, "motion"); _t(f, 104, 10, r"E_\text{k}", VELOCITY, "start", 20)
    _t(f, 118, 46, r"W", INK, "start", 8)


def _mo_kvanttihyppy(f):
    for y, lab in ((14, r"E_\text{y}"), (54, r"E_\text{a}")):
        f.line(30, y, 100, y, INK, 3); _t(f, 24, y, lab, INK, "end", 22)
    _arr(f, 54, 16, 54, 52, MUTED, "motion")
    f.path("M76,16 Q84,24 76,34 Q68,44 76,52", "none", HEAT, 2.5)
    f.path("M76,52 l-4,-8 l8,0 z", HEAT)
    _t(f, 90, 34, r"hf", HEAT, "start", 20)


def _mo_hajoaminen(f):
    _axes(f, 20, 62, 134, 6, r"t", r"N")
    pts = [f"{n(20 + 108 * i / 60)},{n(62 - 50 * math.exp(-3.2 * i / 60))}" for i in range(61)]
    f.path("M" + " L".join(pts), "none", COLD, 2.5)
    _t(f, 14, 12, r"N_0", INK, "end", 18)


def _mo_aktiivisuus(f):
    for x, y in ((46, 30), (56, 36), (50, 44), (62, 28), (62, 46), (70, 38), (40, 40), (58, 52)):
        f.circle(x, y, 3.4, COLD_LIGHT, VELOCITY, 1.5)
    for (x2, y2) in ((120, 14), (126, 37), (120, 60)): _arr(f, 82, 37 + (y2 - 37) * 0.35, x2, y2, HEAT, "motion")
    _t(f, 12, 62, r"N", INK, "start", 8); _t(f, 130, 52, r"A", INK, "start", 8)


def _mo_massaero(f):
    f.circle(32, 37, 15, COLD_LIGHT, INK, 2); _t(f, 32, 37, r"m_1", INK, "middle", 22)
    _arr(f, 56, 37, 76, 37, MUTED, "motion")
    f.circle(94, 28, 8, COLD_LIGHT, INK, 2); f.circle(94, 48, 8, COLD_LIGHT, INK, 2)
    f.path("M108,30 Q114,24 120,30 T132,30", "none", HEAT, 2.5); _t(f, 122, 46, r"E", HEAT, "middle", 8)
    _t(f, 94, 66, r"\Delta m", INK, "middle", 22)


def _mo_annos(f):
    _arr(f, 10, 18, 40, 18, HEAT, "force")
    _arr(f, 10, 37, 74, 37, VELOCITY, "motion")
    _sine(f, 10, 90, 56, 6, 12, "#2f9e44", 2); f.path("M90,56 l-7,-4 l0,8 z", "#2f9e44")
    for y, lab, col in ((18, r"\alpha", HEAT), (37, r"\beta", VELOCITY), (56, r"\gamma", "#2f9e44")): _t(f, 104, y, lab, col, "start", 8)


def _mo_pistemainen(f):
    f.circle(18, 37, 5, HEAT, INK, 1.5)
    for ang in (-25, -12, 0, 12, 25):
        a = math.radians(ang); f.line(18 + 8 * math.cos(a), 37 + 8 * math.sin(a), 18 + 86 * math.cos(a), 37 + 86 * math.sin(a), RULE, 1.2)
    for r in (40, 80):
        f.path(f"M{n(18 + r * math.cos(math.radians(-25)))},{n(37 + r * math.sin(math.radians(-25)))} A{r},{r} 0 0 1 {n(18 + r * math.cos(math.radians(25)))},{n(37 + r * math.sin(math.radians(25)))}", "none", INK, 2)
    _dim(f, 18, 58, 62, r"r", INK, 0); _t(f, 112, 62, r"2r", INK, "middle", 10)


def _mo_heikeneminen(f):
    f.rect(52, 14, 38, 46, "#dee2e6", INK, 2, 2)
    f.block_arrow(4, 37, 50, 37, COLD, 12, 20, 14)
    _arr(f, 90, 37, 134, 37, COLD)
    _t(f, 24, 18, r"I_0", INK); _t(f, 118, 20, r"I", INK)
    _dim(f, 52, 90, 66, r"x", INK, 0)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign
    (work queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{fotonin taajuus tai aallonpituus}", [r"\to\ \text{fotonin energia}"], r"E = hf", 100, _mo_fotoni, False),
        (r"\text{valo irrottaa elektroneja}", [r"\to\ \text{valosähköinen ilmiö}"], r"hf = W + E_\text{k,max}", 190, _mo_valosahko, True),
        (r"\text{atomi lähettää tai absorboi}", [r"\to\ \text{kvanttihyppy}"], r"hf = E_\text{y} - E_\text{a}", 160, _mo_kvanttihyppy, True),
        (r"\text{ydin hajoaa ajan kuluessa}", [r"\to\ \text{hajoamislaki}"], r"N = N_0 e^{-\lambda t}", 140, _mo_hajoaminen, False),
        (r"\text{montako hajoamista sekunnissa}", [r"\to\ \text{aktiivisuus}"], r"A = \lambda N", 110, _mo_aktiivisuus, False),
        (r"\text{ydinreaktion massaero}", [r"\to\ \text{vapautuva energia}"], r"E = \Delta m c^2", 120, _mo_massaero, False),
        (r"\text{säteilyn laji otetaan huomioon}", [r"\to\ \text{ekvivalenttiannos}"], r"H = w_\text{R} D", 110, _mo_annos, True),
        (r"\text{etäisyys lähteestä muuttuu}", [r"\to\ \text{pistemäinen lähde}"], r"\dot{H} \propto 1/r^2", 120, _mo_pistemainen, False),
        (r"\text{säteily läpäisee aineen}", [r"\to\ \text{heikeneminen}"], r"I = I_0 e^{-\mu x}", 140, _mo_heikeneminen, False),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9mo-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{mikä suure annetaan? sitten tunnusmerkki}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin, mikä suure tehtävässä annetaan, ja sitten, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin alla on kuva. '
               'Fotonin taajuus tai aallonpituus: fotonin energia on Planckin vakio kertaa taajuus. Kuvassa on valoaalto, jonka aallonpituus lambda on merkitty ja jonka fotonin energia on h f. '
               'Valo irrottaa elektroneja: valosähköisessä ilmiössä fotonin energia on irrotustyö plus elektronin suurin liike-energia. Kuvassa valo osuu metallilevyyn ja levystä irtoaa elektroni, jolla on liike-energia E k. '
               'Atomi lähettää tai absorboi: kvanttihyppy, fotonin energia on ylemmän ja alemman energiatason erotus. Kuvassa on kaksi energiatasoa, E y ja E a, ja tasojen välillä lähtee fotoni, jonka energia on h f. '
               'Ydin hajoaa ajan kuluessa: hajoamislaki, jäljellä oleva määrä on alkumäärä kertaa e potenssiin miinus hajoamisvakio kertaa aika. Kuvassa on laskeva eksponenttikäyrä, joka alkaa arvosta N nolla. '
               'Montako hajoamista sekunnissa: aktiivisuus on hajoamisvakio kertaa ytimien määrä. Kuvassa on joukko ytimiä, N kappaletta, ja niistä lähtee säteilyä, aktiivisuus A. '
               'Ydinreaktion massaero: vapautuva energia on massaero kertaa valonnopeuden neliö. Kuvassa massa m yksi muuttuu kahdeksi kevyemmäksi hiukkaseksi, massaero on delta m, ja energiaa E vapautuu. '
               'Säteilyn laji otetaan huomioon: ekvivalenttiannos on säteilyn painokerroin kertaa absorboitunut annos. Kuvassa on kolme erilaista säteilyä, alfa, beeta ja gamma. '
               'Etäisyys lähteestä muuttuu: pistemäisen lähteen annosnopeus on kääntäen verrannollinen etäisyyden neliöön. Kuvassa pistemäinen lähde lähettää säteilyä kaikkiin suuntiin ja etäisyydet r ja kaksi r on merkitty. '
               'Säteily läpäisee aineen: heikennyslaki, intensiteetti on alkuintensiteetti kertaa e potenssiin miinus heikennyskerroin kertaa paksuus. Kuvassa leveä säteilykeila I nolla heikkenee ainekerroksen, paksuus x, läpi kapeammaksi keilaksi I.')


def fotonit():
    """The hook to scale: one decade of photon energy is 62 units on a logarithmic axis from 0,1 eV to 10 MeV. The
    visible band (1,7–3,3 eV) is a coloured strip; the red LED is a point at 1,88 eV; a dashed line at 12,6 eV, the
    ionisation energy of water, splits 'ei ionisoi' from 'ionisoi'; the dental X-ray (60 keV) and the Cs-137 gamma
    (662 keV) are points far to the right. Under the axis, brackets show where the electron levels (about 1–100 eV)
    and the nuclear levels (about 10 keV–10 MeV) lie."""
    f = Fig("fy9mo-fotonit", 392, "Kaavakuva, energia-akseli logaritmisessa mittakaavassa: fotonin energia elektronivoltteina "
            "kymmenesosasta kymmeneen miljoonaan, jokainen jakoväli kymmenkertainen. Näkyvä valo on kapea värikaista "
            "1,7–3,3 elektronivolttia, ja punaisen LED-valon fotoni on 1,9 elektronivolttia. Katkoviiva kohdassa 12,6 "
            "elektronivolttia on vesimolekyylin ionisaatioenergia: sen vasemmalla puolella fotoni ei ionisoi vettä, "
            "oikealla puolella ionisoi. Hammasröntgenin fotoni, noin 60 kiloelektronivolttia, ja cesium-137:n "
            "gammafotoni, 662 kiloelektronivolttia, ovat kaukana oikealla. Akselin alla hakasulkeet: atomin elektronien "
            "energiatasojen erot ovat elektronivolttien luokkaa, ytimen tasojen erot kilo- ja megaelektronivolttien.", size=24)
    X = lambda E: 54 + (math.log10(E) + 1) * 62
    ya = 196
    # the ionising side, lightly shaded
    f.rect(X(E_ION), 92, X(1e7) - X(E_ION) + 8, ya - 92, HOT_LIGHT, None, 0, extra='fill-opacity="0.28"')
    # the visible band
    f.defs_add('<linearGradient id="fy9mo-vis" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c92a2a"/>'
               '<stop offset="0.35" stop-color="#e8590c"/><stop offset="0.6" stop-color="#2b8a3e"/><stop offset="1" stop-color="#1971c2"/></linearGradient>')
    f.rect(X(1.7), ya - 14, X(3.3) - X(1.7), 28, "url(#fy9mo-vis)", INK, 1.5)
    # the axis with decade ticks
    f.arrow(40, ya, 588, ya, INK, 2.5, 13)
    for p in range(-1, 8):
        f.line(X(10 ** p), ya, X(10 ** p), ya + 8, INK, 2)
        if p in (0, 2, 4, 6):
            f.tex(X(10 ** p), ya + 30, "1" if p == 0 else rf"10^{{{p}}}", "middle", INK, size=24)
    f.tex(588, ya - 20, r"E\ (\text{eV})", "end", INK)
    # the ionisation line
    f.line(X(E_ION), 48, X(E_ION), ya + 16, INK, 2, dash="7 6")
    f.tex(X(E_ION) + 8, 28, r"\text{veden ionisaatioenergia } 12{,}6\,\text{eV}", "start", INK, size=24)
    f.tex(X(E_ION) - 14, 70, r"\text{ei ionisoi}", "end", GOOD, size=24)
    f.tex(X(E_ION) + 14, 70, r"\text{ionisoi}", "start", HOT, size=24)
    # the photons
    for E, name, val, xl in ((E_RED, r"\text{punainen LED}", r"1{,}9\,\text{eV}", 0), (E_XRAY, r"\text{röntgen}", r"60\,\text{keV}", -14),
                              (E_CS, r"\text{gamma}", r"662\,\text{keV}", 22)):
        x = X(E)
        if E == E_RED:
            # the LED's point on the top edge of the visible strip, so that the strip stays in view; its label
            # under 'ei ionisoi' with room between them
            f.line(x, ya - 14, x, 160, MUTED, 1.5)
            f.circle(x, ya - 14, 6.5, INK, WHITE, 2)
            f.tex(12, 112, name, "start", INK, size=24)
            f.tex(12, 142, val, "start", INK, size=24)
            continue
        f.line(x, ya, x, 150, MUTED, 1.5)
        f.circle(x, ya, 7.5, INK, WHITE, 2)
        f.tex(x + xl, 104, name, "middle", INK, size=24)
        f.tex(x + xl, 134, val, "middle", INK, size=24)
    # where the levels lie
    for a, b, word in ((1.0, 100.0, r"\text{elektronien tasot}"), (1e4, 1e7, r"\text{ytimen tasot}")):
        f.path(f"M{n(X(a))},{ya + 58} V{ya + 66} H{n(X(b))} V{ya + 58}", "none", INK, 2)
        f.tex((X(a) + X(b)) / 2, ya + 90, word, "middle", INK, size=24)
    f.tex(X(1.7) - 6, ya + 130, r"\text{näkyvä valo } 1{,}7\text{–}3{,}3\,\text{eV}", "start", MUTED, size=24)
    f.tex(588, ya + 166, r"\text{logaritminen asteikko}", "end", MUTED, size=24)
    return f.svg()


def puolitus():
    """One law of halving: the fraction left against n, the number of half-lives (decay) or half-value layers (gamma
    shielding), 0–5. The curve 2^(-n), with guides at n = 1, 2, 3 to 1/2, 1/4 and 1/8, and a note that it never
    reaches zero."""
    f = Fig("fy9mo-puolitus", 380, "Kuvaaja mittakaavassa: jäljellä oleva osuus puoliintumisaikojen tai "
            "puoliintumispaksuuksien lukumäärän n funktiona, n nollasta viiteen. Käyrä alkaa arvosta 1 ja laskee yhä "
            "loivemmin. Katkoviivat näyttävät, että n = 1 antaa puolet, n = 2 neljäsosan ja n = 3 kahdeksasosan. Käyrä "
            "lähestyy nollaa mutta ei saavuta sitä: hajoamisella ja gammasäteilyn vaimenemisella ei ole loppupistettä.", size=26)
    ax = Axes(f, (100, 312), (470, 62), x=(0, 5), y=(0, 1.0), xticks=[1, 2, 3, 4, 5], yticks=[0.125 * i for i in range(1, 9)],
              xlabel=r"n", ylabel=r"N/N_0,\ I/I_0",
              yfmt=lambda v: {1.0: "1", 0.5: r"\tfrac12", 0.25: r"\tfrac14", 0.125: ""}.get(round(v, 3), ""))
    ax.curve(lambda x: 0.5 ** x, 0, 5, HEAT, 3)
    for k in (1, 2, 3):
        ax.guide(k, 0.5 ** k, MUTED)
        ax.point(k, 0.5 ** k, HEAT)
    ax.point(0, 1.0, HEAT)
    f.tex(ax.X(3) + 14, ax.Y(0.125) - 14, r"\tfrac18", "start", INK, size=24)
    # what n is, on one line each as in the text (not small vertical fractions), on a white ground over the grid
    f.tex(ax.X(2.4), ax.Y(0.875), r"n = t/T_{1/2}", "start", INK, size=24, bg=True)
    f.tex(ax.X(2.4), ax.Y(0.75), r"\text{tai}\ n = d/d_{1/2}", "start", INK, size=24, bg=True)
    return f.svg()


def pallo():
    """The point source in the "Johda itse" task: rays leave the source evenly; two sphere surfaces (arcs, +-30
    degrees) at r_1 and r_2 = 2 r_1; a cone of rays (+-10 degrees) meets a patch of each surface (the far patch is
    twice as tall, four times the area); the dose rates at the two distances and the radii as arrows. No numbers
    and no formula of the result (the student derives it)."""
    f = Fig("fy9mo-pallo", 372, "Kaavakuva, ei lukuarvoja. Vasemmalla pistelähde, josta säteily lähtee tasaisesti joka suuntaan. "
            "Lähteen ympärillä on kaksi pallon pintaa, lähempi etäisyydellä r 1 ja kauempi etäisyydellä r 2. Lähteestä "
            "lähtevä säteilykeila osuu molempiin pintoihin. Kauempana sama säteily jakautuu suuremmalle alalle. Lähemmän "
            "pinnan kohdalla annosnopeus on H piste 1 ja kauemman pinnan kohdalla H piste 2.", width=530, size=24)
    cx, cy, r1, r2 = 70, 185, 170, 340
    P = lambda r, deg: (cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg)))
    def arc(r, a, b, color, w, dash=None):
        (x1, y1), (x2, y2) = P(r, a), P(r, b)
        extra = f'stroke-dasharray="{dash}"' if dash else ""
        f.path(f"M{n(x1)},{n(y1)} A{r},{r} 0 0 1 {n(x2)},{n(y2)}", "none", color, w, extra)
    # the two sphere surfaces
    arc(r1, -30, 30, MUTED, 2.5, "9 7")
    arc(r2, -30, 30, MUTED, 2.5, "9 7")
    # the cone of rays and the patches it meets
    for deg in (-10, 10):
        x, y = P(r2 + 24, deg)
        f.line(cx, cy, x, y, HOT, 2.5)
    arc(r1, -10, 10, COLD, 7)
    arc(r2, -10, 10, COLD, 7)
    # the radii
    for r, deg, lab, off, at in ((r1, -22, r"r_1", -20, 0.5), (r2, 22, r"r_2", 22, 0.33)):
        x, y = P(r - 4, deg)
        f.arrow(*P(14, deg), x, y, INK, 2.5, 12)
        mx, my = P(r * at, deg)     # r_2's label inside the near sphere, clear of its arc
        ux, uy = -math.sin(math.radians(deg)), math.cos(math.radians(deg))
        f.tex(mx + off * ux, my + off * uy, lab, "middle", INK)
    # the source
    f.circle(cx, cy, 9, HOT, WHITE, 2)
    f.tex(cx, cy + 40, r"\text{pistelähde}", "middle", INK)
    # the dose rates at the two distances, inside the cone on a white ground
    f.tex(P(r1, 0)[0] + 14, cy, r"\dot{H}_1", "start", COLD, bg=True)
    f.tex(P(r2, 0)[0] + 14, cy, r"\dot{H}_2", "start", COLD, bg=True)
    f.tex(P(r2, -30)[0] - 14, P(r2, -30)[1] + 8, r"\text{pallon pinta}", "end", MUTED)   # left of the arc's top end, end-anchored: the English words are longer (the figure is 530 wide)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "fotonit": fotonit, "puolitus": puolitus, "pallo": pallo}
REUSE = {"kartta": "reveals: the key laws of FY8 photons, the nucleus and radiation doses",
         "fotonit": "reveals: a red photon 1,9 eV is far below the 12,6 eV ionisation energy of water; X-rays and gamma far above",
         "puolitus": "safe: the halving curve 2^-n with 1/2, 1/4, 1/8 at n = 1, 2, 3",
         "pallo": "safe: a point source, sphere surfaces at r_1 and r_2 and the dose rates there, no numbers"}
