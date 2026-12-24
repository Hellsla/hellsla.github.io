"""Figures of the FY9 unit fy9-magnetismi-valo (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures
fy9-magnetismi-valo` writes them into content/fi/units/fy9-magnetismi-valo/unit.md. The unit is Finnish, so the
decimal sign is a comma. Colours (FY7 brief): magnetic field #2b8a3e (x into the page), electric field #8a5f22,
current #7048e8; force red, velocity blue (CLAUDE.md); heat loss dark brown-red (orange is acceleration).

hero        the Why scene: an archipelago in cross-section, the mainland's transformer kiosk on the left, a sea
            cable along the seabed, the island's kiosk and two red cottages with lit windows on the right (no text,
            no people)
kartta      the recognition chart of the review (Mistä tunnistan, mitä lakia käytän?): task signs -> the law or method
siirto      the hook to scale: the same 40 kW through a 0,50 ohm cable at 230 V and at 20 kV, the share lost as heat
            drawn to scale (38 % and 0,005 %) with the currents
ympyra      a positive particle in a uniform field into the page: the circular path, the velocity tangent and the
            magnetic force towards the centre at four points (counterclockwise on the page)
rajakulma   the critical angle for "Johda itse": light from a lamp in the denser medium n_1 meets the surface at the
            critical angle, the refracted ray runs along the surface (alpha_2 = 90 degrees); a steeper-angled ray is
            totally reflected (no numbers)
"""
import math
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, SAND_DARK, HEAT, HEAT_LIGHT, HOT,
                    HOT_LIGHT, COLD, COLD_LIGHT, WATER, WATER_LIGHT, ICE, IRON, ALUMINIUM, METAL_EDGE, COPPER, GOOD,
                    GOOD_LIGHT, n, fi)
import herolib as H

figlib.set_language({}, ",")

FIELD, EFIELD, CURRENT, FORCE, VEL = GOOD, "#8a5f22", "#7048e8", HOT, COLD
LAMP = "#ffd43b"
LOSS = "#8f3b1b"        # power lost as heat: a dark brown-red, not the orange of acceleration

