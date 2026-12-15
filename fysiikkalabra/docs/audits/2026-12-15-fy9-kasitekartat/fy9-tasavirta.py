"""Concept map of the unit fy9-tasavirta, Tasavirtapiirit ja sähköenergia (draft, work queue 95.0; correction round
of the teacher 2026-12-15). `python3 render.py fy9-tasavirta` draws and checks it."""
from kasitekartta import *
from yhteiset_sahko import *

ARIA = ("Käsitekartta: tasavirta (sähkövirta, johtimen resistanssi, jännite vastuksen yli, napajännite), virtapiiri "
        "(sarjaan ja rinnan kytketyt vastukset, Kirchhoffin lait) ja sähköteho (lampun ja vastuksen teho, sähköenergia).")

POIKKEAMAT = {
    r"I_1 = I_2 + I_3": "opettaja 2026-12-15: Kirchhoffin 1. laki kuvan haarautumispisteelle; jaksossa vain yleinen muoto",
    r"E - U_1 - U_2 = 0": "opettaja 2026-12-15: Kirchhoffin 2. laki kuvan silmukalle (ideaalinen lähde, kierto myötäpäivään); jaksossa E - R_s I - RI = 0",
    r"P = UI = RI^2 = \frac{U^2}{R}": "opettaja 2026-12-15: vastuksen tehon kolme muotoa yhtenä ketjuna; jakso johtaa muodot RI^2 ja U^2/R erikseen",
    r"W = QU": "MAFY: sähkökentän tekemä työ W = QU; jaksossa samat tekijät järjestyksessä W = UQ",
    r"W = P\Delta t": "jaksossa muodossa P = W/Δt; ratkaistu energian suhteen, jotta käyttöehto voidaan sanoa",
}


def p_virta(f):                      # positive charges move through a wire (the agreed direction of the current, as the box says); dQ passes the cross-section in dt
    f.rect(5, 21, 82, 22, GREY, INK, 1.6, 3)
    f.path("M40,21 A4.5,11 0 0 1 40,43 A4.5,11 0 0 1 40,21", "none", MUTED, 1.4, 'stroke-dasharray="3 2.5"')      # the cross-section
    for x, y in ((13, 28), (25, 36), (51, 28), (61, 36), (72, 29)): charge(f, x, y, 1, 3.8)      # every charge clear of the wire's edges
    brace(f, 45, 78, 18.5); t(f, 61.5, 7, r"\Delta Q")     # the charge that has passed the cross-section
    vel(f, 30, 50.5, 56, 50.5, INK); t(f, 60, 50.5, "I", INK, "start")


def p_resistanssi(f):                # a piece of wire: its length, the area of its end face, its material
    f.rect(8, 10, 62, 24, GREY, INK, 1.6, 2)
    f.path("M70,10 A6,12 0 0 1 70,34 A6,12 0 0 1 70,10 Z", "#cfd4da", INK, 1.6)
    dim_h(f, 8, 70, 43, r"\ell", 8); t(f, 39, 22, r"\rho")
    f.line(80.5, 14.5, 72, 21, INK, 0.9); f.circle(72, 21, 1.1, INK); t(f, 84, 10, "A")      # A is the end face


def p_jannite(f):                    # a resistor in a circuit: the voltage over it, the current through it from + to -
    wire(f, (10, 22), (28, 22)); res(f, 40, 22, L=24); wire(f, (52, 22), (70, 22), (70, 52), (10, 52), (10, 40)); wire(f, (10, 34), (10, 22))
    cell(f, 10, 37); t(f, 40, 10, "R")
    t(f, 24, 14, "+", INK, "middle", 12); t(f, 56, 14, "-", INK, "middle", 12)      # the current enters at the end of the higher potential
    dim_h(f, 28, 52, 34, "U", 9)
    vel(f, 78, 30, 78, 44, INK); t(f, 85, 37, "I")


def p_napa(f):                       # the (I, U) graph of a battery: a falling line from E, its slope is -R_s
    X0, YE, K = 22, 16, 0.45                           # the U axis, the intercept E and the slope of the drawn line (y grows downwards)
    y = lambda x: YE + K * (x - X0)
    axes(f, "I", "U", x0=X0); curve(f, [(X0, YE), (72, y(72))], INK, 2.2)
    t(f, X0 - 3, YE, "E", INK, "end")
    xa, xb = 46, 64                                    # the slope triangle under the line: both of its corners are on the line
    f.line(xa, y(xa), xa, y(xb), MUTED, 1.2, "3 2.5"); f.line(xa, y(xb), xb, y(xb), MUTED, 1.2, "3 2.5")
    t(f, xa - 3, (y(xa) + y(xb)) / 2 + 3.5, r"\Delta U", INK, "end", 12); t(f, (xa + xb) / 2, y(xb) + 7.5, r"\Delta I", INK, "middle", 12)


