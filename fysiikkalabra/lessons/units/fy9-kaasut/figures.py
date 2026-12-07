"""Figures of the FY9 unit fy9-kaasut (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-kaasut`
writes them into content/fi/units/fy9-kaasut/unit.md. The unit is Finnish, so the decimal sign is a comma.

hero        the Why scene: a frosty winter morning; a car has stood outside all night beside a lit, warm garage where
            its tyres were last pumped; a frosted thermometer on the wall (no text, no people)
kartta      the concept map of the review: pressure p = F/A at the top, three branches (liquid, gas, heat engine)
rengas      the hook's answer to scale: the tyre's total pressure = air pressure + gauge reading, at +20 °C and -20 °C
kone        the energy flows of a heat engine to scale: Q1 = 1000 J in, W = 350 J out as work, Q2 = 650 J to the cold
"""
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT_LIGHT, HEAT, HOT, HOT_LIGHT,
                    COLD, COLD_LIGHT, ICE, IRON, ALUMINIUM, METAL_EDGE, GOOD, GOOD_LIGHT, n, fi)
import herolib as H

figlib.set_language({}, ",")

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)

# rengas: the hook (numbers quoted in unit.md and inquiry.json; p0 = 101 kPa, the tyre's volume taken as constant)
P0 = 101.0                                   # kPa, air pressure
GAUGE_WARM = 230.0                           # kPa, the gauge reading in the warm garage
T_WARM, T_COLD = 20 + 273.15, -20 + 273.15   # K
P_WARM = P0 + GAUGE_WARM                     # 331 kPa total
P_COLD = P_WARM * T_COLD / T_WARM            # 285,8 kPa total
GAUGE_COLD = P_COLD - P0                     # 184,8 kPa: the gauge drops by about 45 kPa

# kone: the example heat engine of the theory summary
Q1, W = 1000.0, 350.0
Q2 = Q1 - W                                  # 650 J; eta = W / Q1 = 0,35


