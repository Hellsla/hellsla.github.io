"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-2` writes them into lesson.md.
People are drawn in the detailed style of lessons/FY10/people.py (B 1106). Job advertisement,
web pages and posters are invented. The occupation cards show only who the person is, never how chemistry is used."""
from figlib import (Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, PAPER, n)
import herolib as H
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "FY10"))
import people as P  # noqa: E402

# Work clothes of this lesson, added to the family's colours.
P.SHIRT["white"] = ("#eef2f7", "#d5dde7")
GLOVE = ("#5aa7e0", "#3f8cc6")


def put(f, x, floor, h, inner, flip=False):
    """Shapes drawn in a person's own frame (500 units high, feet on y = 0), placed like the person."""
    f.add(P._place(x, floor, h, inner, flip))


def shape(d, fill, h, k=1.0, stroke=INK):
    return P._p(d, fill, P._sw(h) * k, stroke)


def stroke(d, w, color=INK):
    return P._line(d, w, color)


def grip(arm, h, skin):
    """The hand again, over the tool it holds."""
    _, _, (wx, wy), ang = arm
    return P._hand(wx, wy, ang, skin, P._sw(h))


def apron(h, fill):
    return shape("M4,-345 L36,-340 Q34,-290 38,-245 L46,-130 L-4,-130 L-2,-245 Z", fill, h) + stroke("M-30,-250 L4,-248", P._sw(h) * 1.4)


def chef_hat(h, cx=6):
    return shape(f"M{cx - 30},-482 L{cx - 33},-508 Q{cx - 60},-525 {cx - 36},-548 Q{cx - 24},-572 {cx},-556 Q{cx + 24},-575 {cx + 38},-550 "
                 f"Q{cx + 62},-528 {cx + 34},-508 L{cx + 30},-482 Z", "#ffffff", h)


def baker(f, x, floor, h):
    lk = P.look("light", "auburn", "bob", "white", "dark")
    arms = [((-52, -370), (-82, -300), (-46, -278), 10), ((52, -370), (82, -300), (46, -278), 170)]
    f.add(P.front(x, floor, h, lk, arms=arms))
    g = shape("M-32,-355 L32,-355 L44,-150 L-44,-150 Z", "#f1dfb5", h) + chef_hat(h, 0)
    g += "".join(shape(f"M{dx - 34},-288 Q{dx - 30},-326 {dx},-326 Q{dx + 30},-326 {dx + 34},-288 Z", SAND, h) for dx in (-38, 36))
    g += shape("M-100,-290 H100 V-270 H-100 Z", ALUMINIUM, h)
    put(f, x, floor, h, g + grip(arms[0], h, P.SKIN["light"]) + grip(arms[1], h, P.SKIN["light"]))


def path(f, d, fill="none", stroke=INK, w=2.5, round_cap=True):
    f.path(d, fill, stroke, w, 'stroke-linecap="round"' if round_cap else "")


def sheet(f, x, y, w, h):
    """A sheet of paper on the page: beige, a folded corner."""
    path(f, f"M{x},{y} H{x + w - 24} L{x + w},{y + 24} V{y + h} H{x} Z", PAPER, INK, 2.5)
    path(f, f"M{x + w - 24},{y} V{y + 24} H{x + w}", "none", INK, 2)


def phone(f, x, y, w=60, h=110, battery=True):
    f.rect(x, y, w, h, IRON, INK, 3, 10)
    f.rect(x + 6, y + 12, w - 12, h - 28, GLASS, INK, 1.5, 3)
    f.circle(x + w / 2, y + h - 8, 4, ALUMINIUM)
    if battery:
        bx, by = x + w / 2 - 12, y + h / 2 - 25
        f.rect(bx + 7, by - 5, 10, 6, INK)
        f.rect(bx, by, 24, 40, GOOD_LIGHT, INK, 2, 3)
        f.rect(bx + 4, by + 20, 16, 16, GOOD)


def factory(f, x, y, s=1.0, wall=SAND_LIGHT):
    """A works with a saw-tooth roof and two chimneys; (x, y) its bottom left corner."""
    for cx in (x + 110 * s, x + 135 * s):
        f.rect(cx, y - 120 * s, 16 * s, 70 * s, IRON, INK, 2)
    path(f, f"M{x},{y} V{y - 55 * s} L{x + 40 * s},{y - 85 * s} V{y - 55 * s} L{x + 80 * s},{y - 85 * s} V{y - 55 * s} H{x + 160 * s} V{y} Z", wall, INK, 2.5)
    for k in range(3):
        f.rect(x + (16 + 46 * k) * s, y - 40 * s, 24 * s, 20 * s, COLD_LIGHT, INK, 1.5)


def tank(f, x, y, w, h, fill=ALUMINIUM):
    path(f, f"M{x},{y + 8} Q{x + w / 2},{y - 12} {x + w},{y + 8} V{y + h} H{x} Z", fill, INK, 2.5)
    f.line(x, y + h * 0.45, x + w, y + h * 0.45, METAL_EDGE, 2)


def mine(f, x, y, s=1.0):
    path(f, f"M{x},{y} Q{x + 40 * s},{y - 110 * s} {x + 90 * s},{y - 80 * s} Q{x + 130 * s},{y - 95 * s} {x + 160 * s},{y} Z", SAND_DARK, INK, 2.5)
    path(f, f"M{x + 55 * s},{y} V{y - 30 * s} Q{x + 80 * s},{y - 62 * s} {x + 105 * s},{y - 30 * s} V{y} Z", INK, INK, 2)
    path(f, f"M{x + 108 * s},{y - 28 * s} H{x + 152 * s} L{x + 144 * s},{y - 10 * s} H{x + 116 * s} Z", IRON, INK, 2)
    for cx in (x + 120 * s, x + 140 * s):
        f.circle(cx, y - 6 * s, 6 * s, INK)
    for dx in (116, 128, 140):
        f.circle(x + dx * s, y - 32 * s, 7 * s, GRAIN, INK, 1.5)


