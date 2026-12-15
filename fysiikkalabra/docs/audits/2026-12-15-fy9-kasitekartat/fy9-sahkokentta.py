"""Concept map of the unit fy9-sahkokentta, Sähkökenttä ja kondensaattori (draft, work queue 95.0; correction round
of the teacher 2026-12-15). `python3 render.py fy9-sahkokentta` draws and checks it."""
from kasitekartta import *
from yhteiset_sahko import *

ARIA = ("Käsitekartta: sähkökenttä (varaus, sähkökentän voimakkuus ja voiman suunta, Coulombin voiman suuruus, jännite "
        "homogeenisessa sähkökentässä), jännite (sähkökentän potentiaali ja sähkökentän tekemä työ) ja kondensaattori "
        "(kapasitanssi, energia kuvaajan pinta-alana, läpilyöntijännite).")

POIKKEAMAT = {
    r"Q = \pm ne": "opettaja 2026-12-15: elektronin varaus on -e ja kuvan kappaleen Q = -4e; jaksossa Q = ne (suuruus)",
    r"E = \frac{F_E}{|Q|}": "opettaja 2026-12-15 (toinen tarkistus): suuruusyhtälössä varauksen itseisarvo, koska F_E on voiman suuruus (Q ≠ 0); jaksossa E = F_E/Q",
    r"F_E = k\,\frac{|Q_1 Q_2|}{r^2}": "opettaja 2026-12-15: voiman suuruudessa varausten tulon itseisarvo; jaksossa ja MAFY:ssa ilman itseisarvoa",
    r"W = QU_{AB}": "jaksossa W = QU, missä U = U_AB = V_A - V_B; indeksi yhdistää työn pääkäsitteen kaavaan ja kuvan pisteisiin",
}

PLATE = "#343a40"


def plates_h(f, x0, x1, ya, yb, th=4):
    """Two horizontal plates from x0 to x1: the inner surfaces are at ya (upper plate) and yb (lower plate)."""
    f.rect(x0, ya - th, x1 - x0, th, PLATE, INK, 1, 1); f.rect(x0, yb, x1 - x0, th, PLATE, INK, 1, 1)


def p_varaus(f):                     # a ball with four extra electrons, Q = -4e, next to one electron, -e
    f.circle(27, 23, 15, COLD_LIGHT, COLD, 1.7)
    for x, y in ((21, 18), (33, 18), (21, 28), (33, 28)): sign(f, x, y, False, 3)
    t(f, 27, 49, "Q = -4e")
    charge(f, 72, 23, -1, 6); t(f, 72, 49, "-e")


def p_kentta(f):                     # a field to the right: the force on a positive charge is along it, on a negative one against it
    for y in (8, 30, 52): vel(f, 5, y, 72 if y == 30 else 87, y, MUTED, 1.2)
    t(f, 80, 30, r"\overline{E}")
    charge(f, 22, 19, 1, 6); force(f, 28, 19, 48, 19); t(f, 51, 19, r"\overline{F}_E", FORCE, "start")
    charge(f, 66, 41, -1, 6); force(f, 60, 41, 40, 41); t(f, 37, 41, r"\overline{F}_E", FORCE, "end")      # the same size of charge: arrows of the same length


def p_coulomb(f):                    # two like charges push each other apart with forces of the same size; r is from centre to centre
    xa, xb, y, R, L = 36, 64, 36, 6.5, 15.5            # the charges' centres and radius, the length of both force arrows
    for x in (xa, xb): f.line(x, 18, x, y - R, MUTED, 1.1, "2.5 2")
    dim_h(f, xa, xb, 16, "r", -7.5)
    charge(f, xa, y, 1, R); charge(f, xb, y, 1, R)
    force(f, xa - R, y, xa - R - L, y); force(f, xb + R, y, xb + R + L, y)
    t(f, 16, 24, r"-\overline{F}_E", FORCE); t(f, 79, 24, r"\overline{F}_E", FORCE)          # a pair of opposite vectors, equally long
    t(f, xa, 51, "Q_1"); t(f, xb, 51, "Q_2")


