"""Figures of the FY9 unit fy9-tasavirta (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-tasavirta`
writes them into content/fi/units/fy9-tasavirta/unit.md. The unit is Finnish, so the decimal sign is a comma.
Circuit diagrams use the IEC symbols of FY6 (lessons/FY6/fy6-5/figures.py): a resistor is a rectangle, a source two
plates (long +, short -), a lamp a circle with a cross; conventional current from + to - as violet arrows (#7048e8).

hero        the Why scene: a red summer cottage by a lake at dusk, one window lit, a solar panel on a stand in the yard
            with its cable to a battery box at the wall, a cool box on the porch steps, spruces, a birch, a jetty
            with a rowing boat and the lit window reflected in the water (no text, no people)
kartta      the recognition chart of the review (Mistä tunnistan, mitä lakia käytän?): task signs -> the law or method
mokki       the hook answered: the 12 V battery with the LED lights (6,0 W) and the cool box (48 W) in parallel;
            the currents 0,50 A and 4,0 A join into 4,5 A
piiri       the source model for "Johda itse": a battery (dashed box) as an emf E and an internal resistance R_s in
            series, its terminals connected to an external resistor R; the current I and the terminal voltage U
napa        the source model as a graph: the terminal voltage falls linearly with the current, from E on the U axis
            to the short-circuit current on the I axis; the slope is -R_s (schematic, no numbers)
"""
import math
import figlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT, HEAT_LIGHT, HOT,
                    COLD, COLD_LIGHT, WATER, WATER_LIGHT, IRON, METAL_EDGE, ALUMINIUM, COPPER, GOOD, n, fi)
import herolib as H

figlib.set_language({}, ",")

CUR = "#7048e8"     # conventional current (FY6: violet)

# the hook (computed here and quoted in unit.md and inquiry.json)
U_BAT = 12.0                 # V
P_LED, P_BOX = 6.0, 48.0     # W
I_LED, I_BOX = P_LED / U_BAT, P_BOX / U_BAT     # 0,50 A and 4,0 A
I_ALL = I_LED + I_BOX                           # 4,5 A
Q_BAT = 100.0                # Ah
T_ALL, T_LED = Q_BAT / I_ALL, Q_BAT / I_LED     # 22,2 h and 200 h