def hero():
    """A frosty winter dawn in a Finnish yard: a lit garage with its door open (warm inside, a compressor hose on the
    wall), a car that has stood outside all night with frost on its roof, a thermometer on the wall low in its scale."""
    f = H.hero("fy9ka-hero", "Kuvitus: pakkasaamu pihalla. Vasemmalla autotalli, jonka ovi on auki ja jonka sisällä palaa lämmin "
               "valo; seinällä roikkuu paineilmaletku. Pihalla seisoo auto, joka on ollut ulkona koko yön: sen katolla ja "
               "ikkunoissa on huurretta. Autotallin ulkoseinän lämpömittarin punainen pylväs on matalalla. Taustalla "
               "lumiset kuuset ja vaalea aamutaivas.")
    f.rect(0, 0, 1200, 600, H.grad(f, "fy9ka-sky", "#9fc3e0", "#f3e3cf"))
    f.add(f'<circle cx="980" cy="300" r="70" fill="{HEAT_LIGHT}" fill-opacity="0.55"/>')     # the low sun at dawn
    f.add(f'<circle cx="980" cy="300" r="44" fill="#ffd8a8"/>')
    H.forest(f, 330, 46, 34, "#3d5a4a", seed=7, depth=26)
    # snow
    f.path("M0,330 Q300,316 600,326 T1200,322 V600 H0 Z", "#f8fbfd")
    f.path("M0,470 Q320,452 640,466 T1200,462 V600 H0 Z", "#e6eff5")
    for k in range(26):                                   # frost sparkle on the snow
        x, y = 40 + H.rnd(k, 5) * 1120, 350 + H.rnd(k + 70, 5) * 230
        f.line(x - 5, y, x + 5, y, WHITE, 2, cap="round"); f.line(x, y - 5, x, y + 5, WHITE, 2, cap="round")
    # spruces
    for x, h in ((700, 190), (770, 150), (1130, 210), (1185, 160)):
        H.spruce(f, x, 400, h, "#2b6a3e")
        f.path(f"M{n(x - h * 0.3)},{n(400 - h * 0.17)} L{n(x)},{n(400 - h * 0.37)} L{n(x + h * 0.3)},{n(400 - h * 0.17)} "
               f"l-{n(h * 0.06)},-{n(h * 0.02)} L{n(x)},{n(400 - h * 0.31)} Z", WHITE)
    # garage: red wooden wall, open door with warm light inside
    gx, gy, gw, gh = 70, 470, 420, 230
    f.rect(gx, gy - gh, gw, gh, HOT, INK, 3)
    for k in range(1, int(gw / 14)): f.line(gx + k * 14, gy - gh + 3, gx + k * 14, gy - 3, HOT_LIGHT, 1)
    f.rect(gx, gy - gh, 10, gh, WHITE, INK, 2); f.rect(gx + gw - 10, gy - gh, 10, gh, WHITE, INK, 2)
    f.path(f"M{gx - 24},{gy - gh} L{gx + gw / 2},{gy - gh - 96} L{gx + gw + 24},{gy - gh} Z", WHITE, INK, 3)
    f.path(f"M{gx - 24},{gy - gh} L{gx + gw / 2},{gy - gh - 96} L{gx + gw + 24},{gy - gh} l-9,9 L{gx + gw / 2},{gy - gh - 84} L{gx - 15},{gy - gh + 9} Z", ICE)
    dx, dw, dh = gx + 40, 250, 180                        # the open door
    f.rect(dx, gy - dh, dw, dh, H.grad(f, "fy9ka-warm", "#ffe8c2", HEAT_LIGHT), INK, 3)
    f.rect(dx + 6, gy - dh, dw - 12, 10, IRON)            # the rolled-up door
    f.add(f'<circle cx="{dx + dw / 2}" cy="{gy - dh + 30}" r="10" fill="#fff4e0" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<path d="M{dx},{gy} L{dx + dw},{gy} L{dx + dw + 70},{gy + 60} L{dx - 50},{gy + 60} Z" fill="{HEAT_LIGHT}" fill-opacity="0.35"/>')
    # compressor and its hose inside the garage
    f.rect(dx + 24, gy - 64, 64, 64, COLD, INK, 2.5, 6)
    f.circle(dx + 56, gy - 40, 13, WHITE, INK, 2); f.line(dx + 56, gy - 40, dx + 63, gy - 47, INK, 2, cap="round")
    f.path(f"M{dx + 88},{gy - 50} Q{dx + 150},{gy - 140} {dx + 190},{gy - 100} Q{dx + 222},{gy - 66} {dx + 200},{gy - 30}",
           stroke=INK, w=4, extra='stroke-linecap="round"')
    f.rect(dx + 192, gy - 34, 16, 22, ALUMINIUM, INK, 2, 3)
    # shelf with a tyre inside
    f.rect(dx + 140, gy - dh + 52, 96, 8, "#b8622d", INK, 1.5)
    f.circle(dx + 210, gy - 30, 28, INK); f.circle(dx + 210, gy - 30, 12, ALUMINIUM, INK, 2)
    # thermometer on the outer wall, low in its scale (cold)
    H.thermometer(f, gx + gw - 40, gy - 40, 30, HOT, 140)
    f.rect(gx + gw - 49, gy - 180, 18, 140, "none", ICE, 2, 9)
    # the car outside, facing left, frost on the roof and windows
    cy = 520
    f.path(f"M640,{cy} L646,{cy - 40} Q654,{cy - 58} 680,{cy - 62} L728,{cy - 86} Q760,{cy - 98} 812,{cy - 98} L874,{cy - 98} "
           f"Q912,{cy - 96} 938,{cy - 66} L980,{cy - 52} Q1002,{cy - 46} 1004,{cy - 22} L1004,{cy} Z", "#5c7c99", INK, 3)
    f.path(f"M694,{cy - 62} L738,{cy - 82} Q766,{cy - 92} 806,{cy - 92} L806,{cy - 62} Z", GLASS, INK, 2)
    f.path(f"M818,{cy - 92} L870,{cy - 92} Q900,{cy - 88} 922,{cy - 62} L818,{cy - 62} Z", GLASS, INK, 2)
    for k in range(9):                                    # frost on the glass
        x = 712 + k * 23 + 6 * H.rnd(k, 3)
        f.line(x, cy - 66, x + 10, cy - 84 + 8 * H.rnd(k + 9, 3), ICE, 2, cap="round")
    f.path(f"M736,{cy - 92} Q790,{cy - 108} 870,{cy - 102} Q912,{cy - 98} 930,{cy - 76} L922,{cy - 72} Q900,{cy - 92} 868,{cy - 94} "
           f"Q800,{cy - 98} 740,{cy - 86} Z", WHITE)       # snow on the roof
    f.rect(652, cy - 34, 14, 12, "#fff4e0", INK, 1.5, 3)
    for cx in (712, 930):
        f.circle(cx, cy + 2, 30, INK); f.circle(cx, cy + 2, 14, ALUMINIUM, INK, 2)
    f.path(f"M618,{cy + 34} Q820,{cy + 46} 1030,{cy + 34}", stroke="#c9d6e0", w=6, extra='stroke-linecap="round"')
    return f.svg()