# the hook (computed here and in sovella/answers.py "inq-hook-*", quoted in unit.md and inquiry.json)
P_HOOK = 40e3          # W
R_HOOK = 0.50          # ohm, both conductors of the 1,0 km cable together
U_LOW, U_HIGH = 230.0, 20e3

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def hero():
    """An archipelago in cross-section at dusk: the mainland on the left with a lattice pylon line ending at a grey
    transformer kiosk; from it a dark sea cable runs down the rocky shore, along the sandy seabed under the water and
    up to the island on the right, where a second kiosk feeds a red cottage with a lit window, a birch and a spruce
    behind it. Far islands line the horizon; a few fish and stones on the seabed."""
    f = H.hero("fy9mv-hero", "Kuvitus: saaristomaisema poikkileikkauksena iltahämärässä. Vasemmalla mantereen rannalla "
               "voimajohdon pylväs ja harmaa muuntamo. Muuntamosta lähtee tumma merikaapeli, joka laskeutuu kalliorantaa "
               "pitkin meren pohjaan, kulkee hiekkapohjaa pitkin veden alla ja nousee oikealla saareen. Saaressa on toinen "
               "pieni muuntamo ja punainen mökki, jonka ikkunasta loistaa valo. Mökin takana koivu ja kuusi, "
               "taivaanrannassa kaukaisia saaria.")
    H.sky(f, "fy9mv", 360, "#a5c8e8", "#f6e3c8")
    H.sun(f, "fy9mv", 640, 300, 40, rays=False)
    # far islands on the horizon
    for x0, w, h in ((330, 160, 26), (520, 90, 18), (720, 150, 24)):
        f.path(f"M{x0},362 Q{x0 + w * 0.3},{362 - h} {x0 + w / 2},{362 - h} Q{x0 + w * 0.7},{362 - h} {x0 + w},362 Z", "#4c7a5a")
        H.forest(f, 362 - h * 0.7, h * 0.9, 14, "#3d6b4c", seed=x0, x0=x0 + w * 0.2, x1=x0 + w * 0.8, depth=int(h * 0.7))
    # the sea in cross-section
    surf = 362
    f.rect(0, surf, 1200, 238, H.grad(f, "fy9mv-sea", WATER_LIGHT, "#1d4f7f"), None, 0)
    for x in range(300, 900, 46):
        f.path(f"M{x},{surf + 8} q12,-6 24,0", "none", WHITE, 2, extra='stroke-opacity="0.7" stroke-linecap="round"')
    # the seabed
    bed = "M0,600 L0,540 Q200,548 300,560 Q600,580 900,558 Q1000,548 1200,540 V600 Z"
    f.path(bed, H.grad(f, "fy9mv-bed", SAND, "#b08a4a"), INK, 2.5)
    for k, (x, y, r) in enumerate(((420, 574, 9), (455, 578, 6), (760, 572, 11), (800, 575, 7))):
        f.add(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.5}" ry="{r}" fill="{IRON}" stroke="{INK}" stroke-width="2"/>')
    # the mainland: a rocky shore sloping into the sea
    land_l = "M0,330 L230,330 Q262,334 290,362 Q330,420 340,470 Q350,520 300,560 L0,560 Z"
    f.path(land_l, H.grad(f, "fy9mv-rockl", "#9aa3a8", "#6c757d"), INK, 3)
    f.path("M0,330 L230,330 Q246,331 256,338 L0,338 Z", "#5c9a5c", INK, 2)
    # the island
    land_r = "M1200,326 L960,326 Q930,330 905,362 Q868,420 862,470 Q856,520 900,558 L1200,558 Z"
    f.path(land_r, H.grad(f, "fy9mv-rockr", "#9aa3a8", "#6c757d"), INK, 3)
    f.path("M1200,326 L960,326 Q944,327 932,336 L1200,336 Z", "#5c9a5c", INK, 2)
    # the pylon line and the mainland kiosk
    arms = H.pylon(f, 60, 330, 170, 0.9)
    k_x, k_y = 150, 330
    f.rect(k_x, k_y - 70, 70, 70, ALUMINIUM, INK, 3, 3)
    f.path(f"M{k_x - 6},{k_y - 70} L{k_x + 35},{k_y - 88} L{k_x + 76},{k_y - 70} Z", IRON, INK, 3)
    f.rect(k_x + 12, k_y - 54, 22, 54, METAL_EDGE, INK, 2)
    for i in range(3): f.line(k_x + 42, k_y - 52 + 10 * i, k_x + 62, k_y - 52 + 10 * i, INK, 2)
    for a in arms[2:]: H.wire(f, a, (k_x + 35, k_y - 88), 14, INK, 2)
    # the island kiosk and the cottages
    q_x = 975
    f.rect(q_x, 326 - 52, 52, 52, ALUMINIUM, INK, 3, 3)
    f.path(f"M{q_x - 5},{326 - 52} L{q_x + 26},{326 - 66} L{q_x + 57},{326 - 52} Z", IRON, INK, 3)
    for i in range(3): f.line(q_x + 12, 326 - 40 + 9 * i, q_x + 40, 326 - 40 + 9 * i, INK, 2)
    H.spruce(f, 1150, 326, 130)
    H.birch(f, 1060, 326, 120)
    H.red_house(f, 1040, 326, 110, 70)
    # lit windows: the red_house windows painted warm
    for wx in (1070,):
        f.rect(wx, 326 - 70 * 0.72, 40, 70 * 0.4, LAMP, INK, 2)
        f.line(wx + 20, 326 - 70 * 0.72, wx + 20, 326 - 70 * 0.32, WHITE, 3)
    # the cable: underground from the kiosk, down the shore, along the seabed and up to the island kiosk
    cable = (f"M{k_x + 35},{k_y} L{k_x + 35},{k_y + 14} Q{k_x + 60},{k_y + 20} 250,350 Q305,400 318,470 Q330,535 380,552 "
             f"Q600,570 820,552 Q880,540 885,470 Q890,400 930,350 Q960,340 {q_x + 26},340 L{q_x + 26},326")
    f.path(cable, "none", INK, 9, extra='stroke-linecap="round" stroke-linejoin="round"')
    f.path(cable, "none", COPPER, 3, extra='stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="14 10"')
    # fish
    for x, y, s in ((520, 470, 1.0), (580, 500, 0.8), (690, 450, 0.9)):
        f.path(f"M{x},{y} q{18 * s},{-10 * s} {36 * s},0 q{-18 * s},{10 * s} {-36 * s},0 Z", "#8fb0c8", INK, 1.5)
        f.path(f"M{x + 36 * s},{y} l{10 * s},{-7 * s} v{14 * s} Z", "#8fb0c8", INK, 1.5)
    return f.svg()