def p_homogeeninen(f):               # two plates, the field from + to - in their middle region, and d measured along the field
    x0, x1, ya, yb = 8, 84, 18, 44                     # the plates' ends and their inner surfaces
    plates_h(f, x0, x1, ya, yb)
    for x in (16, 36, 56, 76): sign(f, x, 7.5); sign(f, x, 54, False)
    for x in (28, 39, 50): vel(f, x, ya + 4, x, yb - 4, INK, 1.5)                             # only in the middle region: there the field is homogeneous
    t(f, 18, (ya + yb) / 2, r"\overline{E}")
    xd = 65                                            # d: from surface to surface, parallel to the field arrows and beside them (teacher 2026-12-15)
    f.line(xd, ya + 1, xd, yb - 1, INK, 1.2); head(f, xd, ya + 0.6, 90, INK, 1.2, 4.5); head(f, xd, yb - 0.6, 270, INK, 1.2, 4.5)
    t(f, xd + 6, (ya + yb) / 2, "d", INK, "start")     # a thin two-headed measure: the plates are its end marks


def p_potentiaali(f):                # the potential falls along the field: A is higher than B, and the difference of the heights is U_AB
    x0, y0, xa, xb = 20, 60, 64, 92
    V = lambda x: 19 + (24 / 28) * (x - xa)            # the drawn line (y grows downwards): V_A at y = 19, V_B at y = 43
    vel(f, x0, y0, 117, y0, INK, 1.4); vel(f, x0, y0, x0, 4, INK, 1.4); t(f, 115, 52, "x", INK, "end", 12); t(f, x0 + 5, 7, "V", INK, "start", 12)
    for x, lab in ((xa, "V_A"), (xb, "V_B")):
        f.line(x0, V(x), x, V(x), MUTED, 1.2, "3 2.5"); t(f, x0 - 3, V(x), lab, INK, "end", 12)
    curve(f, [(56, V(56)), (102, V(102))], INK, 2)
    dim_v(f, 52, V(xa), V(xb), "U_{AB}", -1)
    for x, lab in ((xa, "A"), (xb, "B")): f.circle(x, V(x), 2.6, WHITE, INK, 1.5); t(f, x + 6, V(x) - 7, lab)


def p_tyo(f):                        # the field moves a positive charge from A to B: the force is towards the negative plate
    f.rect(10, 3, 4, 36, PLATE, INK, 1, 1); f.rect(78, 3, 4, 36, PLATE, INK, 1, 1)
    for y in (10, 21, 32): sign(f, 5, y, True, 2.3); sign(f, 87, y, False, 2.3)
    xa, xb, y = 28, 62, 19
    f.add(f'<circle cx="{xb}" cy="{y}" r="6" fill="none" stroke="{FORCE_LIGHT}" stroke-width="1.5" stroke-dasharray="2.5 2"/>')      # where the charge ends up
    sign(f, xb, y, True, 3, FORCE_LIGHT)
    charge(f, xa, y, 1, 6); force(f, xa + 6, y, xa + 25, y); t(f, 44, 9, r"\overline{F}_E", FORCE)
    t(f, xa, 31, "A"); t(f, xb, 31, "B")
    dim_h(f, xa, xb, 42.5, "U_{AB}", 7.8)      # the voltage between A and B, drawn clear of the plates


def p_kapasitanssi(f):               # plate area A, gap d, insulator between
    f.rect(18, 14, 52, 6, "#9aa5b1", INK, 1.5, 1); f.rect(18, 42, 52, 6, "#9aa5b1", INK, 1.5, 1)
    f.rect(18, 20, 52, 22, "#e7f0f9", None, 0)
    t(f, 46, 31, r"\varepsilon_\text{r}")
    dim_v(f, 77, 20, 42, "d")
    f.line(11, 27.5, 26, 18.2, INK, 0.9); f.circle(26, 18.2, 1.3, INK); t(f, 7, 30, "A")      # A: the pointer ends on the plate itself, at its face towards the other plate


def p_energia(f): uq_area(f, "tri")


def p_lapilyonti(f):                 # the field reaches the insulator's strength: a spark jumps across the gap d at the voltage U_max
    x0 = 26                          # the left end of the plates; the spark and E_max are placed from it, clear of the dimension d
    plates_h(f, x0, x0 + 40, 14, 46)
    wire(f, (x0, 12), (11, 12)); wire(f, (x0, 48), (11, 48))
    for y in (12, 48): f.circle(9, y, 2, WHITE, INK, 1.4)
    t(f, 2, 30, r"U_\text{max}", INK, "start")
    curve(f, [(x0 + dx, y) for dx, y in ((13, 14), (7, 23), (16, 28), (8, 37), (13, 46))], HOT, 2)
    t(f, x0 + 20, 23, r"E_\text{max}", INK, "start", 12)
    dim_v(f, 77, 14, 46, "d")