def bin_box(f, x, y, s=1.0):
    """A collection box with two circling arrows; (x, y) bottom left."""
    path(f, f"M{x},{y} L{x - 6 * s},{y - 86 * s} H{x + 96 * s} L{x + 90 * s},{y} Z", GOOD_LIGHT, INK, 2.5)
    f.rect(x - 12 * s, y - 100 * s, 114 * s, 14 * s, GOOD, INK, 2.5, 4)
    cx, cy, r = x + 45 * s, y - 44 * s, 20 * s
    path(f, f"M{n(cx - r)},{n(cy)} A{n(r)},{n(r)} 0 0 1 {n(cx + r * 0.7)},{n(cy - r * 0.7)}", "none", GOOD, 6 * s)
    path(f, f"M{n(cx + r)},{n(cy)} A{n(r)},{n(r)} 0 0 1 {n(cx - r * 0.7)},{n(cy + r * 0.7)}", "none", GOOD, 6 * s)
    path(f, f"M{n(cx + r * 1.2)},{n(cy - r * 0.95)} L{n(cx + r * 0.85)},{n(cy - r * 0.15)} L{n(cx + r * 0.25)},{n(cy - r * 0.9)} Z", GOOD, GOOD, 2)
    path(f, f"M{n(cx - r * 1.2)},{n(cy + r * 0.95)} L{n(cx - r * 0.85)},{n(cy + r * 0.15)} L{n(cx - r * 0.25)},{n(cy + r * 0.9)} Z", GOOD, GOOD, 2)


def glass_of_water(f, x, y, w, h):
    path(f, f"M{x},{y} L{x + w * 0.1},{y + h} H{x + w * 0.9} L{x + w},{y} Z", GLASS, "none", 0)
    path(f, f"M{x + w * 0.03},{y + h * 0.28} L{x + w * 0.1},{y + h} H{x + w * 0.9} L{x + w * 0.97},{y + h * 0.28} Z", WATER_LIGHT, "none", 0)
    f.line(x + w * 0.03, y + h * 0.28, x + w * 0.97, y + h * 0.28, WATER, 2)
    path(f, f"M{x},{y} L{x + w * 0.1},{y + h} H{x + w * 0.9} L{x + w},{y}", "none", INK, 3)


def burger(f, x, y, s=1.0):
    path(f, f"M{x},{y - 52 * s} Q{x + 5 * s},{y - 112 * s} {x + 75 * s},{y - 112 * s} Q{x + 145 * s},{y - 112 * s} {x + 150 * s},{y - 52 * s} Z", SAND, INK, 3)
    for dx, dy in ((45, 94), (75, 100), (105, 92), (62, 78), (92, 76)):
        f.circle(x + dx * s, y - dy * s, 3.5 * s, SAND_LIGHT)
    path(f, f"M{x - 4 * s},{y - 52 * s} q{13 * s},{14 * s} {26 * s},0 q{13 * s},{14 * s} {26 * s},0 q{13 * s},{14 * s} {26 * s},0 q{13 * s},{14 * s} {26 * s},0 q{13 * s},{14 * s} {26 * s},0 q{13 * s},{14 * s} {28 * s},0 Z", GOOD_LIGHT, GOOD, 2.5)
    f.rect(x, y - 45 * s, 150 * s, 18 * s, GRAIN, INK, 2.5, 8)
    path(f, f"M{x},{y - 24 * s} H{x + 150 * s} Q{x + 150 * s},{y} {x + 125 * s},{y} H{x + 25 * s} Q{x},{y} {x},{y - 24 * s} Z", SAND, INK, 3)


def hero():
    f = H.hero("ke12-hero", "Kuvitus: pöydällä on hampurilainen, puhelin, jonka akku näkyy, ja lasi hanavettä. Jokaisesta lähtee "
               "katkoviiva taustalla olevaan työpaikkaan: leipomoon ja sen työntekijään, kaivokseen ja tehtaaseen sekä "
               "vedenpuhdistamoon, jossa työntekijä tutkii näytettä.")
    f.rect(0, 0, 1200, 600, PAPER)
    f.rect(0, 0, 1200, 320, H.grad(f, "ke12h-sky", "#d0e6fb", PAPER))
    f.rect(0, 320, 1200, 280, H.grad(f, "ke12h-floor", SAND_LIGHT, SAND_DARK))
    f.line(0, 320, 1200, 320, INK, 2.5)
    # bakery and its worker
    path(f, "M110,320 V190 L215,130 L320,190 V320 Z", SAND_LIGHT, INK, 3)
    f.rect(140, 220, 70, 100, GRAIN, INK, 2.5)
    f.rect(235, 220, 60, 50, COLD_LIGHT, INK, 2.5)
    baker(f, 392, 338, 240)
    # mine and factory
    mine(f, 452, 320, 1.1)
    factory(f, 640, 320, 0.9)
    # water works
    tank(f, 850, 200, 90, 120, COLD_LIGHT)
    f.rect(940, 270, 80, 16, ALUMINIUM, INK, 2)
    tank(f, 1020, 225, 75, 95)
    lk = P.look("brown", "black", "curly", "teal", "dark")
    arm = ((-2, -368), (40, -300), (100, -318), 0)
    f.add(P.side(1152, 342, 232, lk, arm=arm, flip=True))
    put(f, 1152, 342, 232, shape("M110,-372 h26 v36 l28,58 q8,18 -12,18 h-58 q-20,0 -12,-18 l28,-58 Z", GLASS, 200)
        + shape("M96,-300 H150 L164,-276 q4,12 -10,12 h-60 q-14,0 -10,-12 Z", WATER_LIGHT, 200, stroke="none") + grip(arm, 232, P.SKIN["brown"]), flip=True)
    # the table and the three products
    for x in (120, 1050):
        f.rect(x, 500, 26, 90, GRAIN, INK, 3)
    f.rect(80, 470, 1040, 34, SAND, INK, 3, 8)
    burger(f, 150, 470, 1.15)
    phone(f, 560, 350, 74, 120)
    glass_of_water(f, 900, 360, 80, 110)
    for d in ("M240,330 C230,270 220,300 215,300", "M597,340 C590,290 560,300 540,322", "M603,340 C630,290 690,300 710,322",
              "M940,350 C945,330 920,335 900,322"):
        f.path(d, stroke=INK, w=5, extra='stroke-linecap="round" stroke-dasharray="4 14"')
    return f.svg()