# ---- the icons of the recognition chart (work queue 67.3; teacher 2026-12-06, B 300 and B 301): scripts/tunnistuskaavio.py ----
# An icon is drawn straight into 64 x 64 units with the kit of tunnistuskaavio.py: four colours (G outlines and letters,
# O the acting quantity, L the matter, Q the secondary), symbols only, and every coloured mark has its symbol beside it.
import tunnistuskaavio as K
from tunnistuskaavio import G, O, L, Q, it, iarr, iline, idots, idim, iaxes


def _mv_risti(f, pts):
    """The magnetic field into the page: crosses."""
    for x, y in pts: iline(f, f"M{x - 2.5},{y - 2.5} l5,5 M{x - 2.5},{y + 2.5} l5,-5", Q, 1.3)


def _mv_plus(f, x, y, r=6):
    f.circle(x, y, r, L, G, 1.5); iline(f, f"M{n(x - 3)},{n(y)} h6 M{n(x)},{n(y - 3)} v6", G, 1.5)


def _mv_hiukkanen(f):
    _mv_risti(f, [(5, 8), (5, 27), (5, 62), (36, 27), (36, 62), (60, 27), (60, 62)])
    _mv_plus(f, 18, 46); iarr(f, 25, 46, 43, 46, Q); it(f, 52, 46, r"\overline{v}", "middle", 12, 14)
    iarr(f, 18, 39, 18, 14); it(f, 24, 7, r"\overline{F}_\text{M}", "middle", 12, 22)
    it(f, 56, 9, r"\overline{B}", "middle", 12, 14)


def _mv_johdin(f):
    _mv_risti(f, [(5, 7), (5, 24), (17, 58), (33, 58), (49, 58), (60, 24), (18, 24)])
    f.rect(2, 38, 60, 9, L, G, 1.5, 1.5)
    iarr(f, 10, 42.5, 40, 42.5); it(f, 52, 31, r"I", "middle", 12, 8)
    iarr(f, 30, 38, 30, 13); it(f, 32, 6, r"\overline{F}_\text{M}", "middle", 12, 22)
    it(f, 55, 9, r"\overline{B}", "middle", 12, 14)


def _mv_ympyra(f):
    _mv_risti(f, [(4, 5), (60, 5), (4, 60), (60, 24)])
    cx, cy, r = 30, 29, 21
    f.circle(cx, cy, r, "none", G, 1.2)
    _mv_plus(f, cx, cy + r, 5)
    iarr(f, cx + 6, cy + r, cx + 23, cy + r, Q); it(f, 55, 58, r"\overline{v}", "middle", 12, 14)
    iarr(f, cx, cy + r - 6, cx, cy + 3, O); it(f, 41, 36, r"\overline{F}_\text{M}", "middle", 12, 20)
    iline(f, f"M{cx},{cy} L{cx + r * 0.72:.1f},{cy - r * 0.72:.1f}", Q, 1.2, "3 2.5"); f.circle(cx, cy, 1.8, G, None)
    it(f, 34, 17, r"r", "middle", 12, 8)


def _mv_induktio(f):
    f.rect(2, 24, 14, 16, L, G, 1.5, 1); f.rect(16, 24, 14, 16, Q, G, 1.5, 1)
    f.rect(4, 26, 10, 12, "#ffffff", None, 0, 2); f.rect(18, 26, 10, 12, "#ffffff", None, 0, 2)
    it(f, 9, 32, r"N", "middle", 12, 13); it(f, 23, 32, r"S", "middle", 12, 9)
    iarr(f, 8, 16, 28, 16); it(f, 18, 6, r"\overline{v}", "middle", 12, 14)
    for x in (38, 45, 52): iline(f, f"M{x},18 q9,14 0,28", G, 1.8)
    iline(f, "M38,46 V55 M52,46 V55", G, 1.5)
    it(f, 46, 9, r"\Phi", "middle", 12, 11); it(f, 45, 59, r"e", "middle", 12, 8)


