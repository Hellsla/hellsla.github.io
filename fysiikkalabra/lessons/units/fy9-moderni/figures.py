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


# ---- the icons of the recognition chart (work queue 67.3; teacher 2026-12-06, B 300 and B 301): scripts/tunnistuskaavio.py ----
# An icon is drawn straight into 64 x 64 units with the kit of tunnistuskaavio.py: four colours (G outlines and letters,
# O the acting quantity, L the matter, Q the secondary), symbols only, and every coloured mark has its symbol beside it.
import tunnistuskaavio as K
from tunnistuskaavio import G, O, L, Q, it, iarr, iline, idots, idim, iaxes


def _aalto(f, x0, x1, y, amp, period, col=O, w=2):
    iline(f, "M" + " L".join(f"{x0 + (x1 - x0) * i / 80:.1f},{y - amp * math.sin(2 * math.pi * (x1 - x0) * i / 80 / period):.1f}" for i in range(81)), col, w)


def _karki(f, x, y, col=O):
    f.path(f"M{n(x)},{n(y)} l-7,-4.5 v9 Z", col, col, 1)


def _mo_fotoni(f):
    _aalto(f, 3, 51, 26, 11, 24); _karki(f, 60, 26)
    iline(f, "M9,30 V52 M33,30 V52", Q, 1.2, "3 2.5")
    iline(f, "M9,47 H33 M9,43 v8 M33,43 v8", G, 1.2); it(f, 21, 58, r"\lambda", "middle", 12, 10)
    it(f, 49, 8, r"hf", "middle", 12, 18)


def _mo_valosahko(f):
    f.rect(2, 46, 60, 11, Q, G, 1.5, 1)
    _aalto(f, 3, 24, 26, 4, 10.5, O, 1.8); iarr(f, 24, 26, 32, 42)
    it(f, 13, 12, r"hf", "middle", 12, 18)
    f.circle(39, 34, 5, L, G, 1.5); iline(f, "M36,34 h6", G, 1.5)
    iarr(f, 39, 27, 39, 6, Q); it(f, 51, 12, r"E_\text{k}", "middle", 12, 18)
    it(f, 56, 37, r"W", "middle", 12, 12)


def _mo_kvanttihyppy(f):
    iline(f, "M18,12 H50 M18,52 H50", G, 2.5)
    it(f, 8, 12, r"E_\text{y}", "middle", 12, 16); it(f, 8, 52, r"E_\text{a}", "middle", 12, 16)
    iarr(f, 26, 15, 26, 49, Q)
    iline(f, "M34,32 q4,-8 8,0 t8,0 t8,0", O, 2); iarr(f, 56, 32, 63, 32)
    it(f, 48, 43, r"hf", "middle", 12, 18)


def _mo_hajoaminen(f):
    pts = [f"{13 + 44 * i / 40:.1f},{52 - 38 * math.exp(-3 * i / 40):.1f}" for i in range(41)]
    iaxes(f, r"t", None, 13, 52, 62, 4)
    it(f, 24, 6, r"N", "middle", 12, 11); it(f, 4.5, 15, r"N_0", "middle", 12, 16)
    iline(f, "M" + " L".join(pts), O, 2)


def _mo_aktiivisuus(f):
    for x, y in ((11, 28), (21, 24), (16, 37), (27, 33), (6, 38), (24, 44), (13, 47)): f.circle(x, y, 4, L, G, 1.3)
    for x2, y2 in ((55, 10), (60, 34), (55, 56)): iarr(f, 34, 34 + (y2 - 34) * 0.3, x2, y2)
    it(f, 9, 10, r"N", "middle", 12, 11); it(f, 43, 56, r"A", "middle", 12, 10)