# ---- the icons of the recognition chart (work queue 67.1; teacher 2026-12-06, B 300 and B 301): scripts/tunnistuskaavio.py ----
# An icon is drawn straight into 64 x 64 units with the kit of tunnistuskaavio.py: four colours (G outlines and letters,
# O the acting quantity, L the matter, Q the secondary), symbols only, and every coloured mark has its symbol beside it.
import tunnistuskaavio as K
from tunnistuskaavio import G, O, L, Q, it, iarr, iline, idots, idim


def _ka_paine(f):
    iline(f, "M8,52 H56")
    f.rect(18, 40, 28, 12, L, G, 1.5, 1.5)
    iarr(f, 32, 8, 32, 37); it(f, 41, 19, r"\overline{F}")
    it(f, 53, 45, r"A")


def _ka_tank(f):
    f.rect(12.8, 28, 38.4, 25.2, L)
    iline(f, "M13,28 H51", Q)
    iline(f, "M12,22 V54 H52 V22")
    idim(f, 24, 28, 46); f.circle(36, 46, 2.2, G, None)
    it(f, 31, 37, r"h")


def _ka_neste(f):
    _ka_tank(f); it(f, 44, 37, r"\rho")


def _ka_kokonais(f):
    _ka_tank(f); iarr(f, 38, 5, 38, 25); it(f, 48, 12, r"p_0")


def _ka_tila(f):
    f.rect(12, 14, 40, 38, L, G, 1.5, 3)
    idots(f, [(20, 24), (30, 20), (42, 26), (24, 38), (37, 36), (46, 43), (20, 46), (32, 46)])
    it(f, 30, 30, r"n"); it(f, 6, 9, r"p"); it(f, 58, 9, r"V"); it(f, 58, 57, r"T")


def _ka_kaksi_tilaa(f):
    f.rect(4, 22, 18, 22, L, G, 1.5, 2); f.rect(40, 16, 20, 30, L, G, 1.5, 2)
    idots(f, [(9, 28), (16, 33), (10, 39), (46, 22), (54, 28), (46, 34), (54, 40)])
    iarr(f, 26, 33, 36, 33, Q)
    it(f, 1, 9, r"p_1V_1T_1", "start", 10.5, 40); it(f, 63, 56, r"p_2V_2T_2", "end", 10.5, 40)