def _mv_muuntaja(f):
    iline(f, "M18,10 H46 V46 H18 Z", Q, 6)
    for y in (17, 25, 33): iline(f, f"M13,{y} L23,{y + 4}", G, 1.8); iline(f, f"M41,{y + 4} L51,{y}", G, 1.8)
    it(f, 6, 27, r"N_1", "middle", 12, 16); it(f, 58, 27, r"N_2", "middle", 12, 16)
    it(f, 10, 58, r"U_1", "middle", 12, 16); it(f, 54, 58, r"U_2", "middle", 12, 16)


def _mv_generaattori(f):
    """The coil turns about the dashed axis in its own plane, across the field, so the flux through it changes."""
    _mv_risti(f, [(6, 7), (24, 7), (6, 58), (24, 58), (42, 58), (60, 58), (60, 7)])
    f.rect(8, 16, 34, 34, L, G, 2.5, 2)
    iline(f, "M1,33 H63", Q, 1.2, "3 2.5")
    it(f, 25, 24, r"A", "middle", 12, 10)
    iline(f, "M56.8,41.7 A5.5,10 0 1 1 59.4,31.3", O, 2); iline(f, "M62.7,28.0 L59.4,31.3 L57.0,27.3", O, 2)
    it(f, 57, 17, r"\omega", "middle", 12, 11); it(f, 42, 8, r"\overline{B}", "middle", 12, 14)


def _mv_rajapinta(f, y=32):
    f.rect(1, y, 62, 62 - y, L); iline(f, f"M1,{y} H63", G, 1.8); iline(f, "M32,6 V60", Q, 1.2, "3 2.5")


def _mv_taittuminen(f):
    _mv_rajapinta(f)
    a, b = math.radians(45), math.radians(32)
    iarr(f, 32 - 34 * math.sin(a), 32 - 34 * math.cos(a), 32, 32)
    iarr(f, 32, 32, 32 + 29 * math.sin(b), 32 + 29 * math.cos(b))
    it(f, 25, 13, r"\alpha", "middle", 12, 10); it(f, 39, 55, r"\beta", "middle", 12, 10)
    it(f, 55, 12, r"n_1", "middle", 12, 16); it(f, 55, 53, r"n_2", "middle", 12, 16)


def _mv_kokonaisheijastus(f):
    _mv_rajapinta(f)
    a = math.radians(48)
    iarr(f, 32 - 36 * math.sin(a), 32 + 36 * math.cos(a), 32, 32)
    iarr(f, 32, 32, 32 + 36 * math.sin(a), 32 + 36 * math.cos(a))
    iline(f, f"M32,45 A13,13 0 0 1 {32 - 13 * math.sin(a):.1f},{32 + 13 * math.cos(a):.1f}", G, 1.2)
    it(f, 23, 55, r"\alpha_\text{r}", "middle", 12, 16)
    it(f, 55, 12, r"n_2", "middle", 12, 16); it(f, 8, 41, r"n_1", "middle", 12, 16)


def _mv_hila(f):
    iline(f, "M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60", G, 3.5)
    iarr(f, 1, 40, 20, 40)
    iarr(f, 28, 40, 62, 40); iarr(f, 28, 40, 58, 18)
    iline(f, "M46,40 A18,18 0 0 0 42.6,29.4", G, 1.2); it(f, 53, 32, r"\alpha", "middle", 12, 10)
    iline(f, "M16,19 V32 M13,19 h6 M13,32 h6", G, 1.2); it(f, 8, 25, r"d", "middle", 12, 9)