def _mo_massaero(f):
    f.circle(13, 27, 12, L, G, 1.5); it(f, 13, 27, r"m_1", "middle", 12, 18)
    iarr(f, 28, 27, 37, 27, Q)
    f.circle(47, 15, 7, L, G, 1.5); f.circle(47, 39, 7, L, G, 1.5)
    iline(f, "M44,55 q2.5,-6 5,0 t5,0", O, 2); iarr(f, 53, 55, 63, 55)
    it(f, 36, 55, r"E", "middle", 12, 10); it(f, 14, 52, r"\Delta m", "middle", 12, 22)


def _mo_annos(f):
    for y, lab, dash in ((12, r"\alpha", None), (32, r"\beta", None), (52, r"\gamma", None)):
        if lab == r"\gamma": _aalto(f, 4, 38, y, 5, 11); iarr(f, 38, y, 46, y)
        elif lab == r"\beta": iarr(f, 4, y, 46, y)
        else: iarr(f, 4, y, 28, y, O, 4, 8)
        it(f, 56, y, lab, "middle", 13, 12)


def _mo_pistemainen(f):
    f.circle(6, 26, 4.5, O, G, 1.2)
    for ang in (-28, 0, 28):
        a = math.radians(ang); iline(f, f"M{6 + 8 * math.cos(a):.1f},{26 + 8 * math.sin(a):.1f} L{6 + 56 * math.cos(a):.1f},{26 + 56 * math.sin(a):.1f}", Q, 1.2)
    c, s = math.cos(math.radians(28)), math.sin(math.radians(28))
    for r in (24, 48): iline(f, f"M{6 + r * c:.1f},{26 - r * s:.1f} A{r},{r} 0 0 1 {6 + r * c:.1f},{26 + r * s:.1f}", G, 1.5)
    iline(f, "M6,31 V60", Q, 1, "2 2"); iline(f, "M6,53 H30 M30,49 v8", G, 1.2); it(f, 19, 61, r"r", "middle", 12, 8)
    it(f, 51, 56, r"2r", "middle", 12, 16)


def _mo_heikeneminen(f):
    f.rect(22, 6, 20, 40, Q, G, 1.5, 2)
    iarr(f, 1, 26, 20, 26, O, 6, 9); iarr(f, 44, 26, 62, 26, O, 2)
    it(f, 10, 9, r"I_0", "middle", 12, 16); it(f, 54, 12, r"I", "middle", 12, 8)
    iline(f, "M22,53 H42 M22,49 v8 M42,49 v8", G, 1.2); it(f, 52, 54, r"d", "middle", 12, 9)