def tavat():
    f = Fig("ke12-tavat", 380, "Neljä tapaa käyttää kemiaa työssä: tuotteiden käsitteleminen (pullo ja purkki), mittaaminen ja "
            "tutkiminen (kolvi ja suurennuslasi), valmistaminen (tehdas) ja suojautuminen (suojalasit ja käsine).")
    # products
    path(f, "M110,70 h24 v20 q22,8 22,30 v52 q0,8 -8,8 h-52 q-8,0 -8,-8 v-52 q0,-22 22,-30 Z", COLD_LIGHT, INK, 3)
    f.rect(108, 58, 28, 14, HOT, INK, 2.5, 3)
    f.rect(162, 130, 46, 50, SAND_LIGHT, INK, 3, 5)
    f.rect(160, 118, 50, 14, IRON, INK, 2.5, 3)
    f.tex(150, 214, r"\text{käsittelee tuotteita}", "middle", w=280)
    # measuring and investigating
    path(f, "M426,58 h28 M432,60 v38 l-36,70 q-6,12 8,12 h72 q14,0 8,-12 l-36,-70 v-38", GLASS, INK, 3)
    path(f, "M412,138 h56 l14,28 q5,10 -6,10 h-72 q-11,0 -6,-10 Z", GOOD_LIGHT, "none", 0)
    f.circle(500, 100, 28, "none", INK, 5)
    f.line(520, 120, 546, 148, INK, 9, cap="round")
    f.tex(450, 214, r"\text{mittaa ja tutkii}", "middle", w=280)
    # making
    factory(f, 94, 326, 0.7)
    f.tex(150, 352, r"\text{valmistaa}", "middle", w=280)
    # protecting
    for cx in (398, 462):
        f.rect(cx - 26, 262, 52, 38, GLASS, INK, 3.5, 14)
    path(f, "M424,278 q6,-10 12,0 M372,276 l-16,-10 M488,276 l16,-10", "none", INK, 3.5)
    path(f, "M506,322 v-36 q0,-8 7,-8 q7,0 7,8 v-18 q0,-8 7,-8 q7,0 7,8 v16 q0,-8 7,-8 q7,0 7,8 v38 q-2,18 -20,18 q-18,0 -22,-18 Z", COLD_LIGHT, INK, 2.5)
    f.tex(450, 352, r"\text{suojautuu}", "middle", w=280)
    f.line(300, 40, 300, 360, RULE, 2, "6 6")
    f.line(40, 240, 560, 240, RULE, 2, "6 6")
    return f.svg()


STATIONS = [(100, 150), (300, 150), (500, 150), (455, 340), (145, 340)]
NAMES = [r"\text{kaivos}", r"\text{jalostus}", r"\text{valmistus}", r"\text{käyttö}", r"\text{kierrätys}"]


def cycle(fid, label, names):
    f = Fig(fid, 400, label)
    mine(f, 40, 150, 0.75)
    tank(f, 262, 66, 34, 84, COLD_LIGHT)
    tank(f, 308, 92, 34, 58, SAND_LIGHT)
    f.line(296, 120, 308, 120, INK, 6)
    factory(f, 450, 150, 0.68, COLD_LIGHT)
    phone(f, 433, 246, 46, 80)
    bin_box(f, 108, 340, 0.85)
    for (x, y), name in zip(STATIONS, names):
        f.tex(x, y + 24, name, "middle", w=170)
    f.arrow(168, 112, 232, 112, INK, 4, 16)
    f.arrow(368, 112, 432, 112, INK, 4, 16)
    f.arrow(520, 192, 502, 262, INK, 4, 16)
    f.arrow(385, 300, 232, 300, INK, 4, 16)
    f.arrow(210, 262, 424, 178, GOOD, 4, 16)
    return f


def akku():
    f = cycle("ke12-akku", "Puhelimen akun elinkaari viitenä vaiheena: kaivos, jalostus, valmistus, käyttö ja kierrätys. Nuolet "
              "kulkevat vaiheesta seuraavaan. Vihreä nuoli palaa kierrätyksestä valmistukseen: osa materiaaleista käytetään uudelleen.", NAMES)
    f.tex(360, 246, r"\text{materiaalit}", "middle", GOOD, w=140)
    f.tex(360, 274, r"\text{uudelleen}", "middle", GOOD, w=140)
    return f.svg()


def t_aukot():
    names = [NAMES[0], r"\text{vaihe 1}", NAMES[2], NAMES[3], r"\text{vaihe 2}"]
    return cycle("ke12-taukot", "Puhelimen akun elinkaari, jossa kahden vaiheen nimi puuttuu. Vaihe 1 on kaivoksen ja valmistuksen välissä, "
                 "ja siinä on säiliöitä ja putki. Vaihe 2 on käytön jälkeen, ja siinä on keräyslaatikko.", names).svg()