def kartta(cols=1):
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    row per sign in the task's own words (YO language): its icon, the sign, the choice it leads to and, as the result in
    a pill, the law or method (no list of formulas). A row is (sign, choice, law, pill width, icon). The compact layout
    (work queue 67.3, B 300 and B 301): rows without frames in three layouts from the same rows, one column for a phone
    and print (`kartta`), two for a tablet (`kartta-2`) and three from 1024 px (`kartta-3`); site.css shows one of them."""
    rows = [
        (r"\text{hiukkanen liikkuu kentässä}", r"\to\ \text{voima}", r"F_\text{M} = QvB_\perp", 130, _mv_hiukkanen),
        (r"\text{virtajohdin kentässä}", r"\to\ \text{voima}", r"F_\text{M} = I\ell B_\perp", 130, _mv_johdin),
        (r"\text{hiukkanen kiertää ympyrää}", r"\to\ \text{keskeisvoima}", r"r = mv/(QB)", 130, _mv_ympyra),
        (r"\text{magneettivuo muuttuu}", r"\to\ \text{induktio}", r"e = -N\Delta\Phi/\Delta t", 170, _mv_induktio),
        (r"\text{muuntaja}", r"\to\ \text{kierrokset ja jännite}", r"N_1/N_2 = U_1/U_2", 150, _mv_muuntaja),
        (r"\text{generaattori pyörii}", r"\to\ \text{huippujännite}", r"u_0 = NAB\,2\pi f", 150, _mv_generaattori),
        (r"\text{valo kulkee aineesta toiseen}", r"\to\ \text{taittuminen}", r"\text{Snellin laki}", 130, _mv_taittuminen),
        (r"\text{valo ei pääse ulos aineesta}", r"\to\ \text{kokonaisheijastus}", r"\sin\alpha_\text{r} = n_2/n_1", 170, _mv_kokonaisheijastus),
        (r"\text{valo osuu hilaan}", r"\to\ \text{interferenssi}", r"d\sin\alpha = n\lambda", 150, _mv_hila),
    ]
    return K.rivit("fy9mv-kartta", ARIA_KARTTA, r"\textbf{mistä tunnistan lain?}", r"\text{kuva ja suunnat ensin, sitten tunnusmerkki}", rows, cols, mid=True)


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Tee ensin kuva ja merkitse suunnat, ja katso sitten, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. '
               'Hiukkanen liikkuu kentässä: magneettinen voima on varaus kertaa nopeus kertaa kohtisuora magneettivuon tiheys. Kuvassa positiivinen hiukkanen liikkuu nopeudella v kentässä B ja voima F M on kohtisuorassa nopeutta vastaan. '
               'Virtajohdin kentässä: voima on virta kertaa johtimen pituus kertaa kohtisuora magneettivuon tiheys. Kuvassa johtimessa kulkee virta I kentässä B ja voima F M on kohtisuorassa johdinta vastaan. '
               'Hiukkanen kiertää ympyrää: magneettinen voima on keskeisvoima, ja säde on massa kertaa nopeus jaettuna varauksen ja magneettivuon tiheyden tulolla. Kuvassa hiukkanen kiertää kentässä ympyrärataa, nopeus v on tangentin suuntainen ja voima F M osoittaa keskipisteeseen. '
               'Magneettivuo muuttuu: käämiin indusoituva jännite on miinus kierrosluku kertaa vuon muutos jaettuna ajalla. Kuvassa magneetti liikkuu nopeudella v kohti käämiä ja käämin läpi menevä vuo Φ muuttuu, jolloin indusoituu jännite e. '
               'Muuntaja: kierroslukujen suhde on jännitteiden suhde. Kuvassa on rautasydän ja sen ympärillä kaksi käämiä, kierrosluvut N yksi ja N kaksi ja jännitteet U yksi ja U kaksi. '
               'Generaattori pyörii: indusoituvan jännitteen huippuarvo on kierrosluku kertaa pinta-ala kertaa magneettivuon tiheys kertaa kaksi pii kertaa taajuus. Kuvassa suorakulmainen kela, pinta-ala A, pyörii magneettikentässä B kulmanopeudella omega kelan tasossa olevan, kenttää B vastaan kohtisuoran akselin ympäri. '
               'Valo kulkee aineesta toiseen: taittumisessa käytetään Snellin lakia. Kuvassa valo tulee aineesta n yksi aineeseen n kaksi tulokulmalla alfa ja taittuu kulmaan beeta pinnan normaaliin nähden. '
               'Valo ei pääse ulos aineesta: kokonaisheijastuksen rajakulman sini on taitekertoimien suhde. Kuvassa valo osuu aineesta n yksi rajapintaan rajakulmalla alfa r ja heijastuu takaisin. '
               'Valo osuu hilaan: hilayhtälö on rakovälin ja kulman sinin tulo yhtä suuri kuin kertaluku kertaa aallonpituus. Kuvassa valo osuu hilaan, jonka rakoväli on d, ja taipuu suuntaan, jonka kulma on alfa.')


def siirto():
    """The hook to scale: one bar of 40 kW per transmission voltage. The brown-red part is what the cable turns into
    internal energy (R I^2), drawn to scale: 37,8 % at 230 V, 0,005 % at 20 kV (a hair line, labelled). The current
    in each case is written in the current's violet."""
    f = Fig("fy9mv-siirto", 360, "Kaavakuva mittakaavassa: sama 40 kilowatin teho siirretään kaapelilla, jonka resistanssi "
            "on 0,50 ohmia. Ylempi palkki: jännitteellä 230 volttia virta on 174 ampeeria, ja palkin ruskeanpunainen osa, "
            "kaapelin sisäenergiaksi muuttuva teho 15 kilowattia, on 38 prosenttia koko palkista. Alempi palkki: "
            "jännitteellä 20 kilovolttia virta on 2,0 ampeeria, ja sisäenergiaksi muuttuu vain 2,0 wattia, 0,005 prosenttia, "
            "mikä on palkissa ohuempi kuin viiva.", size=24)
    x0, W, hbar = 24, 552, 46
    f.tex(300, 22, r"P = 40\,\text{kW},\ R = 0{,}50\,\Omega", "middle", INK)
    rows = []
    for U in (U_LOW, U_HIGH):
        I = P_HOOK / U
        rows.append((U, I, R_HOOK * I ** 2))
    for k, (U, I, Ph) in enumerate(rows):
        y = 74 + k * 140
        f.tex(x0, y, (r"U = 230\,\text{V}" if k == 0 else r"U = 20\,\text{kV}"), "start", INK)
        f.tex(x0 + W, y, (r"I \approx 174\,\text{A}" if k == 0 else r"I = 2{,}0\,\text{A}"), "end", CURRENT)
        yb = y + 26
        share = Ph / P_HOOK
        wl = max(W * share, 2)
        f.rect(x0, yb, W, hbar, GLASS, INK, 2.5, 4)
        f.rect(x0 + W - wl, yb, wl, hbar, LOSS, None, 0)
        f.rect(x0, yb, W, hbar, "none", INK, 2.5, 4)
        if k == 0:
            f.tex(x0 + 12, yb + hbar / 2, r"\text{perille } 25\,\text{kW}", "start", INK, size=24)
            f.tex(x0 + W - 12, yb + hbar / 2, r"15\,\text{kW}", "end", WHITE, size=24)
            f.tex(x0 + W, yb + hbar + 24, r"\text{häviö } 38\,\%", "end", LOSS, size=24)
        else:
            f.tex(x0 + 12, yb + hbar / 2, r"\text{perille lähes } 40\,\text{kW}", "start", INK, size=24)
            f.tex(x0 + W, yb + hbar + 24, r"\text{häviö } 2{,}0\,\text{W} = 0{,}005\,\%", "end", LOSS, size=24)
    return f.svg()