def kartta(cols=1):
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    row per sign in the task's own words (YO language): its icon, the sign, the choice it leads to and, as the result in
    a pill, the law or method (no list of formulas). A row is (sign, choice, law, pill width, icon). The compact layout
    (work queue 67.3, B 300 and B 301): rows without frames in three layouts from the same rows, one column for a phone
    and print (`kartta`), two for a tablet (`kartta-2`) and three from 1024 px (`kartta-3`); site.css shows one of them."""
    rows = [
        (r"\text{fotonin taajuus tai aallonpituus}", r"\to\ \text{fotonin energia}", r"E = hf", 100, _mo_fotoni),
        (r"\text{valo irrottaa elektroneja}", r"\to\ \text{valosähköinen ilmiö}", r"hf = W + E_\text{k,max}", 190, _mo_valosahko),
        (r"\text{atomi lähettää tai absorboi}", r"\to\ \text{kvanttihyppy}", r"hf = E_\text{y} - E_\text{a}", 160, _mo_kvanttihyppy),
        (r"\text{ydin hajoaa ajan kuluessa}", r"\to\ \text{hajoamislaki}", r"N = N_0 e^{-\lambda t}", 140, _mo_hajoaminen),
        (r"\text{montako hajoamista sekunnissa}", r"\to\ \text{aktiivisuus}", r"A = \lambda N", 110, _mo_aktiivisuus),
        (r"\text{ydinreaktion massaero}", r"\to\ \text{vapautuva energia}", r"E = \Delta m c^2", 120, _mo_massaero),
        (r"\text{säteilyn laji otetaan huomioon}", r"\to\ \text{ekvivalenttiannos}", r"H = w_\text{R} D", 110, _mo_annos),
        (r"\text{etäisyys lähteestä muuttuu}", r"\to\ \text{pistemäinen lähde}", r"\dot{H} \propto 1/r^2", 120, _mo_pistemainen),
        (r"\text{säteily läpäisee aineen}", r"\to\ \text{heikeneminen}", r"I = I_0 e^{-\mu d}", 140, _mo_heikeneminen),
    ]
    return K.rivit("fy9mo-kartta", ARIA_KARTTA, r"\textbf{mistä tunnistan lain?}", r"\text{mikä suure annetaan? sitten tunnusmerkki}", rows, cols, mid=True)


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin, mikä suure tehtävässä annetaan, ja sitten, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva. '
               'Fotonin taajuus tai aallonpituus: fotonin energia on Planckin vakio kertaa taajuus. Kuvassa on valoaalto, jonka aallonpituus lambda on merkitty ja jonka fotonin energia on h f. '
               'Valo irrottaa elektroneja: valosähköisessä ilmiössä fotonin energia on irrotustyö plus elektronin suurin liike-energia. Kuvassa valo osuu metallilevyyn ja levystä irtoaa elektroni, jolla on liike-energia E k. '
               'Atomi lähettää tai absorboi: kvanttihyppy, fotonin energia on ylemmän ja alemman energiatason erotus. Kuvassa on kaksi energiatasoa, E y ja E a, ja tasojen välillä lähtee fotoni, jonka energia on h f. '
               'Ydin hajoaa ajan kuluessa: hajoamislaki, jäljellä oleva määrä on alkumäärä kertaa e potenssiin miinus hajoamisvakio kertaa aika. Kuvassa on laskeva eksponenttikäyrä, joka alkaa arvosta N nolla. '
               'Montako hajoamista sekunnissa: aktiivisuus on hajoamisvakio kertaa ytimien määrä. Kuvassa on joukko ytimiä, N kappaletta, ja niistä lähtee säteilyä, aktiivisuus A. '
               'Ydinreaktion massaero: vapautuva energia on massaero kertaa valonnopeuden neliö. Kuvassa massa m yksi muuttuu kahdeksi kevyemmäksi hiukkaseksi, massaero on delta m, ja energiaa E vapautuu. '
               'Säteilyn laji otetaan huomioon: ekvivalenttiannos on säteilyn painokerroin kertaa absorboitunut annos. Kuvassa on kolme erilaista säteilyä, alfa, beeta ja gamma. '
               'Etäisyys lähteestä muuttuu: pistemäisen lähteen annosnopeus on kääntäen verrannollinen etäisyyden neliöön. Kuvassa pistemäinen lähde lähettää säteilyä kaikkiin suuntiin ja etäisyydet r ja kaksi r on merkitty. '
               'Säteily läpäisee aineen: heikennyslaki, intensiteetti on alkuintensiteetti kertaa e potenssiin miinus vaimennuskerroin kertaa paksuus. Kuvassa leveä säteilykeila I nolla heikkenee ainekerroksen, paksuus d, läpi kapeammaksi keilaksi I.')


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


FIGURES = {"hero": hero, "kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3), "fotonit": fotonit, "puolitus": puolitus, "pallo": pallo}
LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}        # the two- and three-column layouts of `kartta` (scripts/tunnistuskaavio.py): one figure in the catalog
REUSE = {"kartta": "reveals: the key laws of FY8 photons, the nucleus and radiation doses",
         "fotonit": "reveals: a red photon 1,9 eV is far below the 12,6 eV ionisation energy of water; X-rays and gamma far above",
         "puolitus": "safe: the halving curve 2^-n with 1/2, 1/4, 1/8 at n = 1, 2, 3",
         "pallo": "safe: a point source, sphere surfaces at r_1 and r_2 and the dose rates there, no numbers"}
