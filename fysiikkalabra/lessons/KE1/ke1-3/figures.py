"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-3` writes them into lesson.md.
Atom pictures are models and say so ("ei mittakaavassa"). Proton red, neutron grey, electron blue."""
import math
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, GLASS, HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT,
                    ALUMINIUM, METAL_EDGE, IRON, SAND_LIGHT, SAND, n)
import herolib as H

VIOLET = "#7048e8"
LIGHT_VIOLET = "#c5b3f6"  # potassium flame: pale violet
YELLOW = "#ffd43b"        # sodium light: clearly yellow, not the peach of HEAT_LIGHT
PROTON, NEUTRON, ELECTRON = HOT, ALUMINIUM, COLD


def comma():
    """The comma between list items in a label. figlib turns {,} into the language's decimal sign, so a language with a
    decimal point gets a plain comma; the Finnish label keeps {,}."""
    return "{,}" if figlib.DECIMAL == "{,}" else ","


def nucleons(f, cx, cy, p, q, r):
    """A packed cluster of p protons and q neutrons, mixed evenly; circles of radius r."""
    total = p + q
    kinds = ["p" if (i + 1) * p // total > i * p // total else "n" for i in range(total)]
    pts = []
    for i in range(total):
        rad = r * 1.3 * math.sqrt(i)
        a = i * 2.39996
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    for (x, y), k in zip(reversed(pts), reversed(kinds)):
        f.circle(x, y, r, PROTON if k == "p" else NEUTRON, INK, 1.5)


def shells(f, cx, cy, counts, radii, symbol=None, er=8, core=22, fill=SAND_LIGHT, size=24, highlight=False):
    """A shell model: dashed rings K, L, M, N with `counts` electrons, the nucleus as a disc with a symbol."""
    for i, c in enumerate(counts):
        rr = radii[i]
        f.add(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{rr:g}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 5"/>')
        for k in range(c):
            a = -math.pi / 2 + 2 * math.pi * k / c + (0.4 if i % 2 else 0)
            outer = highlight and i == len(counts) - 1
            f.circle(cx + rr * math.cos(a), cy + rr * math.sin(a), er, HEAT if outer else ELECTRON, INK, 1.5)
    f.circle(cx, cy, core, fill, INK, 2.5)
    if symbol:
        f.tex(cx, cy, symbol, "middle", size=size, w=core * 2 + 30)


def hero():
    f = Fig("ke13-hero", 600, "Kuvitus: yötaivaalla räjähtää punainen, vihreä ja keltainen ilotulite. Keltaisen ilotulitteen suurennuksessa "
            "näkyy natriumatomi, jossa on ydin ja sen ympärillä kuorilla elektroneja. Suurennos ei ole mittakaavassa.", width=1200, hero=True)
    H.space(f, seed=3, count=60)
    def burst(cx, cy, r, color, k0):
        for k in range(18):
            a = 2 * math.pi * k / 18 + 0.1 * k0
            r1 = r * (0.88 + 0.24 * H.rnd(k + k0, 4))
            x0, y0 = cx + 0.3 * r * math.cos(a), cy + 0.3 * r * math.sin(a)
            x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
            f.line(x0, y0, x1, y1, color, 5, cap="round")
            f.circle(x1 + 12 * math.cos(a), y1 + 12 * math.sin(a), 6, color)
        f.circle(cx, cy, 12, WHITE)
    burst(190, 170, 130, HOT, 1)
    burst(470, 270, 110, YELLOW, 2)
    burst(300, 80, 60, GOOD_LIGHT, 3)
    for x, y in ((190, 600), (470, 600)):
        f.path(f"M{x},{y} Q{x - 20},{y - 180} {x},{330 if x == 190 else 420}", stroke=HEAT_LIGHT, w=3, extra='stroke-dasharray="4 10"')
    f.circle(470, 270, 26, "none", WHITE, 4)
    f.line(486, 250, 760, 110, WHITE, 2.5, "8 8"); f.line(488, 290, 760, 490, WHITE, 2.5, "8 8")
    f.circle(870, 300, 212, GLASS, WHITE, 6)
    shells(f, 870, 300, (), (), core=40, fill=GLASS)
    for i, c in enumerate((2, 8, 1)):
        rr = (78, 128, 180)[i]
        f.add(f'<circle cx="870" cy="300" r="{rr}" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 7"/>')
        for k in range(c):
            a = -math.pi / 2 + 2 * math.pi * k / c + (0.4 if i % 2 else 0)
            f.circle(870 + rr * math.cos(a), 300 + rr * math.sin(a), 15, ELECTRON, INK, 2)
    nucleons(f, 870, 300, 11, 12, 9)
    return f.svg()


def atomin_osat():
    f = Fig("ke13-osat", 380, "Atomin malli, ei mittakaavassa: keskellä ydin, jossa on punaisia protoneja ja harmaita neutroneja, ja ytimen "
            "ympärillä kahdella kuorella sinisiä elektroneja.")
    cx, cy = 215, 190
    for i, (c, rr) in enumerate(((2, 80), (4, 145))):
        f.add(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 5"/>')
        for k in range(c):
            a = -math.pi / 2 + 2 * math.pi * k / c + (0.5 if i else 0)
            f.circle(cx + rr * math.cos(a), cy + rr * math.sin(a), 11, ELECTRON, INK, 2)
    nucleons(f, cx, cy, 6, 6, 12)
    for y, col, name in ((100, PROTON, r"\text{protoni } (+)"), (150, NEUTRON, r"\text{neutroni } (0)"), (200, ELECTRON, r"\text{elektroni } (-)")):
        f.circle(405, y, 12, col, INK, 2)
        f.tex(428, y, name, "start", w=170)
    f.line(268, 208, 368, 262, INK, 2)
    f.circle(268, 208, 4, INK)
    f.tex(375, 270, r"\text{ydin}", "start", w=90)
    f.tex(470, 340, r"\text{ei mittakaavassa}", "middle", MUTED, w=240)
    return f.svg()


def mittakaava():
    f = Fig("ke13-mitta", 330, "Vertaus: jos atomin ydin olisi herneen kokoinen, atomi olisi suunnilleen stadionin kokoinen. Vasemmalla "
            "stadion ylhäältä, keskellä kentällä pieni piste eli ydin. Oikealla herne suurennettuna.")
    f.rect(30, 50, 380, 210, GOOD_LIGHT, INK, 3, 105)
    f.rect(74, 90, 292, 130, "none", INK, 2)
    f.line(220, 90, 220, 220, INK, 2)
    f.circle(220, 155, 38, "none", INK, 2)
    f.circle(220, 155, 4, HOT)
    f.line(222, 152, 450, 100, INK, 2)
    f.circle(500, 100, 40, GOOD, INK, 2.5)
    f.path("M482,88 Q492,76 508,78", stroke=WHITE, w=5, extra='stroke-linecap="round"')
    f.tex(500, 170, r"\text{herne = ydin}", "middle", w=190)
    f.tex(220, 292, r"\text{atomi on kuin stadion}", "middle", w=380)
    return f.svg()


def isotoopit():
    f = Fig("ke13-isotoopit", 330, "Hiilen kolme isotooppia mallina, ei mittakaavassa. Jokaisen ytimessä on kuusi protonia (punaisia). "
            "Neutroneja (harmaita) on hiili-12:ssa kuusi, hiili-13:ssa seitsemän ja hiili-14:ssä kahdeksan.")
    for x in (200, 400): f.line(x, 24, x, 306, RULE, 2, "6 6")
    for cx, nn, A in ((100, 6, 12), (300, 7, 13), (500, 8, 14)):
        nucleons(f, cx, 120, 6, nn, 16)
        f.tex(cx, 225, r"{}^{%d}_{6}\mathrm{C}" % A, "middle", size=34, w=120)
        f.tex(cx, 265, r"6\,\text{protonia}", "middle", w=180)
        f.tex(cx, 297, r"%d\,\text{neutronia}" % nn, "middle", w=180)
    return f.svg()


def kuorimallit():
    f = Fig("ke13-kuorimallit", 560, "Viiden atomin kuorimallit, ei mittakaavassa: vety 1, hiili 2 ja 4, natrium 2, 8 ja 1, kloori 2, 8 ja 7 sekä "
            "kalsium 2, 8, 8 ja 2. Uloimman kuoren elektronit ovat oransseja.")
    for x, y, sym, counts, rad in ((90, 130, "H", (1,), (44,)), (290, 130, "C", (2, 4), (38, 62)), (495, 130, "Na", (2, 8, 1), (36, 62, 88)),
                                   (160, 405, "Cl", (2, 8, 7), (36, 62, 88)), (430, 405, "Ca", (2, 8, 8, 2), (32, 54, 76, 98))):
        shells(f, x, y, counts, rad, r"\mathrm{%s}" % sym, er=8, core=20, highlight=True)
    for x, y, counts in ((90, 245, (1,)), (290, 245, (2, 4)), (495, 245, (2, 8, 1)), (160, 530, (2, 8, 7)), (430, 530, (2, 8, 8, 2))):
        f.tex(x, y, (comma() + "\\ ").join(str(c) for c in counts), "middle", w=170)
    f.line(20, 278, 580, 278, RULE, 2, "6 6")
    return f.svg()


def ionit():
    f = Fig("ke13-ionit", 600, "Ionin synty, malli, ei mittakaavassa. Ylhäällä natriumatomi (2, 8, 1) luovuttaa uloimman elektronin, ja syntyy "
            "natriumioni Na plus (2, 8). Alhaalla klooriatomi (2, 8, 7) vastaanottaa elektronin, ja syntyy kloridi-ioni Cl miinus (2, 8, 8).")
    rad = (36, 62, 88)
    shells(f, 130, 140, (2, 8, 1), rad, r"\mathrm{Na}", highlight=True, core=20)
    shells(f, 450, 140, (2, 8), rad[:2], r"\mathrm{Na}^+", highlight=True, core=26)
    f.arrow(240, 140, 350, 140, INK, 3, 16)
    f.tex(295, 105, r"-\,1\,\text{e}^-", "middle", w=120)
    f.circle(295, 185, 9, HEAT, INK, 1.5)
    f.tex(130, 252, r"11\,\text{p}^+" + comma() + r"\ 11\,\text{e}^-", "middle", w=220)
    f.tex(450, 252, r"11\,\text{p}^+" + comma() + r"\ 10\,\text{e}^-", "middle", w=220)
    f.line(20, 292, 580, 292, RULE, 2, "6 6")
    shells(f, 130, 430, (2, 8, 7), rad, r"\mathrm{Cl}", highlight=True, core=20)
    shells(f, 450, 430, (2, 8, 8), rad, r"\mathrm{Cl}^-", highlight=True, core=26)
    f.arrow(240, 430, 340, 430, INK, 3, 16)
    f.tex(290, 395, r"+\,1\,\text{e}^-", "middle", w=110)
    f.circle(290, 470, 9, HEAT, INK, 1.5)
    f.tex(130, 548, r"17\,\text{p}^+" + comma() + r"\ 17\,\text{e}^-", "middle", w=220)
    f.tex(450, 548, r"17\,\text{p}^+" + comma() + r"\ 18\,\text{e}^-", "middle", w=220)
    return f.svg()


def wave(f, x1, x2, y, color, amp=12, lam=32):
    pts = []
    for i in range(int(x2 - x1) // 2 + 1):
        x = x1 + 2 * i
        pts.append(f"{x},{y + amp * math.sin(2 * math.pi * (x - x1) / lam):.1f}")
    f.path("M" + " L".join(pts), stroke=color, w=3)


def viritys():
    f = Fig("ke13-viritys", 380, "Kaksi energiatasoa kahdessa vaiheessa. Vasemmalla atomi saa energiaa ja elektroni siirtyy alemmalta "
            "energiatasolta ylemmälle. Oikealla elektroni palaa alemmalle tasolle, ja atomi lähettää energian valona.")
    f.line(300, 20, 300, 340, RULE, 2, "6 6")
    for x0 in (30, 330):
        f.line(x0, 90, x0 + 160, 90, INK, 3); f.line(x0, 260, x0 + 160, 260, INK, 3)
    f.circle(110, 90, 13, ELECTRON, INK, 2)
    f.add(f'<circle cx="110" cy="260" r="13" fill="{WHITE}" stroke="{ELECTRON}" stroke-width="3" stroke-dasharray="5 4"/>')
    f.arrow(110, 240, 110, 112, INK, 3, 16)
    f.block_arrow(240, 175, 130, 175, HEAT, 18, 40, 30)
    f.circle(410, 260, 13, ELECTRON, INK, 2)
    f.add(f'<circle cx="410" cy="90" r="13" fill="{WHITE}" stroke="{ELECTRON}" stroke-width="3" stroke-dasharray="5 4"/>')
    f.arrow(410, 110, 410, 238, INK, 3, 16)
    wave(f, 430, 545, 175, HOT)
    f.arrow(545, 175, 580, 175, HOT, 3, 16)
    f.tex(248, 140, r"\text{energiaa}", "middle", w=120)
    f.tex(505, 140, r"\text{valoa}", "middle", w=100)
    f.tex(110, 62, r"\text{ylempi taso}", "middle", w=200)
    f.tex(110, 295, r"\text{alempi taso}", "middle", w=200)
    f.tex(150, 345, r"\text{1. viritys}", "middle", w=200)
    f.tex(450, 345, r"\text{2. valon lähettäminen}", "middle", w=280)
    return f.svg()


def taytto():
    f = Fig("ke13-taytto", 410, "Neljä kuorta ja kunkin kuoren suurin elektronimäärä: K 2, L 8, M 18 ja N 32. Oikealla pylväät näyttävät "
            "määrät mittakaavassa.")
    for i, (name, mx) in enumerate((("K", 2), ("L", 8), ("M", 18), ("N", 32))):
        y = 50 + 85 * i
        f.circle(60, y, 30, SAND_LIGHT, INK, 2.5)
        f.tex(60, y, r"\mathrm{%s}" % name, "middle", size=30, w=44)
        f.tex(150, y, r"n = %d" % (i + 1), "middle", w=90)
        w = 10 * mx
        f.rect(210, y - 22, w, 44, COLD_LIGHT, INK, 2.5, 4)
        for k in range(1, mx):
            f.line(210 + 10 * k, y - 22, 210 + 10 * k, y + 22, COLD, 1.5)
        f.tex(210 + w + 16, y, r"%d" % mx, "start", size=28, w=50)
    f.tex(300, 388, r"\text{enintään } 2n^2 \text{ elektronia}", "middle", w=420)
    return f.svg()


# --- task figures ---

def t_kuori(fid, counts, radii, alt, center):
    f = Fig(fid, 260 if len(counts) < 4 else 290, alt)
    cy = 130 if len(counts) < 4 else 145
    shells(f, 300, cy, counts, radii, center, er=10, core=44, size=24)
    return f.svg()


def t_tunnista():
    return t_kuori("ke13-tun", (2, 8, 3), (60, 90, 120), "Erään atomin kuorimalli, ei mittakaavassa: ytimessä on 13 protonia, ja elektroneja on "
                   "kolmella kuorella. Sisimmällä kuorella on kaksi, seuraavalla kahdeksan ja uloimmalla kolme elektronia.", r"13\,\text{p}^+")


def t_ulko():
    return t_kuori("ke13-ulko", (2, 8, 5), (60, 90, 120), "Erään atomin kuorimalli, ei mittakaavassa: ytimessä on 15 protonia, ja elektroneja on "
                   "kolmella kuorella. Sisimmällä kuorella on kaksi, seuraavalla kahdeksan ja uloimmalla viisi elektronia.", r"15\,\text{p}^+")


def t_tuntematon():
    return t_kuori("ke13-tunt", (2, 8, 8, 1), (56, 84, 112, 135), "Erään atomin kuorimalli, ei mittakaavassa. Ytimessä on 20 neutronia. "
                   "Elektroneja on neljällä kuorella: kaksi, kahdeksan, kahdeksan ja yksi. Atomi on neutraali.", r"20\,\text{n}")


def t_virhe():
    return t_kuori("ke13-virhe", (2, 9, 1), (60, 90, 120), "Opiskelijan piirtämä magnesiumatomin kuorimalli: ytimessä on 12 protonia, "
                   "sisimmällä kuorella kaksi, seuraavalla yhdeksän ja uloimmalla yksi elektroni.", r"12\,\text{p}^+")


def t_isotoopit():
    f = Fig("ke13-tiso", 320, "Kolme ydintä mallina, ei mittakaavassa: ydin A, ydin B ja ydin C. Protonit ovat punaisia ja neutronit "
            "harmaita. A:ssa on viisi protonia ja viisi neutronia, B:ssä viisi protonia ja kuusi neutronia ja C:ssä kuusi protonia ja viisi neutronia.")
    for x in (200, 400): f.line(x, 24, x, 296, RULE, 2, "6 6")
    for cx, p, q, name in ((100, 5, 5, "A"), (300, 5, 6, "B"), (500, 6, 5, "C")):
        nucleons(f, cx, 130, p, q, 18)
        f.tex(cx, 240, r"\text{%s}" % name, "middle", size=32, w=60)
    f.circle(190, 290, 11, PROTON, INK, 1.5); f.tex(210, 290, r"\text{protoni}", "start", w=110)
    f.circle(360, 290, 11, NEUTRON, INK, 1.5); f.tex(380, 290, r"\text{neutroni}", "start", w=130)
    return f.svg()


def flame(f, cx, base, color, h=110):
    f.path(f"M{cx - 26},{base} C{cx - 36},{base - h * 0.5} {cx - 4},{base - h * 0.55} {cx},{base - h} "
           f"C{cx + 8},{base - h * 0.55} {cx + 36},{base - h * 0.5} {cx + 26},{base} Z", color, INK, 2)
    f.path(f"M{cx - 12},{base} C{cx - 14},{base - h * 0.22} {cx},{base - h * 0.26} {cx},{base - h * 0.42} "
           f"C{cx + 2},{base - h * 0.26} {cx + 14},{base - h * 0.22} {cx + 12},{base} Z", COLD, INK, 1.5)
    f.rect(cx - 20, base, 40, 70, METAL_EDGE, INK, 2.5, 4)
    f.line(cx + 18, base - h * 0.4, cx + 60, base - h * 0.55, INK, 4, cap="round")


def t_liekki():
    f = Fig("ke13-liekki", 660, "Liekkikokeen tulokset kuvana (piirros): litiumkloridin liekki on karmiininpunainen, natriumkloridin keltainen, "
            "kaliumkloridin vaaleanvioletti ja tuntemattoman näytteen X liekki karmiininpunainen.")
    for i, (col, name, seen) in enumerate((("#c92a2a", "LiCl", "karmiininpunainen"), (YELLOW, "NaCl", "keltainen"),
                                           (LIGHT_VIOLET, "KCl", "vaaleanvioletti"), ("#c92a2a", "X", "karmiininpunainen"))):
        cx, base, y = 150 + 300 * (i % 2), 170 + 330 * (i // 2), 265 + 330 * (i // 2)
        flame(f, cx - 10, base, col, 140)
        f.tex(cx, y, r"\text{%s}" % name, "middle", size=28, w=110)
        f.tex(cx, y + 36, r"\text{%s}" % seen, "middle", w=280)
    f.line(300, 24, 300, 630, RULE, 2, "6 6"); f.line(20, 322, 580, 322, RULE, 2, "6 6")
    return f.svg()


LINES = {"H": ((410, VIOLET), (434, VIOLET), (486, COLD), (656, HOT)),
         "He": ((447, COLD), (502, GOOD), (588, YELLOW), (668, HOT)),
         "Na": ((589, YELLOW),)}


def t_spektri():
    f = Fig("ke13-spektri", 372, "Viivaspektrit piirroksena (viivojen paikat pyöristetty): vedyn, heliumin ja natriumin spektrit sekä näytteen X "
            "spektri. Näytteessä X näkyvät viivat kohdissa 410, 434, 486, 589 ja 656 nanometriä. "
            "Vedyn viivat ovat kohdissa 410, 434, 486 ja 656 nanometriä, heliumin kohdissa 447, 502, 588 ja 668 nanometriä ja natriumin "
            "kohdassa 589 nanometriä.")
    sx = lambda lam: 130 + (lam - 400) / 300 * 420
    rows = (("H", LINES["H"]), ("He", LINES["He"]), ("Na", LINES["Na"]), ("X", LINES["H"] + LINES["Na"]))
    for i, (name, lines) in enumerate(rows):
        y = 20 + 66 * i
        f.rect(130, y, 420, 46, INK)
        for lam, col in lines:
            f.line(sx(lam), y + 3, sx(lam), y + 43, col, 5)
        f.tex(62, y + 23, r"\mathrm{%s}" % name, "middle", size=28, w=90)
    for lam in (400, 500, 600, 700):
        f.line(sx(lam), 290, sx(lam), 298, INK, 2)
        f.tex(sx(lam), 316, "%d" % lam, "middle", w=80)
    f.line(130, 290, 550, 290, INK, 2.5)
    f.tex(350, 348, r"\text{aallonpituus (nm)}", "middle", w=300)
    return f.svg()


FIGURES = {"hero": hero, "atomin-osat": atomin_osat, "mittakaava": mittakaava, "isotoopit": isotoopit, "kuorimallit": kuorimallit,
           "ionit": ionit, "viritys": viritys, "taytto": taytto, "tunnista": t_tunnista, "ulko": t_ulko, "tuntematon": t_tuntematon,
           "virhe": t_virhe, "t-isotoopit": t_isotoopit, "liekkitulos": t_liekki, "spektri": t_spektri}