def _cross(f, x, y, a=7):
    f.line(x - a, y - a, x + a, y + a, FIELD, 2.4)
    f.line(x - a, y + a, x + a, y - a, FIELD, 2.4)


def ympyra():
    """A positive particle in a uniform magnetic field into the page (green crosses). The dashed circle is its path,
    counterclockwise on the page. At the bottom, right, top and left points the velocity (blue) is tangent and the
    magnetic force (red) points to the centre; one of each is labelled, and the radius r is marked."""
    f = Fig("fy9mv-ympyra", 420, "Kaavakuva: positiivinen hiukkanen homogeenisessa magneettikentässä, joka osoittaa "
            "paperiin sisään (vihreät ristit). Hiukkasen rata on katkoviivalla piirretty ympyrä, jota se kiertää "
            "vastapäivään. Neljässä radan kohdassa sininen nopeusnuoli on radan suuntainen ja punainen magneettisen "
            "voiman nuoli osoittaa ympyrän keskipisteeseen, kohtisuoraan nopeutta vastaan. Säde r on merkitty "
            "keskipisteestä rataan.", size=24)
    cx, cy, R = 250, 214, 140
    for i in range(8):
        for j in range(6):
            x, y = 40 + 62 * i, 34 + 72 * j
            if abs(math.hypot(x - cx, y - cy) - R) < 34 or math.hypot(x - cx, y - cy) < 26: continue
            if x > 470: continue
            _cross(f, x, y)
    f.circle(cx, cy, R, "none", INK, 2.5)
    f.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GLASS}" stroke-width="2.5" stroke-dasharray="10 8"/>')
    f.circle(cx, cy, 5, INK)
    f.line(cx, cy, cx + R * math.cos(math.radians(-40)), cy + R * math.sin(math.radians(-40)), INK, 2, "6 5")
    f.tex(cx + 62, cy - 30, r"r", "middle", INK)
    # four points: (angle on the page, velocity direction) for counterclockwise motion on the page
    for deg in (90, 0, 270, 180):        # bottom, right, top, left (SVG angle: y down)
        a = math.radians(deg)
        px, py = cx + R * math.cos(a), cy + R * math.sin(a)
        tx, ty = math.sin(a), -math.cos(a)          # tangent for counterclockwise on screen
        f.arrow(px, py, px + 78 * tx, py + 78 * ty, VEL, 4, 15)
        f.arrow(px, py, px - 62 * math.cos(a), py - 62 * math.sin(a), FORCE, 4, 15)
        f.circle(px, py, 12, HOT_LIGHT, INK, 2)
        f.tex(px, py, r"+", "middle", INK, size=20)
    bx, by = cx, cy + R
    f.tex(bx + 84, by + 4, r"\overline{v}", "start", VEL)
    f.tex(bx + 14, by - 40, r"\overline{F}_\text{M}", "start", FORCE)
    f.tex(590, 402, r"\overline{B}\ \text{paperiin}", "end", FIELD, bg=True)
    return f.svg()