def matka():
    f = Fig("ke12-matka", 250, "Shampoopullon matka neljänä vaiheena vasemmalta oikealle: raaka-aineet (säiliöt), tehdas, käyttö "
            "(ihminen pullon kanssa) ja kierrätys (keräyslaatikko).")
    tank(f, 30, 80, 42, 90, SAND_LIGHT)
    tank(f, 80, 100, 36, 70)
    factory(f, 170, 170, 0.65)
    lk = P.look("tan", "brown", "short", "orange", "jeans", collar=False)
    arms = [((-52, -370), (-66, -298), (-70, -232), 96), ((52, -370), (92, -300), (88, -340), -80)]
    f.add(P.front(362, 172, 140, lk, arms=arms))
    put(f, 362, 172, 140, shape("M80,-420 h24 v22 q18,6 18,24 v66 q0,10 -10,10 h-40 q-10,0 -10,-10 v-66 q0,-18 18,-24 Z", COLD_LIGHT, 140)
        + shape("M78,-440 h28 v20 h-28 Z", HOT, 140) + grip(arms[1], 140, P.SKIN["tan"]))
    bin_box(f, 490, 170, 0.75)
    for x0, x1 in ((124, 158), (288, 322), (424, 462)):
        f.arrow(x0, 132, x1, 132, INK, 4, 14)
    for x, t in ((70, r"\text{raaka-aineet}"), (225, r"\text{tehdas}"), (370, r"\text{käyttö}"), (525, r"\text{kierrätys}")):
        f.tex(x, 204, t, "middle", w=136)
    return f.svg()


def vienti():
    f = Fig("ke12-vienti", 600, "Vaakapylväskaavio Suomen kemianteollisuuden tavaraviennin rakenteesta vuonna 2025, prosentteina "
            "viennin arvosta: öljytuotteet 33, peruskemia 29, lääkkeet 20, muovituotteet 7, muut kemialliset tuotteet 5, "
            "kumituotteet 4, pesuaineet ja kosmetiikka 1, maalit, lakat ja painovärit 1.")
    rows = [(r"\text{öljytuotteet}", 33), (r"\text{peruskemia}", 29), (r"\text{lääkkeet}", 20), (r"\text{muovituotteet}", 7),
            (r"\text{muut kemialliset tuotteet}", 5), (r"\text{kumituotteet}", 4), (r"\text{pesuaineet ja kosmetiikka}", 1),
            (r"\text{maalit, lakat, painovärit}", 1)]
    x0, k = 40, 14.0
    for i, (name, v) in enumerate(rows):
        y = 24 + 70 * i
        f.tex(x0 + 12, y, name, "start", w=420)
        f.rect(x0, y + 18, v * k, 28, WATER, INK, 2, 3)
        f.tex(x0 + v * k + 12, y + 32, f"{v}" + r"\,\%", "start", w=80)
    f.line(x0, 10, x0, 576, INK, 2.5)
    return f.svg()


def box(f, x, y, w, h, fill, lines, size=24):
    f.rect(x, y, w, h, fill, INK, 2.5, 14)
    for i, t in enumerate(lines):
        f.tex(x + w / 2, y + h / 2 + (i - (len(lines) - 1) / 2) * 28, t, "middle", size=size, w=w - 8)


def paths(fid, label, amk):
    f = Fig(fid, 470, label)
    box(f, 210, 14, 180, 52, SAND_LIGHT, [r"\text{peruskoulu}"])
    box(f, 60, 110, 180, 74, COLD_LIGHT, [r"\text{lukio}"])
    box(f, 330, 110, 230, 74, GOOD_LIGHT, [r"\text{ammatillinen}", r"\text{perustutkinto}"])
    f.arrow(250, 68, 180, 106, INK, 3.5, 15)
    f.arrow(350, 68, 420, 106, INK, 3.5, 15)
    f.rect(30, 236, 450, 120, "none", MUTED, 2, 18, 'stroke-dasharray="8 6"')
    f.tex(255, 256, r"\text{korkeakoulut}", "middle", MUTED, w=220)
    box(f, 46, 278, 180, 64, GLASS, [r"\text{yliopisto}"])
    box(f, 246, 278, 218, 64, GLASS, amk)
    f.arrow(150, 188, 150, 232, INK, 3.5, 15)
    f.arrow(385, 188, 385, 232, INK, 3.5, 15)
    box(f, 190, 402, 220, 54, SAND, [r"\text{työelämä}"])
    f.arrow(255, 360, 280, 398, INK, 3.5, 15)
    path(f, "M530,188 V429 H434", "none", INK, 3.5)
    f.arrow(440, 429, 414, 429, INK, 3.5, 15)
    return f.svg()


def polut():
    return paths("ke12-polut", "Opintopolkukartta: peruskoulusta jatketaan lukioon tai ammatilliseen perustutkintoon. Kummastakin voi "
                 "hakea korkeakouluun, eli yliopistoon tai ammattikorkeakouluun. Korkeakoulusta siirrytään työelämään, ja ammatillisesta "
                 "perustutkinnosta voi mennä töihin myös suoraan.", [r"\text{ammatti-}", r"\text{korkeakoulu}"])


def t_polku():
    return paths("ke12-tpolku", "Opintopolkukartta: peruskoulu, sen jälkeen lukio tai ammatillinen perustutkinto, ja niiden jälkeen "
                 "korkeakoulut. Toisessa korkeakoulussa lukee yliopisto ja toisessa kysymysmerkki. Alimpana on työelämä.", [r"\text{?}"])