MAINS = [
    {"title": ["SÄHKÖKENTTÄ"], "branches": [
        {"label": [T("syntyy, kun kappaleella on")], "boxes": [
            {"k": "concept", "n": "varaus", "f": r"Q = \pm ne",
             "c": [r"n\text{ ylimääräistä elektronia: }Q = -ne", r"\text{elektronin varaus on }{-}e"], "pic": p_varaus}]},
        {"label": [T("kohdistaa varaukseen voiman,"), T("jonka suuruuden määrää")], "boxes": [
            {"k": "concept", "n": "sähkökentän voimakkuus", "f": [r"E = \frac{F_E}{|Q|}", r"\overline{F}_E = Q\overline{E}"],
             "c": [r"F_E = \text{voiman suuruus, }Q \neq 0", r"Q > 0\text{: kentän suuntaan; }Q < 0\text{: vastaan}"], "pic": p_kentta}]},
        {"label": [T("välittää varausten välisen voiman;"), T("pistevarauksille lasketaan")], "boxes": [
            {"k": "law", "n": "Coulombin voiman suuruus", "f": r"F_E = k\,\frac{|Q_1 Q_2|}{r^2}",
             "c": [r"r = \text{varausten keskipisteiden väli}", T("sama merkki: hylkivät; eri merkki: vetävät")], "pic": p_coulomb}]},
        {"label": [T("on levyjen keskialueella likimain"), T("homogeeninen; siitä saadaan")], "boxes": [
            {"k": "concept", "n": "jännite homogeenisessa sähkökentässä", "f": r"U = Ed",
             "c": [r"\text{kun }d\text{ mitataan kentän suuntaan}", r"\text{kenttä osoittaa }{+}\text{ levystä }{-}\text{ levyyn}"], "pic": p_homogeeninen}]},
    ]},
    {"title": ["JÄNNITE"], "f": r"U_{AB} = V_A - V_B", "branches": [
        {"label": [T("kertoo, kuinka paljon kahden"), T("pisteen välillä muuttuu")], "boxes": [
            {"k": "concept", "n": "sähkökentän potentiaali", "f": r"V = \frac{E_\text{p}}{Q}",
             "c": [T("nollakohta valitaan; kenttä osoittaa"), T("suuremmasta potentiaalista pienempään")],
             "pic": p_potentiaali, "frame": (120, 68)}]},
        {"label": [T("kertoo varausta kohti,"), T("kuinka suuri on")], "boxes": [
            {"k": "concept", "n": "sähkökentän tekemä työ", "f": r"W = QU_{AB}",
             "c": [r"\text{työ ei riipu reitistä }A\text{:sta }B\text{:hen}", T("vapaa varaus: liike-energia kasvaa työn verran")], "pic": p_tyo}]},
    ]},
    {"title": ["KONDENSAATTORI"], "f": r"Q = CU", "branches": [
        {"label": [T("varastoi samalla jännitteellä sitä"), T("enemmän varausta, mitä suurempi on")], "boxes": [
            {"k": "concept", "n": "levykondensaattorin kapasitanssi", "f": r"C = \varepsilon_0\varepsilon_\text{r}\,\frac{A}{d}",
             "c": [r"A = \text{levyjen päällekkäinen pinta-ala}", r"d\text{ on pieni levyn kokoon verrattuna}"], "pic": p_kapasitanssi}]},
        {"label": [T("varastoi kenttäänsä energiaa:"), T("kuvaajan pinta-alasta saadaan")], "boxes": [
            {"k": "concept", "n": "kondensaattorin energia", "f": [r"W = \frac{1}{2}QU", r"W = \frac{1}{2}CU^2"],
             "c": [r"(Q, U)\text{-kuvaajan alle jää kolmio:}", r"\text{ala on puolet tulosta }QU\text{, siksi kerroin }1/2"],
             "see": "fy9-mittaaminen", "pic": p_energia}]},
        {"label": [T("kestää jännitettä, kunnes"), T("saavutetaan")], "boxes": [
            {"k": "concept", "n": "läpilyöntijännite", "f": r"U_\text{max} = E_\text{max}d",
             "c": [r"\text{kenttä saavuttaa läpilyöntilujuuden }E_\text{max}\text{;}", T("taulukossa nimellä läpilyöntikestävyys")], "pic": p_lapilyonti}]},
    ]},
]