# --- light rays (as in lessons/FY7/fy7-12/figures.py: rays #e64980, normals dashed grey, water gradient) ---------
RAY = "#e64980"


def _ray(f, pts, w=3, opacity=1.0, arrow_at=None):
    """A light ray along the points; a small filled arrowhead in the middle of segment arrow_at shows its direction."""
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts)
    op = f' stroke-opacity="{opacity:g}"' if opacity < 1 else ""
    f.add(f'<path d="{d}" fill="none" stroke="{RAY}" stroke-width="{w:g}" stroke-linejoin="round" stroke-linecap="round"{op}/>')
    if arrow_at is not None:
        (x1, y1), (x2, y2) = pts[arrow_at], pts[arrow_at + 1]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2 + ux * 6, (y1 + y2) / 2 + uy * 6
        h, hw = 13, 6
        fo = f' fill-opacity="{opacity:g}"' if opacity < 1 else ""
        f.add(f'<path d="M{n(mx)},{n(my)} L{n(mx - ux * h - uy * hw)},{n(my - uy * h + ux * hw)} '
              f'L{n(mx - ux * h + uy * hw)},{n(my - uy * h - ux * hw)} Z" fill="{RAY}"{fo}/>')


def _arc(f, cx, cy, r, a1, a2, color=INK, w=1.5):
    """An angle arc around (cx, cy) from direction a1 to a2 (degrees, 0 = right, 90 = down, SVG y down)."""
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 1 if a2 > a1 else 0
    f.path(f"M{n(p1[0])},{n(p1[1])} A{r},{r} 0 {large},{sweep} {n(p2[0])},{n(p2[1])}", stroke=color, w=w)