H_CARD = 208


def card_hairdresser(f, x, fl):
    h = H_CARD
    # the client in the chair, in a cape, facing right
    put(f, x, fl, h, shape("M28,-330 H56 V-150 H170 V-124 H28 Z", IRON, h) + stroke("M100,-124 V-10 M50,-6 H150", P._sw(h) * 3))
    c = x + 100 * h / 500
    client = P.look("light", "auburn", "bob", "grey", "jeans", collar=False)
    f.add(P.side(c, fl, h, client, legs=[((-6, -180), (70, -175), (90, -40)), ((6, -180), (88, -180), (116, -40))], drop=70))
    put(f, x, fl, h, shape("M84,-326 Q50,-300 36,-150 Q100,-132 196,-160 Q170,-300 120,-326 Q102,-314 84,-326 Z", "#7252c4", h))
    # the hairdresser behind her: comb and scissors at the hair
    lk = P.look("tan", "black", "crop", "teal", "dark")
    a1 = ((-2, -368), (52, -322), (118, -372), -25)
    a0 = ((-2, -368), (50, -385), (112, -450), -10)
    sx = x - 90 * h / 500
    f.add(P.side(sx, fl, h, lk, arm=a1, back_arm=a0))
    g = stroke("M134,-452 L178,-428 M134,-430 L178,-458", 8) + "".join(
        f'<circle cx="126" cy="{cy}" r="10" fill="none" stroke="{INK}" stroke-width="6"/>' for cy in (-458, -424))
    g += shape("M128,-390 L192,-402 L194,-390 L130,-378 Z", SAND_DARK, h) + stroke("M140,-380 v16 M154,-383 v16 M168,-386 v16 M182,-388 v16", 4)
    put(f, sx, fl, h, g + grip(a0, h, P.SKIN["tan"]) + grip(a1, h, P.SKIN["tan"]))


def card_rescuer(f, x, fl):
    h = H_CARD
    px = x - 70 * h / 500
    lk = P.look("light", "brown", "pony", "navy", "dark", collar=False)
    arm = ((-2, -368), (25, -298), (92, -300), 0)
    back = ((-2, -368), (-30, -290), (36, -270), 0)
    put(f, px, fl, h, stroke("M70,-275 C-20,-240 -70,-200 -110,-80 C-140,0 -190,-10 -240,-14", 28) + stroke("M70,-275 C-20,-240 -70,-200 -110,-80 C-140,0 -190,-10 -240,-14", 18, SAND))
    f.add(P.side(px, fl, h, lk, arm=arm, back_arm=back, legs=[((-6, -250), (-48, -138), (-82, -26)), ((6, -250), (46, -142), (58, -26))]))
    g = stroke("M-34,-268 Q0,-258 32,-270", 14, "#f2d33b") + stroke("M-36,-348 Q0,-338 38,-350", 14, "#f2d33b")
    g += stroke("M-84,-66 L-58,-58 M38,-74 L68,-72", 13, "#f2d33b")
    g += shape("M56,-292 L120,-318 L170,-318 V-288 H122 L60,-260 Z", ALUMINIUM, h) + shape("M170,-324 h20 v42 h-20 Z", IRON, h)
    g += stroke("M196,-308 Q270,-336 352,-318 M196,-302 Q270,-300 356,-276 M196,-312 Q260,-366 330,-372", 9, WATER)
    g += shape("M-42,-466 Q-44,-524 8,-526 Q58,-524 54,-470 L66,-458 Q20,-468 -50,-448 Z", "#f2d33b", h) + stroke("M-16,-514 Q8,-524 34,-512", 8, "#b8960f")
    put(f, px, fl, h, g + grip(back, h, ("#3b3f46", "#2b2f35")) + grip(arm, h, ("#3b3f46", "#2b2f35")))


def card_doctor(f, x, fl):
    h = H_CARD
    lk = P.look("brown", "black", "bob", "white", "dark")
    f.add(P.front(x, fl, h, lk, arms=[((-52, -370), (-70, -298), (-72, -234), 94)]))
    g = shape("M-50,-256 L-6,-254 L-12,-130 L-66,-134 Z M50,-256 L6,-254 L12,-130 L66,-134 Z", "#eef2f7", h)
    g += shape("M-16,-392 L16,-392 L0,-344 Z", "#2a6cb3", h) + stroke("M0,-344 V-250", P._sw(h) * 0.8)
    g += stroke("M-20,-396 Q-46,-340 -28,-318 Q-6,-300 2,-340 M20,-396 Q44,-350 22,-316 Q8,-292 6,-290", 9, "#3c4654")
    g += shape("M24,-226 h32 v30 h-32 Z", "#d5dde7", h) + stroke("M34,-238 v18", 6, "#2a6cb3")
    # the bent arm: upper sleeve down to an elbow outside the coat, forearm back up to the chest piece
    g += P._limb([(52, -368), (108, -272)], [38, 32], "#d5dde7", P._sw(h))
    g += P._limb([(108, -272), (50, -292)], [32, 24], "#d5dde7", P._sw(h))
    g += stroke("M60,-302 L53,-278", P._sw(h))
    g += f'<circle cx="8" cy="-290" r="17" fill="{ALUMINIUM}" stroke="{INK}" stroke-width="7"/>'
    g += f'<g transform="translate(46,-294) rotate(184) scale(1.25)">{P._hand(0, 0, 0, P.SKIN["brown"], P._sw(h) * 0.8)}</g>'
    put(f, x, fl, h, g)