def _ka_kelvin(f):
    f.path("M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z", L, G, 1.5)
    f.add(f'<path d="M24,24 V46" fill="none" stroke="{O}" stroke-width="3" stroke-linecap="round"/>'); f.circle(24, 47, 5, O, None)
    iline(f, "M30,16 h4 M30,24 h4 M30,32 h4", Q, 1.2)
    it(f, 40, 23, r"\theta")
    iarr(f, 38, 42, 50, 42, G); it(f, 57, 42, r"T")


def _ka_cyl(f, top):
    """A cylinder of gas with its piston's lower face at `top`."""
    f.rect(16, top, 32, 56 - top, L)
    iline(f, "M16,10 V56 H48 V10")
    f.rect(16, top - 5, 32, 5, Q, G, 1.5)


def _ka_tyo(f):
    _ka_cyl(f, 30)
    iline(f, "M16,18 H48", G, 1.2, "3 2.5")                      # the piston's earlier place
    idots(f, [(22, 38), (34, 36), (42, 44), (26, 48), (38, 50)])
    iarr(f, 32, 2, 32, 22); it(f, 40, 8, r"p")
    idim(f, 53, 18, 25); it(f, 57, 36, r"\Delta V", "middle", 11, 18)


def _ka_sisaenergia(f):
    _ka_cyl(f, 28)
    idots(f, [(22, 36), (34, 34), (42, 42), (26, 47), (38, 50)])
    iarr(f, 32, 3, 32, 20, G); it(f, 42, 9, r"W")
    iarr(f, 63, 44, 51, 44); it(f, 57, 35, r"Q")


def _ka_kone(f):
    f.rect(18, 22, 24, 20, L, G, 1.5, 3)
    iarr(f, 30, 3, 30, 19); it(f, 41, 9, r"Q_1")
    iarr(f, 44, 32, 60, 32, G); it(f, 53, 22, r"W")
    iarr(f, 30, 45, 30, 60, Q); it(f, 41, 55, r"Q_2")