def rajakulma():
    """The critical angle, no numbers: a lamp at the bottom of the denser medium n_1 (water, below) sends two rays to
    the surface. The first meets it at the critical angle alpha_r from the dashed normal; its refracted ray runs along
    the surface into the medium n_2, alpha_2 = 90 degrees, and a weak part reflects. The second, at a larger angle,
    is totally reflected back into n_1. Drawn with n_1 = 1,33 for the geometry."""
    f = Fig("fy9mv-rajakulma", 330, "Kaavakuva, ei lukuarvoja. Alhaalla on aine, jonka taitekerroin n 1 on suurempi, ja ylhäällä "
            "aine, jonka taitekerroin n 2 on pienempi. Pohjalla oleva lamppu lähettää kaksi valonsädettä rajapintaan. "
            "Osumakohtiin on piirretty pinnan normaali katkoviivana. Vasemman säteen tulokulma on rajakulma alfa r: "
            "taittunut säde kulkee pitkin rajapintaa, eli taitekulma alfa 2 on 90 astetta, ja heikko osa heijastuu "
            "takaisin. Oikean säteen tulokulma on rajakulmaa suurempi: valo ei taitu ylempään aineeseen, vaan koko säde "
            "heijastuu takaisin, eli tapahtuu kokonaisheijastuminen.", size=24)
    ys, lx, ly = 150, 110, 300
    f.rect(12, ys, 576, 318 - ys, H.grad(f, "fy9mv-rk-water", WATER_LIGHT, WATER))
    f.line(12, ys, 588, ys, INK, 2)
    crit = math.degrees(math.asin(1 / 1.33))
    hits = [(lx + (ly - 10 - ys) * math.tan(math.radians(d)), d) for d in (crit, 66.0)]
    for hx, d in hits:
        f.line(hx, 56, hx, 236, MUTED, 1.5, "6 5")
        _ray(f, [(lx, ly - 10), (hx, ys)], arrow_at=0)
    (h1, d1), (h2, d2) = hits
    # 1: at the critical angle the refracted ray runs along the surface; a weak part reflects
    _ray(f, [(h1, ys - 3), (h1 + 125, ys - 3)], arrow_at=0)
    _ray(f, [(h1, ys), (h1 + 60 * math.sin(math.radians(d1)), ys + 60 * math.cos(math.radians(d1)))], w=2.5, opacity=0.6)
    _arc(f, h1, ys, 40, 90 + d1, 90)
    a = math.radians(90 + d1 / 2)
    f.tex(h1 + 66 * math.cos(a), ys + 66 * math.sin(a), r"\alpha_\text{r}", "middle")
    _arc(f, h1, ys, 34, 270, 360)
    f.tex(h1 + 40, ys - 54, r"\alpha_2 = 90^\circ", "start")
    # 2: total internal reflection
    L2 = (584 - h2) / math.sin(math.radians(d2))
    _ray(f, [(h2, ys), (h2 + L2 * math.sin(math.radians(d2)), ys + L2 * math.cos(math.radians(d2)))], arrow_at=0)
    _arc(f, h2, ys, 34, 90 + d2, 90)
    f.tex(h2 - 58, ys + 70, r"\alpha_1 > \alpha_\text{r}", "middle")   # beside its arc, in the denser medium
    # the lamp
    f.rect(lx - 16, ly - 12, 32, 18, IRON, INK, 2, 3)
    f.circle(lx, ly - 14, 11, HEAT_LIGHT, INK, 2)
    f.tex(24, 100, r"n_2", "start")
    f.tex(24, 186, r"n_1", "start")
    f.tex(584, 290, r"\text{kokonaisheijastuminen}", "end", WHITE)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3), "siirto": siirto, "ympyra": ympyra, "rajakulma": rajakulma}
LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}        # the two- and three-column layouts of `kartta` (scripts/tunnistuskaavio.py): one figure in the catalog
REUSE = {"kartta": "reveals: the key laws of FY7 magnetism, induction and light",
         "siirto": "reveals: 40 kW through 0,50 ohm loses 38 % at 230 V and 0,005 % at 20 kV",
         "ympyra": "reveals: the magnetic force on a positive charge points to the centre, counterclockwise in B into the page",
         "rajakulma": "safe: the critical angle with the refracted ray along the surface and a totally reflected ray, no numbers"}