def p_sarja(f):                      # two resistors in series: one path, the same current
    wire(f, (10, 24), (18, 24)); res(f, 27, 24); wire(f, (36, 24), (46, 24)); res(f, 55, 24)
    wire(f, (64, 24), (68, 24), (68, 52), (10, 52), (10, 41)); wire(f, (10, 35), (10, 24)); cell(f, 10, 38)
    t(f, 27, 10, "R_1"); t(f, 55, 10, "R_2")
    vel(f, 76, 31, 76, 45, INK); t(f, 84, 38, "I")


def p_rinnan(f):                     # two resistors in parallel: two paths between the same two nodes, the same voltage
    wire(f, (10, 12), (68, 12)); wire(f, (10, 52), (68, 52))          # the upper and the lower node, each one unbroken wire
    wire(f, (10, 12), (10, 29)); wire(f, (10, 35), (10, 52)); cell(f, 10, 32)
    for x in (40, 68): wire(f, (x, 12), (x, 23)); wire(f, (x, 41), (x, 52)); res(f, x, 32, True)
    dot(f, 40, 12); dot(f, 40, 52)                                    # dots only where the wire branches
    t(f, 34, 32, "R_1", INK, "end"); t(f, 74, 32, "R_2", INK, "start")


def p_kirchhoff1(f):                 # a junction: I_1 comes in, I_2 and I_3 leave
    px, py = 38, 30
    wire(f, (6, py), (px, py)); dot(f, px, py)
    vel(f, 9, py - 7, 29, py - 7, INK); t(f, 19, 12, "I_1")
    for (ex, ey), lab in (((80, 10), "I_2"), ((80, 50), "I_3")):
        L = math.hypot(ex - px, ey - py); ux, uy = (ex - px) / L, (ey - py) / L; s = 1 if ey > py else -1
        nx, ny = -uy * s, ux * s                       # the side away from the other branch; the arrow runs 7 from its wire
        wire(f, (px, py), (px + 35 * ux, py + 35 * uy))                                       # the branch wire stops short of its label
        vel(f, px + 14 * ux + 7 * nx, py + 14 * uy + 7 * ny, px + 32 * ux + 7 * nx, py + 32 * uy + 7 * ny, INK)
        t(f, px + 46 * ux, py + 46 * uy, lab)          # the label at the far end of its own wire, on the wire's line
    dot(f, px, py)


def p_kirchhoff2(f):                 # a loop travelled once clockwise: up through the source (+E), then down over U_1 and U_2
    wire(f, (14, 20), (31, 20)); res(f, 40, 20); wire(f, (49, 20), (56, 20)); res(f, 65, 20)
    wire(f, (74, 20), (80, 20), (80, 52), (14, 52), (14, 39)); wire(f, (14, 33), (14, 20)); cell(f, 14, 36)
    t(f, 40, 9, "U_1"); t(f, 65, 9, "U_2"); t(f, 25, 37, "E", INK, "start"); t(f, 6.5, 25, "+", INK, "middle", 12)
    head(f, 27.5, 20, 0, INK, 1.6, 5.5); t(f, 22, 10, "I")                                    # the current leaves the + pole: clockwise, as the loop is travelled
    turn(f, 56, 37, 8.5, 225, -45, MUTED, 1.6)


def p_lamppu(f):                     # a lamp lit by a cell: the voltage over it and the current through it
    cx, cy, r = 40, 24, 9
    wire(f, (10, cy), (cx - r, cy)); wire(f, (cx + r, cy), (70, cy), (70, 54), (10, 54), (10, 42)); wire(f, (10, 36), (10, cy)); cell(f, 10, 39)
    f.circle(cx, cy, r, WHITE, INK, 1.6)
    for d in (-6.4, 6.4): f.line(cx - 6.4, cy + d, cx + 6.4, cy - d, INK, 1.5)
    for a in (40, 90, 140):
        ux, uy = unit(a); f.line(cx + 12.5 * ux, cy + 12.5 * uy, cx + 16.5 * ux, cy + 16.5 * uy, HEAT, 1.6, cap="round")
    dim_h(f, cx - r, cx + r, 39, "U", 8)
    vel(f, 78, 32, 78, 46, INK); t(f, 85, 39, "I")


def p_vastus(f): heating_resistor(f)


def p_energia(f): uq_area(f, "rect")