def kartta(cols=1):
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    row per sign in the task's own words (YO language): its icon, the sign, the choice it leads to and, as the result in
    a pill, the law or method (no list of formulas). A row is (sign, choice, law, pill width, icon). The compact layout
    (work queue 67.1, B 300 and B 301): rows without frames in three layouts from the same rows, one column for a phone
    and print (`kartta`), two for a tablet (`kartta-2`) and three from 1024 px (`kartta-3`); site.css shows one of them."""
    rows = [
        (r"\text{voima jakautuu pinta-alalle}", r"\to\ \text{paine}", r"p = F/A", 96, _ka_paine),
        (r"\text{syvyys nesteessä}", r"\to\ \text{nesteen paine}", r"p = \rho g h", 96, _ka_neste),
        (r"\text{syvyys ja ilmanpaine}", r"\to\ \text{kokonaispaine}", r"p = p_0 + \rho g h", 140, _ka_kokonais),
        (r"\text{ainemäärä (mol) tiedossa}", r"\to\ \text{tilanyhtälö}", r"pV = nRT", 110, _ka_tila),
        (r"\text{tila muuttuu, ainemäärä ei}", r"\to\ \text{kaksi tilaa}", r"p_1V_1/T_1 = p_2V_2/T_2", 176, _ka_kaksi_tilaa),
        (r"\text{lämpötila celsiusasteina}", r"\to\ \text{muunna kelvineiksi}", r"T = \theta + 273{,}15\,\text{K}", 170, _ka_kelvin),
        (r"\text{paine vakio, tilavuus muuttuu}", r"\to\ \text{työn suuruus}", r"W = p\Delta V", 108, _ka_tyo),
        (r"\text{sisäenergia muuttuu}", r"\to\ \text{1. pääsääntö}", r"\Delta U = Q + W", 128, _ka_sisaenergia),
        (r"\text{kone ottaa lämmön, tekee työn}", r"\to\ \text{hyötysuhde}", r"\eta = W/Q_1", 106, _ka_kone),
    ]
    return K.rivit("fy9ka-kartta", ARIA_KARTTA, r"\textbf{mistä tunnistan lain?}", r"\text{tilanne ensin, sitten tunnusmerkki}", rows, cols)


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita tilanteesta ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. '
               'Voima jakautuu pinta-alalle: paine on voima jaettuna pinta-alalla. Kuvassa levyä, jonka pinta-ala on A, painaa voima F alas. '
               'Syvyys nesteessä: nesteen paine on tiheys kertaa putoamiskiihtyvyys kertaa syvyys. Kuvassa on nestesäiliö, jonka nesteen tiheys on rho ja syvyys pinnasta h. '
               'Syvyys ja ilmanpaine: kokonaispaine on pinnan paine, yleensä ilmanpaine, plus nesteen paine. Kuvassa nesteen pintaa painaa ilmanpaine p nolla ja syvyys on h. '
               'Ainemäärä tiedossa: käytä tilanyhtälöä, paine kertaa tilavuus on ainemäärä kertaa kaasuvakio kertaa lämpötila. Kuvassa on astia, jossa on kaasua, ja kaasun suureet p, V, T ja n. '
               'Tila muuttuu, ainemäärä ei: kirjoita kaksi tilaa, paineen ja tilavuuden tulo jaettuna lämpötilalla on sama alussa ja lopussa. Kuvassa kaasu siirtyy tilasta yksi tilaan kaksi, ja kummallakin on p, V ja T. '
               'Lämpötila celsiusasteina: muunna kelvineiksi lisäämällä 273,15. Kuvassa on lämpömittari, jonka lukema theta on celsiusasteina ja josta saadaan lämpötila T kelvineinä. '
               'Paine vakio, tilavuus muuttuu: työn suuruus on paine kertaa tilavuuden muutoksen suuruus. Kuvassa kaasun mäntä siirtyy ja tilavuus muuttuu määrän delta V vakiopaineessa p. '
               'Sisäenergia muuttuu: lämpöopin ensimmäinen pääsääntö, sisäenergian muutos on lämpö plus työ. Kuvassa kaasuun tuodaan lämpöä Q ja mäntä tekee siihen työtä W. '
               'Kone ottaa lämmön ja tekee työn: lämpövoimakoneen hyötysuhde on työ jaettuna otetulla lämmöllä. Kuvassa kone ottaa lämmön Q yksi, tekee työn W ja luovuttaa lämmön Q kaksi.')


def rengas():
    """Two horizontal bars to scale (1 px = 1 kPa): the tyre's total pressure split into the air pressure 101 kPa and
    the gauge reading, in the warm garage (+20 °C) and after the frosty night (-20 °C)."""
    f = Fig("fy9ka-rengas", 330, f"Pylväskuvio mittakaavassa: renkaan ilman kokonaispaine kahdessa lämpötilassa. Kumpikin vaakapylväs on "
            f"jaettu kahteen osaan: ilmanpaine 101 kPa ja mittarin näyttämä ylipaine. Lämpimässä autotallissa, +20 °C, "
            f"ylipaine on 230 kPa ja kokonaispaine 331 kPa. Pakkasyön jälkeen, −20 °C, kokonaispaine on 286 kPa ja "
            f"ylipaine 185 kPa. Kokonaispaine on pienentynyt kelvinlämpötilan suhteessa, mutta mittarin lukema on "
            f"pienentynyt 45 kPa eli noin viidenneksen.", width=480, size=20)
    s, x0 = 1.0, 40                           # px per kPa
    X = lambda p: x0 + s * p
    rows = [(60, r"+20\,{}^\circ\text{C}", GAUGE_WARM, P_WARM, HOT_LIGHT, HOT), (172, r"-20\,{}^\circ\text{C}", GAUGE_COLD, P_COLD, COLD_LIGHT, COLD)]
    ybase = 268
    for t in (100, 200, 300):
        f.line(X(t), 40, X(t), ybase, RULE_LIGHT, 1.5)
    for y, label, gauge, total, light, dark in rows:
        f.tex(x0 + 10, y - 22, label, "start", dark)
        f.rect(X(0), y, s * P0, 46, SAND_LIGHT, INK, 2)
        f.rect(X(P0), y, s * gauge, 46, light, INK, 2)
        f.tex(X(P0 / 2), y + 23, r"p_0", "middle", INK)
        f.tex(X(P0 + gauge / 2), y + 23, fr"\Delta p = {fi(round(gauge))}", "middle", INK)
        f.tex(X(total) + 8, y + 23, fi(round(total)) + r"\,\text{kPa}", "start", INK)
    f.arrow(x0 - 1, ybase, 404, ybase, INK, 2.5, 13)
    f.line(x0, ybase + 1, x0, 40, INK, 2.5)
    for t in (100, 200, 300):
        f.line(X(t), ybase, X(t), ybase + 7, INK, 2)
        f.tex(X(t), ybase + 24, fi(t), "middle", MUTED)
    f.tex(x0 - 6, ybase + 24, "0", "end", MUTED)
    f.tex(410, ybase, r"p\ (\text{kPa})", "start")
    return f.svg()


def kone():
    """The energy flows of a heat engine, arrow widths to scale (0,1 px per joule): Q1 = 1000 J from the hot source
    into the engine, W = 350 J out to the right as work, Q2 = 650 J down to the colder surroundings."""
    f = Fig("fy9ka-kone", 470, "Lämpövoimakoneen energiavirrat yhden kierroksen aikana, nuolten leveydet mittakaavassa. Ylhäällä "
            "kuuma lähde, jonka lämpötila on T1. Siitä tulee alas koneeseen leveä lämpönuoli Q1 = 1000 J. Koneesta lähtee "
            "oikealle kapea vihreä nuoli, työ W_k = 350 J, ja alas kylmempään ympäristöön, jonka lämpötila on T2, lämpönuoli "
            "Q2 = 650 J. Lähtevät nuolet ovat yhteensä yhtä leveät kuin tuleva nuoli.", width=420, size=20)
    s = 0.1
    cx = 150
    f.rect(16, 12, 388, 62, HOT_LIGHT, HOT, 2.5, 12)
    f.tex(210, 43, r"\text{kuuma lähde } T_1", "middle", INK)
    ex, ey, ew, eh = cx - 70, 196, 140, 84             # the engine
    f.block_arrow(cx, 74, cx, ey, HEAT_LIGHT, shaft=s * Q1, head=s * Q1 + 26, headlen=24)
    f.tex(cx + s * Q1 / 2 + 22, 132, r"Q_1 = 1000\,\text{J}", "start", HEAT)
    f.rect(ex, ey, ew, eh, ALUMINIUM, INK, 3, 14)
    f.tex(cx, ey + eh / 2, r"\text{kone}", "middle", INK)
    xq2 = cx - s * W / 2                                 # Q2 leaves the left part of the engine's base, W its right side
    f.block_arrow(xq2, ey + eh, xq2, 392, HEAT_LIGHT, shaft=s * Q2, head=s * Q2 + 26, headlen=24)
    f.tex(xq2 + s * Q2 / 2 + 22, 340, r"Q_2 = 650\,\text{J}", "start", HEAT)
    f.block_arrow(ex + ew, ey + eh / 2, 330, ey + eh / 2, GOOD, shaft=s * W, head=s * W + 22, headlen=22)
    f.tex(ex + ew + 10, ey + eh / 2 - 38, r"W_\text{k} = 350\,\text{J}", "start", GOOD)
    f.rect(16, 394, 388, 62, COLD_LIGHT, COLD, 2.5, 12)
    f.tex(210, 425, r"\text{kylmempi ympäristö } T_2", "middle", INK)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3), "rengas": rengas, "kone": kone}
LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}        # the two- and three-column layouts of `kartta` (scripts/tunnistuskaavio.py): one figure in the catalog