def card_cook(f, x, fl):
    h = H_CARD
    px = x - 70 * h / 500
    lk = P.look("light", "brown", "short", "white", "dark")
    arm = ((-2, -368), (30, -298), (94, -330), -20)
    f.add(P.side(px, fl, h, lk, arm=arm))
    put(f, px, fl, h, apron(h, "#c2413b") + chef_hat(h) + stroke("M16,-366 h4 M20,-340 h4", 10))
    g = shape("M70,-222 H270 V0 H70 Z", ALUMINIUM, h) + shape("M92,-180 H248 V-40 H92 Z", IRON, h) + stroke("M108,-160 H232", 9, ALUMINIUM)
    g += stroke("M104,-318 L164,-250", 14, METAL_EDGE)
    g += shape("M118,-296 H236 V-232 Q236,-222 224,-222 H130 Q118,-222 118,-232 Z", "#6d7681", h) + shape("M110,-308 H244 V-292 H110 Z", METAL_EDGE, h)
    g += stroke("M150,-330 q-16,-24 0,-46 q16,-22 0,-44 M196,-330 q-16,-24 0,-46 q16,-22 0,-44", 7, MUTED)
    put(f, px, fl, h, g + grip(arm, h, P.SKIN["light"]))


def card_farmer(f, x, fl):
    h = H_CARD
    lk = P.look("light", "blond", "pony", "red", "jeans")
    arms = [((-52, -370), (-72, -298), (-74, -234), 94), ((52, -370), (100, -296), (116, -334), -20)]
    put(f, x, fl, h, shape("M-270,-118 H-90 V0 H-270 Z", "#e9c35c", h) + stroke("M-250,-90 H-120 M-245,-55 H-140 M-230,-25 H-100 M-222,-118 V0 M-140,-118 V0", 6, GRAIN))
    f.add(P.front(x, fl, h, lk, arms=arms))
    g = shape("M-30,-340 H30 L40,-258 L50,-236 H-50 L-40,-258 Z", "#3f5f87", h) + stroke("M-30,-338 L-40,-392 M30,-338 L40,-392", 13, "#335075")
    g += "".join(shape(f"M{d - 20},-92 H{d + 20} L{d + 24},-10 Q{d + 24},4 {d + 8},4 H{d - 16} Q{d - 28},4 {d - 24},-10 Z", "#2f8f4e", h) for d in (-29, 29))
    g += shape("M-74,-482 Q0,-510 74,-482 Q0,-462 -74,-482 Z", "#e9c35c", h) + shape("M-38,-488 Q-36,-540 0,-540 Q36,-540 38,-488 Q0,-500 -38,-488 Z", "#e9c35c", h)
    g += stroke("M-36,-500 Q0,-512 36,-500", 10, GRAIN)
    g += stroke("M128,-4 V-440", 16, GRAIN) + stroke("M98,-520 V-456 Q98,-440 128,-440 Q158,-440 158,-456 V-520 M128,-440 V-526", 10, "#59616b")
    put(f, x, fl, h, g + grip(arms[1], h, P.SKIN["light"]))


def card_programmer(f, x, fl):
    h = H_CARD
    px = x - 70 * h / 500
    lk = P.look("tan", "black", "curly", "violet", "khaki", collar=False)
    arm = ((-2, -368), (16, -288), (88, -272), 5)
    put(f, px, fl, h, shape("M-86,-350 H-58 V-188 H46 V-164 H-86 Z", IRON, h) + stroke("M-20,-164 V-18 M-68,-8 H30", P._sw(h) * 3))
    f.add(P.side(px, fl, h, lk, arm=arm, legs=[((-6, -190), (62, -184), (56, -26)), ((6, -190), (86, -188), (88, -26))], drop=60))
    g = stroke("M-16,-402 Q-34,-462 18,-454", 13, IRON) + f'<ellipse cx="-12" cy="-388" rx="17" ry="23" fill="#c2413b" stroke="{INK}" stroke-width="6"/>'
    g += shape("M62,-214 H290 V-196 H62 Z", SAND_DARK, h) + stroke("M262,-196 V0 M134,-196 V0", 16, GRAIN)
    g += shape("M96,-228 H188 V-214 H96 Z", METAL_EDGE, h) + shape("M184,-218 L214,-360 L232,-356 L202,-214 Z", IRON, h)
    put(f, px, fl, h, g + grip((arm[0], arm[1], (88, -212), 5), h, P.SKIN["tan"]))


def card_hygienist(f, x, fl):
    h = H_CARD
    # the patient leaning back in the treatment chair
    g = shape("M70,-228 L190,-196 L330,-150 L336,-122 L180,-150 L66,-196 Z", "#178a8a", h) + stroke("M200,-148 V-14 M140,-8 H270", 22, "#59616b")
    g += P._limb([(170, -222), (250, -200)], [62, 50], "#c99a5b", P._sw(h)) + P._limb([(246, -198), (300, -188), (356, -140)], [48, 38, 28], "#3f5f87", P._sw(h))
    g += f'<g transform="translate(120,-240) rotate(-78)">{P.head_profile(P.look("light", "auburn", "crop"), P._sw(h), "open")}</g>'
    px = x - 70 * h / 500
    put(f, px, fl, h, g)
    lk = P.look("light", "black", "short", "teal", "dark", collar=False)
    lean = 14

    def un(p):
        """The point that the leaned upper body brings to p."""
        a = math.radians(-lean)
        dx, dy = p[0], p[1] + 255
        return (round(dx * math.cos(a) - dy * math.sin(a), 1), round(dx * math.sin(a) + dy * math.cos(a) - 255, 1))

    arm = ((-2, -368), un((60, -292)), un((110, -296)), -5)
    back = ((-2, -368), un((66, -350)), un((108, -332)), 15)
    f.add(P.side(px, fl, h, lk, arm=arm, back_arm=back, lean=lean))
    mask = shape("M20,8 L48,8 Q52,30 36,44 L14,36 Z", "#bfe0f5", h, 0.8) + stroke("M20,10 L-12,2 M14,36 L-12,14", 4)
    put(f, px, fl, h, f'<g transform="rotate({lean},0,-255)"><g transform="translate(6,-450)">{mask}</g></g>')
    # mirror and probe, then the gloved hands over them
    g = stroke("M122,-296 L140,-266", 8, METAL_EDGE) + f'<circle cx="143" cy="-261" r="10" fill="{ALUMINIUM}" stroke="{INK}" stroke-width="5"/>'
    g += stroke("M118,-330 L142,-286 L134,-274", 7, METAL_EDGE)
    for a in (back, arm):
        g_a = P._hand(a[2][0], a[2][1], a[3], GLOVE, P._sw(h))
        g += f'<g transform="rotate({lean},0,-255)">{g_a}</g>'
    put(f, px, fl, h, g)