MAINS = [
    {"title": ["TASAVIRTA"], "branches": [
        {"label": [T("on koko ajan samaan"), T("suuntaan kulkeva")], "boxes": [
            {"k": "concept", "n": "sähkövirta", "f": r"I = \frac{\Delta Q}{\Delta t}",
             "c": [r"\Delta Q\text{ kulkee poikkipinnan (katkoviiva)}", r"\text{läpi ajassa }\Delta t\text{; nuoli }I\text{: sovittu virran suunta}"], "pic": p_virta}]},
        {"label": [T("on samalla jännitteellä sitä"), T("pienempi, mitä suurempi on")], "boxes": [
            {"k": "concept", "n": "johtimen resistanssi", "f": r"R = \rho\,\frac{\ell}{A}",
             "c": [r"\text{tasapaksu johdin; }\rho\text{ riippuu aineesta}", r"\rho\text{: taulukko Resistiivisyyksiä}"], "pic": p_resistanssi}]},
        {"label": [T("on vastuksessa sitä suurempi,"), T("mitä suurempi on")], "boxes": [
            {"k": "concept", "n": "jännite vastuksen yli", "f": r"U = RI",
             "c": [r"\text{ohminen vastus: }R\text{ vakio vakiolämpötilassa}", T("virran suuntaan potentiaali laskee")], "pic": p_jannite}]},
        {"label": [T("kulkee myös pariston sisällä,"), T("jolloin napojen välille jää")], "boxes": [
            {"k": "concept", "n": "napajännite", "f": r"U = E - R_\text{s}I",
             "c": [r"(I, U)\text{-kuvaaja: kulmakerroin }{-R_\text{s}}", r"\text{kuvaaja leikkaa }U\text{-akselin kohdassa }E"], "pic": p_napa}]},
    ]},
    {"title": ["VIRTAPIIRI"], "branches": [
        {"label": [T("ratkaistaan tunnistamalla"), T("ensin")], "boxes": [
            {"k": "concept", "n": "sarjaan kytketyt vastukset", "f": r"R_\text{kok} = \Sigma R",
             "c": [r"\text{yksi virtareitti: sama virta }I", T("lähteen jännite jakautuu vastuksille")], "pic": p_sarja},
            {"k": "concept", "n": "rinnan kytketyt vastukset", "f": r"\frac{1}{R_\text{kok}} = \Sigma\frac{1}{R}",
             "c": [T("sama jännite molempien vastusten yli"), T("virta jakautuu haaroihin")], "pic": p_rinnan}]},
        {"label": [T("haarautuu:"), T("haarautumispisteessä pätee")], "boxes": [
            {"k": "law", "n": "Kirchhoffin 1. laki", "f": [r"\Sigma I_\text{t} = \Sigma I_\text{l}", r"I_1 = I_2 + I_3"],
             "c": [T("koska varaus säilyy: ei kerry pisteeseen"), T("alempi yhtälö: kuvan haarautumispiste")], "pic": p_kirchhoff1}]},
        {"label": [T("koostuu suljetuista silmukoista,"), T("joista jokaisessa pätee")], "boxes": [
            {"k": "law", "n": "Kirchhoffin 2. laki", "f": [r"\Sigma \Delta V = 0", r"E - U_1 - U_2 = 0"],
             "c": [r"{+}E\text{: lähde }{-}{\to}{+}\text{; }{-}U\text{: vastus }I\text{:n suuntaan}", r"\text{alempi: kuva myötäpäivään, }R_\text{s} = 0"], "pic": p_kirchhoff2}]},
    ]},
    {"title": ["SÄHKÖTEHO"], "f": r"P = \frac{W}{\Delta t}", "branches": [
        {"label": [T("lasketaan komponentin"), T("jännitteestä ja virrasta:")], "boxes": [
            {"k": "concept", "n": "lampun sähköteho", "f": r"P = UI",
             "c": [T("pätee kaikille komponenteille")], "see": "fy9-energia", "pic": p_lamppu},
            {"k": "concept", "n": "vastuksen teho", "f": r"P = UI = RI^2 = \frac{U^2}{R}", "arrow": True,
             "c": [T("vastukselle, jolle Ohmin laki pätee"), r"U = \text{jännite juuri tämän vastuksen yli}"], "pic": p_vastus}]},
        {"label": [T("kertoo, kuinka nopeasti"), T("muuksi energiaksi muuttuu")], "boxes": [
            {"k": "concept", "n": "sähköenergia", "f": [r"W = P\Delta t", r"W = QU"],
             "c": [r"P\Delta t\text{: }P\text{ vakio; }QU\text{: }U\text{ vakio}", r"\text{ala }(Q, U)\text{-kuvaajassa: suorakulmio}"],
             "see": "fy9-sahkokentta", "pic": p_energia}]},
    ]},
]
