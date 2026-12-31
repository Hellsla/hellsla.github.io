"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-2` writes them into lesson.md.
People are drawn with herolib.walker (the style of the fy10-aanennopeus opening illustration). Job advertisement,
web pages and posters are invented. The occupation cards show only who the person is, never how chemistry is used."""
from figlib import (Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, PAPER, n)
import herolib as H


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
    head = H.walker(f, 355, 330, coat=COLD_LIGHT, sc=0.38, hand=(400, 250))
    f.rect(head[0] - 14, head[1] - 34, 28, 24, WHITE, INK, 2, 6)
    f.rect(386, 238, 44, 14, SAND, INK, 2, 7)
    # mine and factory
    mine(f, 452, 320, 1.1)
    factory(f, 640, 320, 0.9)
    # water works
    tank(f, 850, 200, 90, 120, COLD_LIGHT)
    f.rect(940, 270, 80, 16, ALUMINIUM, INK, 2)
    tank(f, 1020, 225, 75, 95)
    head = H.walker(f, 1125, 334, coat=COLD, sc=0.4, hand=(1080, 250))
    path(f, "M1070,230 h20 v30 q0,8 -10,8 q-10,0 -10,-8 Z", WATER_LIGHT, INK, 2)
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
    f.line(210, 262, 250, 238, GOOD, 4, "10 8")
    f.arrow(250, 238, 424, 178, GOOD, 4, 16)
    return f


def akku():
    f = cycle("ke12-akku", "Puhelimen akun elinkaari viitenä vaiheena: kaivos, jalostus, valmistus, käyttö ja kierrätys. Nuolet "
              "kulkevat vaiheesta seuraavaan. Katkoviivanuoli palaa kierrätyksestä valmistukseen: osa materiaaleista käytetään uudelleen.", NAMES)
    f.tex(330, 250, r"\text{materiaalit uudelleen}", "middle", GOOD, w=260, bg=True)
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
    H.walker(f, 368, 172, coat=HOT, sc=0.3, hand=(398, 114))
    f.rect(392, 88, 18, 34, COLD_LIGHT, INK, 2, 5)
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


def person_card(f, x, y, kind, name):
    """One occupation card, 290 × 190, at (x, y): a person with the things that tell who they are."""
    f.rect(x + 4, y + 4, 288, 182, "none", RULE, 2, 14)
    px, floor = x + 66, y + 166
    coats = {"kampaaja": "#7048e8", "pelastaja": HOT, "laakari": ALUMINIUM, "kokki": METAL_EDGE, "viljelija": GOOD,
             "ohjelmoija": IRON, "hoitaja": COLD_LIGHT, "tarkastaja": SAND}
    hand = (px + 40, floor - 80)
    head = H.walker(f, px, floor, coat=coats[kind], sc=0.33, hand=hand)
    hx, hy = hand
    cx, cy = head
    if kind == "kampaaja":
        path(f, f"M{hx},{hy} l26,-24 M{hx},{hy - 14} l28,14", "none", INK, 3.5)
        f.circle(hx - 4, hy + 4, 6, "none", INK, 3)
        f.circle(hx - 4, hy - 18, 6, "none", INK, 3)
    elif kind == "pelastaja":
        for r in (20, 12, 4):
            f.circle(hx + 16, hy + 8, r, SAND_DARK if r == 20 else "none", INK, 2.5)
        f.line(px - 12, floor - 70, px + 10, floor - 70, HEAT_LIGHT, 6)
    elif kind == "laakari":
        path(f, f"M{cx - 6},{cy + 16} q-4,34 14,38 q18,-4 14,-38", "none", INK, 3)
        f.circle(cx + 8, cy + 58, 6, ALUMINIUM, INK, 2.5)
    elif kind == "kokki":
        path(f, f"M{cx - 12},{cy - 10} v-6 q-12,-3 -5,-12 q8,-6 17,0 q8,-6 17,0 q7,9 -5,12 v6 Z", WHITE, INK, 2.5)
        path(f, f"M{hx},{hy} l24,-18", "none", INK, 4)
        path(f, f"M{hx + 18},{hy - 22} q4,20 18,10 q6,-8 2,-14 Z", ALUMINIUM, INK, 2)
    elif kind == "viljelija":
        path(f, f"M{cx - 26},{cy - 6} H{cx + 30} M{cx - 10},{cy - 8} q2,-22 12,-22 q12,0 14,22 Z", SAND, GRAIN, 4)
        f.line(hx + 6, hy + 70, hx + 6, hy - 50, GRAIN, 5)
        path(f, f"M{hx - 6},{hy - 74} v24 h24 v-24 M{hx + 6},{hy - 74} v24", "none", INK, 3)
    elif kind == "ohjelmoija":
        path(f, f"M{hx - 4},{hy} h44 M{hx + 36},{hy} l12,-36", "none", INK, 4.5)
        path(f, f"M{hx + 33},{hy - 3} l11,-32 l5,2 l-11,32 Z", COLD_LIGHT, INK, 1.5)
    elif kind == "hoitaja":
        f.line(hx, hy, hx + 28, hy - 22, METAL_EDGE, 4, cap="round")
        f.circle(hx + 33, hy - 27, 8, ALUMINIUM, INK, 2.5)
    else:
        f.rect(hx - 4, hy - 30, 34, 44, PAPER, INK, 2.5, 3)
        f.rect(hx + 5, hy - 35, 16, 8, IRON, INK, 1.5, 2)
        for k in range(3):
            f.line(hx + 2, hy - 16 + 9 * k, hx + 24, hy - 16 + 9 * k, MUTED, 2)
    lines = name.split("|")
    for i, t in enumerate(lines):
        f.tex(x + 214, y + 96 + (i - (len(lines) - 1) / 2) * 30, r"\text{" + t + "}", "middle", w=150)


def kortit():
    f = Fig("ke12-kortit", 780, "Kahdeksan ammattikorttia, joissa jokaisessa on ihminen ja ammatin nimi: kampaaja (sakset), pelastaja "
            "(paloletku), lääkäri (stetoskooppi), kokki (kokin hattu ja kauha), maanviljelijä (olkihattu ja talikko), ohjelmoija "
            "(kannettava tietokone), hammashoitaja (hammaspeili) ja ympäristötarkastaja (kirjoitusalusta).")
    cards = [("kampaaja", "kampaaja"), ("pelastaja", "pelastaja"), ("laakari", "lääkäri"), ("kokki", "kokki"),
             ("viljelija", "maan-|viljelijä"), ("ohjelmoija", "ohjelmoija"), ("hoitaja", "hammas-|hoitaja"), ("tarkastaja", "ympäristö-|tarkastaja")]
    for i, (kind, name) in enumerate(cards):
        person_card(f, 4 + 296 * (i % 2), 4 + 193 * (i // 2), kind, name)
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
    H.walker(f, 190, 310, coat=COLD, sc=0.62, hand=(300, 168))
    phone(f, 300, 118, 36, 62, battery=False)
    bin_box(f, 330, 310, 1.35)
    f.line(40, 311, 560, 311, RULE, 3)
    return f.svg()


FIGURES = {"hero": hero, "tavat": tavat, "akku": akku, "vienti": vienti, "matka": matka, "polut": polut, "kortit": kortit,
           "mainos": mainos, "t-aukot": t_aukot, "t-polku": t_polku, "t-mainos2": t_mainos2, "t-ilmoitus": t_ilmoitus,
           "t-lahteet": t_lahteet, "t-pipetti": t_pipetti, "t-vaihe": t_vaihe}