def card_inspector(f, x, fl):
    h = H_CARD
    put(f, x, fl, h, shape("M-340,-60 Q-230,-84 -110,-56 L-96,0 H-340 Z", WATER_LIGHT, h, stroke=WATER) + stroke("M-300,-36 h50 M-230,-18 h60", 7, WATER)
        + stroke("M-126,-4 V-124 M-148,-4 L-160,-100 M-106,-4 L-92,-92", 9, GOOD)
        + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="24" fill="{GRAIN}"/>' for cx, cy in ((-126, -130), (-160, -108), (-92, -98)))
        + stroke("M250,0 V-170", 26, GRAIN) + shape("M186,-170 Q150,-250 222,-290 Q230,-380 280,-330 Q350,-290 312,-220 Q316,-150 250,-166 Q204,-140 186,-170 Z", "#5aa86f", h))
    lk = P.look("brown", "black", "curly", "green", "khaki")
    arms = [((-52, -370), (-84, -296), (-44, -276), 5), ((52, -370), (80, -290), (34, -296), 195)]
    f.add(P.front(x, fl, h, lk, arms=arms))
    g = shape("M-54,-382 L-22,-390 L-8,-250 L-50,-250 Z M54,-382 L22,-390 L8,-250 L50,-250 Z", "#f28c28", h) + stroke("M-50,-284 H-12 M12,-284 H50", 11, "#fff3b0")
    g += shape("M-48,-340 L30,-340 L34,-240 L-44,-240 Z", SAND_LIGHT, h) + shape("M-24,-352 h30 v20 h-30 Z", IRON, h)
    g += stroke("M-34,-314 H18 M-34,-294 H10 M-33,-274 H16", 5, MUTED) + stroke("M20,-304 L-4,-272", 9, "#2a6cb3")
    put(f, x, fl, h, g + grip(arms[0], h, P.SKIN["brown"]) + grip(arms[1], h, P.SKIN["brown"]))