# --- circuit pieces (as in lessons/FY6/fy6-5/figures.py) ------------------------------------------------------
def wire(f, *pts):
    f.add('<polyline points="' + " ".join(f"{n(x)},{n(y)}" for x, y in pts) + f'" fill="none" stroke="{INK}" '
          'stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def resistor(f, x, y, vertical=False, length=64, width=24):
    w, h = (width, length) if vertical else (length, width)
    f.rect(x - w / 2, y - h / 2, w, h, WHITE, INK, 3)


def lamp(f, x, y, r=20):
    f.circle(x, y, r, WHITE, INK, 3)
    d = r * 0.7071
    f.line(x - d, y - d, x + d, y + d, INK, 3); f.line(x - d, y + d, x + d, y - d, INK, 3)


def source(f, x, y, gap=16):
    f.line(x - 26, y - gap / 2, x + 26, y - gap / 2, INK, 3)
    f.line(x - 13, y + gap / 2, x + 13, y + gap / 2, INK, 7)


def node(f, x, y): f.circle(x, y, 6, INK)


def current_head(f, x, y, d):
    s = 10
    pts = {"r": [(x + s, y), (x - s, y - s * 0.8), (x - s, y + s * 0.8)], "l": [(x - s, y), (x + s, y - s * 0.8), (x + s, y + s * 0.8)],
           "d": [(x, y + s), (x - s * 0.8, y - s), (x + s * 0.8, y - s)], "u": [(x, y - s), (x - s * 0.8, y + s), (x + s * 0.8, y + s)]}[d]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", CUR)


# --- hero -----------------------------------------------------------------------------------------------------
def hero():
    """A red summer cottage by a lake at dusk. The sky fades from deep blue to a warm band at the horizon, a crescent
    moon and a few stars; the far shore is a dark line of spruces. The cottage stands on the near shore, its windows
    lit warm yellow; on a stand in the yard a solar panel faces the last light, its cable running to a grey battery box
    at the wall. A blue cool box sits on the porch steps. A jetty runs into the lake with a rowing boat beside it."""
    f = H.hero("fy9tv-hero", "Kuvitus: punainen kesämökki järven rannalla iltahämärässä. Taivas on ylhäällä tummansininen ja "
               "taivaanrannassa lämpimän oranssi, ja siellä on kuunsirppi ja muutama tähti. Mökin ikkunoista loistaa lämmin "
               "keltainen valo. Pihalla on telineen varassa aurinkopaneeli, jonka johto "
               "kulkee mökin seinällä olevaan harmaaseen akkulaatikkoon. Kuistin portailla on sininen kylmälaukku. Rannassa "
               "on laituri ja soutuvene, taustalla vastarannan kuusimetsä, ja mökin vieressä kasvaa koivu ja kuusia.")
    # the sky and the moon
    f.rect(0, 0, 1200, 380, H.grad(f, "fy9tv-sky", "#2c3a6b", "#f2a65a", y1=0, y2=380))
    for k in range(26):
        x, y = H.rnd(k, 4) * 1200, H.rnd(k + 300, 4) * 170
        f.circle(x, y, 1.2 + 1.4 * H.rnd(k + 700, 4), WHITE)
    f.path("M1021.5,50 A34,34 0 1 0 1021.5,114 A36,36 0 0 1 1021.5,50 Z", "#fff3bf")
    # the far shore and the lake
    H.forest(f, 372, 46, 26, "#26372f", seed=3)
    f.rect(0, 380, 1200, 220, H.grad(f, "fy9tv-lake", "#46618c", "#1e2f48"))
    for k in range(9):
        y = 396 + k * 22
        f.line(60 + 90 * H.rnd(k, 2), y, 260 + 120 * H.rnd(k + 40, 2), y, "#7d93b8", 2, cap="round")
        f.line(820 + 80 * H.rnd(k + 80, 2), y, 1000 + 110 * H.rnd(k + 90, 2), y, "#7d93b8", 2, cap="round")
    # the near shore: a grassy bank under the cottage
    f.path("M0,452 Q180,420 360,428 Q560,436 760,446 Q860,452 920,500 Q960,560 1000,600 L0,600 Z", "#3e6b47")
    f.path("M0,470 Q200,446 420,454 Q760,476 860,520 Q900,560 930,600 L0,600 Z", "#355d3e")
    # the cottage
    x0, yb, w, h = 300, 440, 330, 150
    H.red_house(f, x0, yb, w, h)
    for k in range(int((w - 40) / 70)):
        wx = x0 + 30 + k * 70
        f.rect(wx + 3, yb - h * 0.72 + 3, 34, h * 0.4 - 6, H.grad(f, f"fy9tv-win{k}", "#fff3bf", "#ffc078"))
        f.line(wx + 20, yb - h * 0.72, wx + 20, yb - h * 0.32, WHITE, 3)
        f.rect(wx, yb - h * 0.72, 40, h * 0.4, "none", INK, 2)
    f.add(f'<ellipse cx="{x0 + w / 2}" cy="{yb - h * 0.52}" rx="200" ry="70" fill="#ffd43b" fill-opacity="0.10"/>')
    # porch steps and the cool box
    f.rect(x0 + w - 70, yb, 80, 12, "#c9a46a", INK, 2)
    f.rect(x0 + w - 60, yb + 12, 90, 12, "#c9a46a", INK, 2)
    f.rect(x0 + w - 48, yb - 34, 56, 34, COLD, INK, 2.5, 5)
    f.rect(x0 + w - 52, yb - 42, 64, 12, WHITE, INK, 2.5, 4)
    f.rect(x0 + w - 30, yb - 50, 20, 8, WHITE, INK, 2, 3)
    # the battery box on the wall, left of the windows
    f.rect(x0 + 14, yb - 50, 44, 34, ALUMINIUM, INK, 2.5, 4)
    f.rect(x0 + 20, yb - 58, 8, 8, INK); f.rect(x0 + 44, yb - 58, 8, 8, HOT)
    # the solar panel on its stand in the yard, left of the cottage, and its cable to the battery box
    px, py = 120, 352
    f.line(px + 20, py + 46, px + 10, 448, IRON, 6, cap="round")
    f.line(px + 120, py + 10, px + 136, 446, IRON, 6, cap="round")
    f.path(f"M{px},{py + 52} L{px + 40},{py - 34} L{px + 168},{py - 52} L{px + 140},{py + 28} Z", "#1f3b6e", INK, 3)
    for t in (0.25, 0.5, 0.75):
        a = (px + 40 * t, py + 52 - 86 * t); b = (px + 140 + 28 * t, py + 28 - 80 * t)
        f.line(a[0], a[1], b[0], b[1], "#5c7cb5", 1.5)
    for t in (0.2, 0.4, 0.6, 0.8):
        a = (px + 140 * t, py + 52 - 24 * t); b = (px + 40 + 128 * t, py - 34 - 18 * t)
        f.line(a[0], a[1], b[0], b[1], "#5c7cb5", 1.5)
    f.path(f"M{px + 136},{py + 40} Q{px + 170},{yb - 6} {x0 + 14},{yb - 26}", "none", INK, 3)
    # trees: spruces at the left edge and behind the cottage's right corner, a birch beside the porch
    H.spruce(f, 46, 462, 210, "#2f5d3a")
    H.spruce(f, 690, 452, 230, "#2f5d3a")
    H.birch(f, 790, 470, 170)
    # the jetty and the rowing boat
    f.path("M840,476 L1110,500 L1110,512 L840,490 Z", "#b08850", INK, 2.5)
    for x in (880, 960, 1040, 1100): f.line(x, 480 + (x - 840) * 0.09, x, 540 + (x - 840) * 0.09, "#6b4f2e", 5)
    f.path("M1000,540 Q1060,566 1150,548 L1162,532 Q1080,540 990,528 Z", "#e9e4d8", INK, 2.5)
    f.line(1040, 538, 1110, 536, IRON, 3)
    return f.svg()


# ---- the icons of the recognition chart (work queue 67.3; teacher 2026-12-06, B 300 and B 301): scripts/tunnistuskaavio.py ----
# An icon is drawn straight into 64 x 64 units with the kit of tunnistuskaavio.py: four colours (G outlines and letters,
# O the acting quantity, L the matter, Q the secondary), symbols only, and every coloured mark has its symbol beside it.
import tunnistuskaavio as K
from tunnistuskaavio import G, O, L, Q, it, iarr, iline, idots, idim, iaxes


def _paristo(f, x, y):
    """A cell on a vertical wire centred at (x, y): the long plate (the positive pole) up."""
    iline(f, f"M{n(x - 6)},{n(y - 3)} h12", G, 2); iline(f, f"M{n(x - 3)},{n(y + 3)} h6", G, 3.5)


def _vastus(f, x, y, vertical=False):
    f.rect(x - 4, y - 8, 8, 16, L, G, 1.5, 1) if vertical else f.rect(x - 8, y - 4, 16, 8, L, G, 1.5, 1)


def _virtanuoli(f, x=56, y0=25, y1=45):
    iarr(f, x, y0, x, y1, O); it(f, x + 6, (y0 + y1) / 2, r"I", "middle", 12, 8)


def _tv_virta(f):
    f.rect(1, 18, 62, 22, L, G, 1.5, 2)
    iline(f, "M32,14 V44", Q, 1.2, "3 2.5")
    for x, y in ((11, 24), (22, 33), (43, 26), (54, 33)):
        f.circle(x, y, 4.5, "#ffffff", G, 1.2); iline(f, f"M{x - 2.5},{y} h5 M{x},{y - 2.5} v5", G, 1.2)
    it(f, 32, 7, r"\Delta Q", "middle", 12, 22)
    iarr(f, 20, 52, 44, 52); it(f, 52, 52, r"I", "middle", 12, 8)


def _tv_resistanssi(f):
    iline(f, "M8,29 V16 H22 M38,16 H56 V54 H8 V35"); _paristo(f, 8, 32)
    _vastus(f, 30, 16); it(f, 30, 6, r"R", "middle", 12, 10)
    iline(f, "M22,28 H38 M22,24.5 v7 M38,24.5 v7", G, 1.2); it(f, 30, 39, r"U", "middle", 12, 10)
    _virtanuoli(f)


def _tv_johdin(f):
    f.rect(3, 20, 42, 20, L, G, 1.5, 0)
    f.path("M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z", Q, G, 1.5)
    it(f, 23, 30, r"\rho", "middle", 12, 10)
    iline(f, "M3,49 H45 M3,45 v8 M45,45 v8", G, 1.2); it(f, 24, 59, r"\ell", "middle", 12, 9)
    it(f, 58, 13, r"A", "middle", 12, 10); iarr(f, 57, 20, 49, 27, G, 1.2, 4)


def _tv_sarja(f):
    iline(f, "M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35"); _paristo(f, 8, 32)
    _vastus(f, 21, 18); _vastus(f, 43, 18)
    it(f, 21, 7, r"R_1", "middle", 12, 18); it(f, 43, 7, r"R_2", "middle", 12, 18)
    _virtanuoli(f)


def _tv_rinnan(f):
    iline(f, "M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54"); _paristo(f, 7, 32)
    for x in (19, 42): _vastus(f, x, 32, True); f.circle(x, 10, 2.2, G, None); f.circle(x, 54, 2.2, G, None)
    it(f, 31, 32, r"R_1", "middle", 12, 14); it(f, 55, 32, r"R_2", "middle", 12, 14)


def _tv_haara(f):
    iline(f, "M2,32 H28 L58,10 M28,32 L58,54"); f.circle(28, 32, 3, G, None)
    iarr(f, 4, 24, 21, 24); it(f, 12, 12, r"I_1", "middle", 12, 14)
    iarr(f, 30, 21, 44, 11); it(f, 56, 22, r"I_2", "middle", 12, 14)
    iarr(f, 30, 43, 44, 53); it(f, 56, 41, r"I_3", "middle", 12, 14)


def _tv_silmukka(f):
    iline(f, "M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35"); _paristo(f, 10, 32)
    _vastus(f, 23, 18); _vastus(f, 45, 18)
    it(f, 19, 6, r"\Delta V_1", "middle", 12, 26); it(f, 48, 6, r"\Delta V_2", "middle", 12, 26)
    iline(f, "M37,30 a10,10 0 1 1 -10,10", O, 2); iline(f, "M23,43.5 L27,39.5 L31,43.5", O, 2)
    it(f, 20, 31, r"\varepsilon", "middle", 12, 9)


def _tv_teho(f):
    iline(f, "M8,29 V20 H22 M38,20 H56 V56 H8 V35"); _paristo(f, 8, 32)
    f.circle(30, 20, 8, L, G, 1.5); iline(f, "M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5", G, 1.2)
    iline(f, "M30,8 V2 M20,11 L16,6 M40,11 L44,6", O, 2)
    iline(f, "M22,36 H38 M22,32.5 v7 M38,32.5 v7", G, 1.2); it(f, 30, 46, r"U", "middle", 12, 10)
    _virtanuoli(f, 56, 28, 48)


def _tv_sisainen(f):
    f.rect(2, 5, 27, 55, "none", Q, 1.5, 4, 'stroke-dasharray="3 2.5"')
    iline(f, "M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40")
    _vastus(f, 10, 24, True); _paristo(f, 10, 43)
    it(f, 21, 24, r"r", "middle", 12, 8); it(f, 22, 44, r"\varepsilon", "middle", 12, 9)
    _vastus(f, 43, 11); it(f, 43, 22, r"R", "middle", 12, 10)
    _virtanuoli(f, 56, 25, 45)


def kartta(cols=1):
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    row per sign in the task's own words (YO language): its icon, the sign, the choice it leads to and, as the result in
    a pill, the law or method (no list of formulas). A row is (sign, choice, law, pill width, icon). The compact layout
    (work queue 67.3, B 300 and B 301): rows without frames in three layouts from the same rows, one column for a phone
    and print (`kartta`), two for a tablet (`kartta-2`) and three from 1024 px (`kartta-3`); site.css shows one of them."""
    rows = [
        (r"\text{varausta kulkee ajassa}", r"\to\ \text{virta}", r"I = \Delta Q/\Delta t", 130, _tv_virta),
        (r"\text{jännite ja virta tunnetaan}", r"\to\ \text{resistanssi}", r"U = RI", 100, _tv_resistanssi),
        (r"\text{johtimen mitat ja aine}", r"\to\ \text{resistanssi}", r"R = \rho\ell/A", 120, _tv_johdin),
        (r"\text{sarjaan kytketyt}", r"\to\ \text{sama virta}", r"R_\text{kok} = \Sigma R", 140, _tv_sarja),
        (r"\text{rinnan kytketyt}", r"\to\ \text{sama jännite}", r"1/R_\text{kok} = \Sigma 1/R", 150, _tv_rinnan),
        (r"\text{virta haarautuu}", r"\to\ \text{haarapiste}", r"\Sigma I_\text{t} = \Sigma I_\text{l}", 150, _tv_haara),
        (r"\text{suljettu silmukka}", r"\to\ \text{jännitteet}", r"\Sigma\Delta V = 0", 130, _tv_silmukka),
        (r"\text{laitteen teho tai energia}", r"\to\ \text{teho}", r"P = UI", 100, _tv_teho),
        (r"\text{paristolla on sisäinen vastus}", r"\to\ \text{johda silmukalla}", r"\Sigma\Delta V = 0", 130, _tv_sisainen),
    ]
    return K.rivit("fy9tv-kartta", ARIA_KARTTA, r"\textbf{mistä tunnistan lain?}", r"\text{piirrä kytkentä ensin, sitten tunnusmerkki}", rows, cols, mid=True)


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä kytkentäkaavio ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on piirikuva. '
               'Varausta kulkee ajassa: virta on varaus jaettuna ajalla. Kuvassa johtimen poikkileikkauksen läpi kulkee positiivisia varauksia, varaus delta Q, ja virta I osoittaa oikealle. '
               'Jännite ja virta tunnetaan: resistanssi saadaan Ohmin laista, jännite on resistanssi kertaa virta. Kuvassa on paristo ja vastus R, jonka yli on jännite U ja jonka läpi kulkee virta I. '
               'Johtimen mitat ja aine: resistanssi on resistiivisyys kertaa pituus jaettuna poikkipinta-alalla. Kuvassa on johdin, jonka pituus on ell, poikkipinta-ala A ja aineen resistiivisyys rho. '
               'Sarjaan kytketyt: virta on sama ja kokonaisresistanssi on resistanssien summa. Kuvassa paristo ja kaksi vastusta R yksi ja R kaksi ovat peräkkäin samassa virtapiirissä, virta I. '
               'Rinnan kytketyt: jännite on sama ja kokonaisresistanssin käänteisluku on käänteislukujen summa. Kuvassa kaksi vastusta R yksi ja R kaksi on kytketty rinnan pariston yli. '
               'Virta haarautuu: haarapisteeseen tulevien virtojen summa on yhtä suuri kuin lähtevien. Kuvassa virta I yksi tulee haarapisteeseen ja jakautuu virroiksi I kaksi ja I kolme. '
               'Suljettu silmukka: jännitteiden summa on nolla. Kuvassa silmukassa ovat lähdejännite epsilon ja vastusten jännitteet delta V yksi ja delta V kaksi, ja nuoli kiertää silmukan. '
               'Laitteen teho tai energia: teho on jännite kertaa virta. Kuvassa lamppu on pariston yli, lampun jännite on U ja virta I. '
               'Paristolla on sisäinen vastus: napajännite johdetaan kiertämällä piiri, jännitteiden summa on nolla. Kuvassa pariston sisään on merkitty lähdejännite epsilon ja sisäinen vastus r katkoviivalla, ja ulkoinen vastus R on piirissä.')


# --- the hook answered ----------------------------------------------------------------------------------------
def mokki():
    """The cottage circuit: the 12 V battery on the left, the LED lights (a lamp) and the cool box (a resistor) in
    parallel; violet currents 4,5 A in the main wire, 0,50 A and 4,0 A in the branches. Not to scale."""
    f = Fig("fy9tv-mokki", 356, "Kytkentäkaavio, ei mittakaavassa. Vasemmalla 12 voltin akku, plusnapa ylhäällä. Akkuun on kytketty "
            "rinnan kaksi haaraa: LED-valot, joiden teho on 6,0 wattia, ja kylmälaukku, jonka teho on 48 wattia. Violetit "
            "virtanuolet: akun plusnavasta lähtee 4,5 ampeerin virta, joka jakautuu haarautumispisteessä 0,50 ampeerin virraksi "
            "LED-valoihin ja 4,0 ampeerin virraksi kylmälaukkuun. Haarojen virrat yhtyvät alajohtimessa ja palaavat akun "
            "miinusnapaan.", size=24)
    xb, x1, x2, yt, ybt, yc = 60, 250, 410, 70, 320, 195
    wire(f, (xb, yc - 8), (xb, yt), (x2, yt), (x2, yc - 32))
    wire(f, (x2, yc + 32), (x2, ybt), (xb, ybt), (xb, yc + 8))
    wire(f, (x1, yt), (x1, yc - 20)); wire(f, (x1, yc + 20), (x1, ybt))
    source(f, xb, yc)
    f.tex(xb + 34, yc - 22, r"+", "start", INK, size=24)
    f.tex(xb + 36, yc + 18, r"12\,\text{V}", "start", INK)
    node(f, x1, yt); node(f, x1, ybt)
    lamp(f, x1, yc)
    resistor(f, x2, yc, vertical=True)
    f.tex(x1 + 32, yc - 16, r"\text{LED}", "start", INK)
    f.tex(x1 + 32, yc + 18, r"6{,}0\,\text{W}", "start", INK)
    f.tex(x2 + 26, yc - 16, r"\text{kylmälaukku}", "start", INK)
    f.tex(x2 + 26, yc + 18, r"48\,\text{W}", "start", INK)
    current_head(f, (xb + x1) / 2, yt, "r")
    f.tex((xb + x1) / 2, yt - 30, r"4{,}5\,\text{A}", "middle", CUR)
    current_head(f, x1, yc + 72, "d")
    f.tex(x1 - 14, yc + 72, r"0{,}50\,\text{A}", "end", CUR)
    current_head(f, x2, yc + 72, "d")
    f.tex(x2 - 14, yc + 72, r"4{,}0\,\text{A}", "end", CUR)
    current_head(f, (xb + x1) / 2, ybt, "l")
    f.tex((xb + x1) / 2, ybt + 24, r"4{,}5\,\text{A}", "middle", CUR)
    return f.svg()


# --- the source model, for "Johda itse" ------------------------------------------------------------------------
def piiri():
    """The battery as a model: inside a dashed box the emf E (a source symbol) and the internal resistance R_s in
    series, the terminals + and - on the box's right edge, the voltage U between them; the external resistor R is
    connected to the terminals, and the violet current I runs from + through R back to -. No numbers."""
    f = Fig("fy9tv-piiri", 330, "Kytkentäkaavio, ei lukuarvoja. Vasemmalla katkoviivalaatikko, paristo. Sen sisällä on "
            "sarjassa lähdejännite E, piirretty jännitelähteen merkillä, ja sisäinen resistanssi R s, piirretty vastuksena. "
            "Laatikon oikeassa reunassa ovat pariston navat, plusnapa ylhäällä ja miinusnapa alhaalla, ja niiden välissä "
            "napajännite U. Napoihin on kytketty ulkoinen vastus R. Violetti virta I kulkee plusnavasta vastuksen R kautta "
            "takaisin miinusnapaan.", size=24)
    xs, xt, xR, yt, yb = 150, 310, 470, 60, 290
    f.rect(50, 28, xt - 50, 254, "none", MUTED, 2.5, 12, extra='stroke-dasharray="9 7"')
    f.tex(64, 262, r"\text{paristo}", "start", MUTED, size=18)
    wire(f, (xs, 142), (xs, yt), (xt, yt), (xR, yt), (xR, 140))
    wire(f, (xs, 158), (xs, 177))                                          # from the source to R_s: one unbroken series circuit
    wire(f, (xR, 220), (xR, yb - 30), (xt, yb - 30), (xs, yb - 30), (xs, 233))
    source(f, xs, 150)
    f.tex(xs + 34, 134, r"+", "start", INK, size=22)
    f.tex(xs - 34, 150, r"E", "end", INK)
    resistor(f, xs, 205, vertical=True, length=56)
    f.tex(xs - 26, 205, r"R_\text{s}", "end", INK)
    node(f, xt, yt); node(f, xt, yb - 30)
    f.tex(xt + 14, yt + 24, r"+", "start", INK, size=22)
    f.tex(xt + 14, yb - 30 - 24, r"-", "start", INK, size=22)
    f.arrow(xt - 30, yb - 44, xt - 30, yt + 14, MUTED, 2.5, 12)
    f.tex(xt - 42, (yt + yb - 30) / 2, r"U", "end", MUTED)
    resistor(f, xR, 180, vertical=True, length=80)
    f.tex(xR + 24, 180, r"R", "start", INK)
    current_head(f, (xt + xR) / 2, yt, "r")
    f.tex((xt + xR) / 2, yt - 26, r"I", "middle", CUR)
    current_head(f, (xt + xR) / 2, yb - 30, "l")
    return f.svg()


# --- the source as a graph ------------------------------------------------------------------------------------
def napa():
    """The terminal voltage against the current: a falling straight line from E on the U axis to I_k on the I axis,
    with a slope triangle Delta I, Delta U. Schematic: no numbers on the axes."""
    f = Fig("fy9tv-napa", 380, "Kaavakuva, ei lukuarvoja: pariston napajännite U virran I funktiona. Laskeva suora alkaa "
            "pystyakselilta lähdejännitteen E kohdalta ja leikkaa vaaka-akselin oikosulkuvirran I k kohdalla. Suoralle on "
            "piirretty kulmakertoimen kolmio, jonka vaakasivu on delta I ja pystysivu delta U; kulmakerroin on miinus R s. "
            "Suoran yläpäässä, pienillä virroilla, napajännite on lähes E.", size=24)
    ax = Axes(f, (80, 320), (470, 60), x=(0, 10), y=(0, 6), xticks=[], yticks=[], xlabel=r"I", ylabel=r"U", grid=False,
              origin_label=True)
    E, Ik = 5.0, 9.0
    line = lambda i: E - E / Ik * i
    ax.line([(0, E), (Ik, 0)], INK, 3)
    f.circle(ax.X(0), ax.Y(E), 6, COLD); f.tex(ax.X(0) - 12, ax.Y(E), r"E", "end", COLD)
    f.circle(ax.X(Ik), ax.Y(0), 6, HOT); f.tex(ax.X(Ik), ax.Y(0) + 26, r"I_\text{k}", "middle", HOT)
    a, b = 2.5, 6.0
    f.line(ax.X(a), ax.Y(line(a)), ax.X(b), ax.Y(line(a)), MUTED, 2, "6 5")
    f.line(ax.X(b), ax.Y(line(a)), ax.X(b), ax.Y(line(b)), MUTED, 2, "6 5")
    f.tex((ax.X(a) + ax.X(b)) / 2, ax.Y(line(a)) - 20, r"\Delta I", "middle", MUTED)
    f.tex(ax.X(b) + 12, (ax.Y(line(a)) + ax.Y(line(b))) / 2, r"\Delta U", "start", MUTED)
    f.tex(ax.X(5.6), ax.Y(4.6), r"\text{kulmakerroin } {-R_\text{s}}", "start", INK)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3), "mokki": mokki, "piiri": piiri, "napa": napa}
LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}        # the two- and three-column layouts of `kartta` (scripts/tunnistuskaavio.py): one figure in the catalog
REUSE = {"kartta": "reveals: the key laws of FY6 direct-current circuits, power and sources",
         "mokki": "reveals: 0,50 A + 4,0 A = 4,5 A from a 12 V battery to 6,0 W and 48 W in parallel",
         "piiri": "safe: the source model E and R_s in series with an external R, no numbers",
         "napa": "safe: the (I, U) line of a source with E, I_k and the slope -R_s, no numbers"}