def kortit():
    f = Fig("ke12-kortit", 1184, "Kahdeksan ammattikorttia, joissa jokaisessa on ihminen työssään ja ammatin nimi: kampaaja leikkaa asiakkaan "
            "hiuksia, pelastaja pitää paloletkua kypärä päässä, lääkärillä on valkoinen takki ja stetoskooppi, kokki hämmentää kattilaa, "
            "maanviljelijä pitää talikkoa heinäpaalin vieressä, ohjelmoija istuu tietokoneen ääressä, hammashoitaja tutkii potilaan "
            "suuta suojakäsineet kädessä ja ympäristötarkastaja kirjoittaa muistiinpanoja järven rannalla.")
    cards = [(card_hairdresser, "kampaaja"), (card_rescuer, "pelastaja"), (card_doctor, "lääkäri"), (card_cook, "kokki"),
             (card_farmer, "maanviljelijä"), (card_programmer, "ohjelmoija"), (card_hygienist, "hammashoitaja"),
             (card_inspector, "ympäristötarkastaja")]
    for i, (draw, name) in enumerate(cards):
        x, y = 4 + 296 * (i % 2), 4 + 295 * (i // 2)
        f.rect(x + 2, y + 2, 288, 287, "none", RULE, 2, 14)
        f.line(x + 14, y + 248, x + 278, y + 248, RULE, 2)
        draw(f, x + 146, y + 248)
        f.tex(x + 146, y + 271, r"\text{" + name + "}", "middle", w=280)
    return f.svg()


def lines(f, x, y, items, size=24, dy=34, color=INK, w=500):
    for i, t in enumerate(items):
        f.tex(x, y + dy * i, r"\text{" + t + "}", "start", color, size=size, w=w)


def mainos():
    f = Fig("ke12-mainos", 400, "Keksitty mainos: otsikko Kemiasta ammatti kuukaudessa, väitteet Varma työpaikka jokaiselle ja Vain "
            "tänään puoleen hintaan sekä painike Osta kurssi nyt. Mainoksessa ei ole päivämäärää eikä tietoa siitä, kuka kurssin järjestää.")
    sheet(f, 60, 20, 480, 360)
    f.tex(300, 70, r"\text{Kemiasta ammatti kuukaudessa!}", "middle", HOT, size=26, w=460)
    lines(f, 96, 140, ["Varma työpaikka jokaiselle.", "Alan paras kurssi, kaikki sanovat niin.", "Vain tänään puoleen hintaan!"], w=440)
    f.rect(170, 286, 260, 58, HEAT_LIGHT, INK, 2.5, 26)
    f.tex(300, 315, r"\text{Osta kurssi nyt}", "middle", size=26, w=250)
    return f.svg()


def t_mainos2():
    f = Fig("ke12-tmainos2", 380, "Keksitty puhdistusaineen mainos: suihkupullo ja tekstit Täysin kemikaaliton, Turvallinen kaikille ja "
            "Tutkijat suosittelevat. Mainoksessa ei kerrota, mitä aineita pullossa on, eikä ketkä tutkijat suosittelevat.")
    sheet(f, 40, 20, 520, 340)
    path(f, "M110,120 h60 v26 q26,10 26,36 v140 q0,10 -10,10 h-92 q-10,0 -10,-10 v-140 q0,-26 26,-36 Z", COLD_LIGHT, INK, 3)
    path(f, "M118,120 v-30 h56 l18,14 h-36 v16", IRON, INK, 2.5)
    f.rect(100, 210, 80, 70, PAPER, INK, 2, 6)
    path(f, "M128,262 q12,-40 30,-34 q-2,30 -30,34 Z", GOOD_LIGHT, GOOD, 2.5)
    lines(f, 240, 110, ["Täysin kemikaaliton!"], size=26, w=310, color=HOT)
    lines(f, 240, 190, ["Turvallinen kaikille."], w=310)
    lines(f, 240, 250, ["Tutkijat suosittelevat."], w=310)
    return f.svg()


def t_ilmoitus():
    f = Fig("ke12-tilmoitus", 420, "Keksitty työpaikkailmoitus: laborantti elintarvikelaboratorioon. Tehtävät: näytteiden ottaminen, "
            "liuosten valmistaminen, tulosten kirjaaminen ja työturvallisuusohjeiden noudattaminen. Toivomme huolellisuutta ja tiimityötaitoja.")
    sheet(f, 40, 20, 520, 380)
    f.tex(72, 66, r"\text{Haemme laboranttia (keksitty)}", "start", size=26, w=470)
    lines(f, 72, 116, ["Paikka: elintarvikelaboratorio", "Tehtäväsi:"], w=470)
    lines(f, 88, 190, ["otat näytteitä", "valmistat liuoksia", "kirjaat mittaustulokset", "noudatat työturvallisuusohjeita"], w=450)
    lines(f, 72, 352, ["Eduksi: huolellisuus ja tiimityö"], w=470, color=MUTED)
    return f.svg()


def t_lahteet():
    f = Fig("ke12-tlahteet", 470, "Kaksi keksittyä lähdettä koulutuksen hakuehdoista. Lähde A: oppilaitoksen hakusivu, päivitetty "
            "tänä syksynä, hakuajat ja valintatavat. Lähde B: nimettömän kirjoittajan blogi, ei päivämäärää, väite että kaikki pääsevät sisään.")
    sheet(f, 40, 16, 520, 200)
    f.tex(70, 52, r"\text{Lähde A: oppilaitoksen hakusivu}", "start", size=24, w=480)
    lines(f, 70, 100, ["Päivitetty tänä syksynä.", "Hakuaika ja valintatavat.", "Yhteystiedot lisäkysymyksiin."], w=470)
    sheet(f, 40, 250, 520, 200)
    f.tex(70, 286, r"\text{Lähde B: blogikirjoitus}", "start", size=24, w=480)
    lines(f, 70, 334, ["Kirjoittajan nimeä ei kerrota.", "Ei päivämäärää.", "”Sinne pääsee kuka vain!”"], w=470)
    return f.svg()


def t_pipetti():
    f = Fig("ke12-tpipetti", 340, "Laboratorioväline: pitkä, ohut lasiputki, jonka keskellä on pullistuma ja yläosassa viivamerkintä. "
            "Putken päässä on imupallo. Putki on kolvin yläpuolella, ja sen kärjestä valuu nestettä.")
    f.circle(300, 36, 30, HOT, INK, 3)
    path(f, "M292,66 h16 v66 q14,8 14,36 q0,28 -14,36 v60 l-5,22 h-6 l-5,-22 v-60 q-14,-8 -14,-36 q0,-28 14,-36 Z", GLASS, INK, 3)
    path(f, "M281,168 q0,24 14,32 v56 h10 v-56 q14,-8 14,-32 Z", WATER_LIGHT, "none", 0)
    f.line(292, 104, 308, 104, INK, 2.5)
    f.circle(300, 292, 4, WATER)
    path(f, "M270,296 v10 l-20,28 h100 l-20,-28 v-10", GLASS, INK, 3)
    path(f, "M262,318 h76 l11,15 h-98 Z", WATER_LIGHT, "none", 0)
    return f.svg()


def t_vaihe():
    f = Fig("ke12-tvaihe", 340, "Ihminen pudottaa vanhaa puhelinta keräyslaatikkoon, jonka kyljessä on kaksi kiertävää nuolta.")
    bin_box(f, 330, 310, 1.35)
    lk = P.look("light", "blond", "pony", "blue", "dark")
    arm = ((-2, -368), (55, -315), (128, -334), -10)
    f.add(P.side(236, 310, 274, lk, arm=arm))
    phone(f, 303, 108, 34, 58, battery=False)
    put(f, 236, 310, 274, grip(arm, 274, P.SKIN["light"]))
    f.line(40, 311, 560, 311, RULE, 3)
    return f.svg()


FIGURES = {"hero": hero, "tavat": tavat, "akku": akku, "vienti": vienti, "matka": matka, "polut": polut, "kortit": kortit,
           "mainos": mainos, "t-aukot": t_aukot, "t-polku": t_polku, "t-mainos2": t_mainos2, "t-ilmoitus": t_ilmoitus,
           "t-lahteet": t_lahteet, "t-pipetti": t_pipetti, "t-vaihe": t_vaihe}
