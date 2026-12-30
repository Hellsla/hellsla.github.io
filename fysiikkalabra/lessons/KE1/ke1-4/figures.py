"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-4` writes them into lesson.md.
The periodic table shows the main groups 1, 2 and 13-18 for Z = 1-20. Atom pictures are models. Element classes are
told by a letter as well as by colour (m metal, e nonmetal, p metalloid)."""
import math
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, HEAT, HOT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT,
                    ALUMINIUM, METAL_EDGE, IRON, SAND_LIGHT, SAND, COPPER, n)
import herolib as H

GROUPS = (1, 2, 13, 14, 15, 16, 17, 18)
ROWS = (("H",) + (None,) * 6 + ("He",),
        ("Li", "Be", "B", "C", "N", "O", "F", "Ne"),
        ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"),
        ("K", "Ca") + (None,) * 6)
CLASS = {s: "m" for s in ("Li", "Be", "Na", "Mg", "Al", "K", "Ca")}
CLASS.update({s: "p" for s in ("B", "Si")})
CLASS.update({s: "e" for s in ("H", "He", "C", "N", "O", "F", "Ne", "P", "S", "Cl", "Ar")})
FILL = {"m": ALUMINIUM, "p": SAND_LIGHT, "e": GOOD_LIGHT}
Z = {s: i + 1 for i, s in enumerate(x for r in ROWS for x in r if x)}


def stair_path(x0, y0, cw, ch):
    """The staircase line between metals and nonmetals: left of and below B, then left of and below Si."""
    return "M%d,%d V%d H%d V%d H%d" % (x0 + cw * 2, y0 + ch, y0 + ch * 2, x0 + cw * 3, y0 + ch * 3, x0 + cw * 4)


def grid(f, x0, y0, cw, ch, fill=lambda s: WHITE, label=lambda s: r"\mathrm{%s}" % s, groups=True, size=24,
         sub=None):
    """The main-group table; returns {symbol: (x, y)} of each cell's top-left corner."""
    pos = {}
    if groups:
        for i, g in enumerate(GROUPS):
            f.tex(x0 + cw * i + cw / 2, y0 - 18, str(g), "middle", MUTED, size=size, w=cw)
        for j in range(4):
            f.tex(x0 - 14, y0 + ch * j + ch / 2, str(j + 1), "end", MUTED, size=size, w=26)
    for j, row in enumerate(ROWS):
        for i, s in enumerate(row):
            if not s: continue
            x, y = x0 + cw * i, y0 + ch * j
            pos[s] = (x, y)
            f.rect(x + 2, y + 2, cw - 4, ch - 4, fill(s), INK, 2, 6)
            if label(s): f.tex(x + cw / 2, y + (22 if sub else ch / 2), label(s), "middle", size=size, w=cw - 4)
            if sub: f.tex(x + cw / 2, y + ch - 19, sub(s), "middle", MUTED, size=size, w=cw - 4)
    return pos


def shells(f, cx, cy, counts, radii, symbol=None, er=8, core=22, outer=True, size=24):
    """A shell model: dashed rings with `counts` electrons, the outermost ones orange."""
    for i, c in enumerate(counts):
        rr = radii[i]
        f.add(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{rr:g}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 5"/>')
        for k in range(c):
            a = -math.pi / 2 + 2 * math.pi * k / c + (0.4 if i % 2 else 0)
            f.circle(cx + rr * math.cos(a), cy + rr * math.sin(a), er, HEAT if outer and i == len(counts) - 1 else COLD, INK, 1.5)
    f.circle(cx, cy, core, SAND_LIGHT, INK, 2.5)
    if symbol: f.tex(cx, cy, symbol, "middle", size=size, w=core * 2 + 30)


def hero():
    f = H.hero("ke14-hero", "Kuvitus: alkuaineiden jaksollisen järjestelmän ruudukko, josta yksi ruutu on suurennettu. Suurennuksessa "
               "on atomin kuorimalli, jossa elektronit ovat kolmella kuorella. Suurennos ei ole mittakaavassa.")
    x0, y0, cw, ch = 60, 130, 70, 90
    sx, sy = x0, y0 + 2 * ch
    f.line(sx + 30, sy, 910, 90, MUTED, 2.5, "8 8"); f.line(sx + 30, sy + ch, 910, 510, MUTED, 2.5, "8 8")
    for j, row in enumerate(ROWS):
        for i, s in enumerate(row):
            if not s: continue
            f.rect(x0 + cw * i + 4, y0 + ch * j + 4, cw - 8, ch - 8, FILL[CLASS[s]], INK, 2.5, 10)
            f.circle(x0 + cw * i + cw / 2, y0 + ch * j + ch / 2, 10, INK)
    f.rect(sx - 2, sy - 2, cw + 4, ch + 4, "none", HOT, 7, 12)
    f.circle(910, 300, 215, WHITE, HOT, 6)
    for i, c in enumerate((2, 8, 1)):
        rr = (80, 128, 178)[i]
        f.add(f'<circle cx="910" cy="300" r="{rr}" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 7"/>')
        for k in range(c):
            a = -math.pi / 2 + 2 * math.pi * k / c + (0.4 if i % 2 else 0)
            f.circle(910 + rr * math.cos(a), 300 + rr * math.sin(a), 15, HEAT if i == 2 else COLD, INK, 2)
    f.circle(910, 300, 40, SAND, INK, 3)
    return f.svg()


def ruutu():
    f = Fig("ke14-ruutu", 264, "Natriumin ruutu jaksollisesta järjestelmästä: ylhäällä järjestysluku 11, keskellä merkki Na, sen alla nimi natrium "
            "ja alimpana atomimassa 22,99. Jokaisen kohdan vieressä on sen nimi.")
    f.rect(40, 12, 220, 240, WHITE, INK, 3, 14)
    f.tex(150, 44, "11", "middle", size=34, w=100)
    f.tex(150, 108, r"\mathrm{Na}", "middle", size=64, w=180)
    f.tex(150, 176, r"\text{natrium}", "middle", size=30, w=190)
    f.tex(150, 220, r"22{,}99", "middle", size=30, w=150)
    for y, name in ((44, r"\text{järjestysluku } Z"), (108, r"\text{merkki}"), (176, r"\text{nimi}"), (220, r"\text{atomimassa}")):
        f.line(235, y, 320, y, MUTED, 2)
        f.circle(235, y, 4, INK)
        f.tex(332, y, name, "start", w=260)
    return f.svg()


def jaksot():
    f = Fig("ke14-jaksot", 374, "Jaksollisen järjestelmän pääryhmät, alkuaineet 1–20. Vaakarivit ovat jaksoja 1–4 ja pystysarakkeet ryhmiä "
            "1, 2 ja 13–18. Ryhmän 1 sarake on kehystetty paksulla yhtenäisellä viivalla ja jakson 3 rivi katkoviivalla.")
    pos = grid(f, 70, 66, 62, 56)
    f.rect(70, 66, 62, 56 * 4, "none", HOT, 6, 8)
    f.add(f'<rect x="68" y="{66 + 112}" width="{62 * 8 + 4}" height="56" fill="none" stroke="{COLD}" stroke-width="6" stroke-dasharray="14 8"/>')
    f.tex(70, 318, r"\text{ryhmä 1: yhtenäinen kehys}", "start", HOT, w=420)
    f.tex(70, 354, r"\text{jakso 3: katkoviiva}", "start", COLD, w=420)
    return f.svg()


def ryhma1():
    f = Fig("ke14-ryhma1", 300, "Ryhmän 1 alkuaineiden litiumin, natriumin ja kaliumin kuorimallit, ei mittakaavassa. Kuorilla on 2 ja 1, "
            "2, 8 ja 1 sekä 2, 8, 8 ja 1 elektronia. Uloimmalla kuorella on jokaisessa yksi oranssi elektroni.")
    for cx, sym, counts, radii in ((100, "Li", (2, 1), (36, 62)), (290, "Na", (2, 8, 1), (34, 58, 82)), (490, "K", (2, 8, 8, 1), (30, 52, 74, 96))):
        shells(f, cx, 130, counts, radii, r"\mathrm{%s}" % sym, er=8, core=20)
    for cx, txt in ((100, "2,\\ 1"), (290, "2,\\ 8,\\ 1"), (490, "2,\\ 8,\\ 8,\\ 1")):
        f.tex(cx, 265, txt, "middle", w=170)
    return f.svg()


def ulkoelektronit():
    f = Fig("ke14-ulko", 380, "Jakson 3 alkuaineet ryhmittäin, ja jokaisen ympärillä sen ulkoelektronit pisteinä: Na 1, Mg 2, Al 3, Si 4, P 5, "
            "S 6, Cl 7 ja Ar 8. Ryhmän numero on kunkin ruudun yläpuolella.")
    els = ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar")
    for i, (s, g) in enumerate(zip(els, GROUPS)):
        x, y = 80 + 148 * (i % 4), 100 + 190 * (i // 4)
        f.tex(x, y - 74, r"\text{ryhmä }" + str(g), "middle", MUTED, w=140)
        f.circle(x, y, 30, SAND_LIGHT, INK, 2.5)
        f.tex(x, y, r"\mathrm{%s}" % s, "middle", w=70)
        for k in range(i + 1):
            a = -math.pi / 2 + 2 * math.pi * k / (i + 1)
            f.circle(x + 46 * math.cos(a), y + 46 * math.sin(a), 8, HEAT, INK, 1.5)
        f.tex(x, y + 72, str(i + 1), "middle", w=50)
    f.line(20, 190, 580, 190, RULE, 2, "6 6")
    return f.svg()


def luokat():
    f = Fig("ke14-luokat", 452, "Alkuaineet 1–20 luokiteltuina. Kunkin ruudun alarivillä m tarkoittaa metallia, e epämetallia ja p puolimetallia: metalleja "
            "ovat Li, Be, Na, Mg, Al, K ja Ca, puolimetalleja B ja Si ja epämetalleja muut. Paksu porrasviiva kulkee boorin vasemmalta puolelta ja "
            "alta sekä piin vasemmalta puolelta ja alta.")
    grid(f, 70, 66, 62, 70, lambda s: FILL[CLASS[s]], sub=lambda s: r"\text{%s}" % CLASS[s])
    f.path(stair_path(70, 66, 62, 70), stroke=COLD, w=7)
    for x, y, key, name in ((70, 366, "m", "m = metalli"), (330, 366, "e", "e = epämetalli"), (70, 410, "p", "p = puolimetalli")):
        f.rect(x, y, 28, 28, FILL[key], INK, 2, 4)
        f.tex(x + 36, y + 14, r"\text{%s}" % name, "start", size=24, w=220)
    f.line(330, 424, 368, 424, COLD, 7)
    f.tex(376, 424, r"\text{porrasviiva}", "start", size=24, w=200)
    return f.svg()


def ionit():
    f = Fig("ke14-ionit", 356, "Ryhmän tyypillinen ionin varaus: ryhmässä 1 plus 1, ryhmässä 2 plus 2, ryhmässä 13 alumiinilla plus 3, ryhmässä 16 miinus 2 ja "
            "ryhmässä 17 miinus 1. Ryhmän 18 jalokaasut eivät tavallisesti muodosta ioneja.")
    for i, (g, q, ex) in enumerate(((1, "1+", "Na^+"), (2, "2+", "Mg^{2+}"), (13, "3+", "Al^{3+}"), (16, "2-", "O^{2-}"), (17, "1-", "Cl^-"), (18, "0", "Ne"))):
        x = 60 + 96 * i
        f.tex(x, 40, r"\text{ryhmä}", "middle", MUTED, w=90)
        f.tex(x, 72, str(g), "middle", size=30, w=60)
        f.rect(x - 40, 100, 80, 100, COLD_LIGHT if q.endswith("-") else SAND_LIGHT if q.endswith("+") else ALUMINIUM, INK, 2.5, 8)
        f.tex(x, 150, q, "middle", size=34, w=76)
        f.tex(x, 232, r"\mathrm{%s}" % ex, "middle", size=28, w=90)
    f.tex(300, 290, r"\text{luovuttaa elektroneja: +, vastaanottaa: −}", "middle", w=580)
    f.tex(300, 330, r"\text{ryhmän 13 varaus koskee alumiinia, ei booria}", "middle", MUTED, w=580)
    return f.svg()


def reaktiivisuus():
    f = Fig("ke14-reakt", 440, "Reaktiivisuus ryhmässä. Alkalimetalleilla (Li, Na, K, Rb, Cs) reaktiivisuus kasvaa alaspäin, halogeeneilla "
            "(F, Cl, Br, I) se pienenee alaspäin. Nuoli osoittaa kasvavan reaktiivisuuden suunnan.")
    for x, syms, title in ((140, ("Li", "Na", "K", "Rb", "Cs"), "alkalimetallit"), (440, ("F", "Cl", "Br", "I"), "halogeenit")):
        f.tex(x, 26, r"\text{%s}" % title, "middle", w=240)
        for j, s in enumerate(syms):
            y = 60 + 70 * j
            f.rect(x - 36, y, 72, 56, WHITE, INK, 2.5, 8)
            f.tex(x, y + 28, r"\mathrm{%s}" % s, "middle", size=28, w=66)
    f.block_arrow(240, 70, 240, 380, HEAT, 22, 48, 40)
    f.block_arrow(540, 320, 540, 70, HEAT, 22, 48, 40)
    f.tex(140, 420, r"\text{kasvaa alaspäin}", "middle", w=260)
    f.tex(440, 366, r"\text{kasvaa ylöspäin}", "middle", w=240)
    return f.svg()


def kytkenta():
    f = Fig("ke14-kytkenta", 360, "Johtavuuskokeen kytkentä: paristo, vastus, LED ja näytekohta sarjassa. Näytekohdassa kaksi johdinta koskettaa "
            "tutkittavaa kappaletta. LED on kytketty oikein päin.")
    f.path("M100,90 H250 M350,90 H470 V150 M470,194 V270 H360 M240,270 H100 V220 M100,150 V90", stroke=INK, w=4)
    f.rect(70, 150, 60, 70, SAND, INK, 2.5, 6)
    f.line(84, 164, 116, 164, INK, 3); f.line(92, 204, 108, 204, INK, 7)
    f.tex(60, 120, r"+", "end", w=30)
    f.rect(250, 70, 100, 40, WHITE, INK, 2.5, 4)
    f.tex(300, 40, r"\text{vastus}", "middle", w=140)
    f.path("M448,150 H492 L470,190 Z", GOOD_LIGHT, INK, 2.5)
    f.line(448, 194, 492, 194, INK, 4)
    f.arrow(495, 160, 525, 140, INK, 3, 12); f.arrow(495, 185, 525, 165, INK, 3, 12)
    f.tex(520, 215, r"\text{LED}", "middle", w=80)
    f.rect(244, 242, 112, 56, IRON, INK, 2.5, 10)
    f.circle(240, 270, 8, INK); f.circle(360, 270, 8, INK)
    f.tex(300, 328, r"\text{tutkittava näyte}", "middle", w=280)
    f.tex(144, 186, r"\text{paristo}", "start", w=110)
    return f.svg()


# --- task figures ---

def t_ruutu():
    f = Fig("ke14-tr", 300, "Yksi ruutu jaksollisesta järjestelmästä: ylhäällä 35, keskellä merkki Br, sen alla nimi bromi ja alimpana 79,90.")
    f.rect(190, 14, 220, 270, WHITE, INK, 3, 14)
    f.tex(300, 58, "35", "middle", size=34, w=100)
    f.tex(300, 128, r"\mathrm{Br}", "middle", size=64, w=180)
    f.tex(300, 200, r"\text{bromi}", "middle", size=30, w=190)
    f.tex(300, 250, r"79{,}90", "middle", size=30, w=150)
    return f.svg()


def blank_table(fid, height, label, marks, extra=None):
    f = Fig(fid, height, label)
    pos = grid(f, 70, 66, 62, 56, label=lambda s: "")
    for s, m in marks.items():
        x, y = pos[s]
        f.rect(x + 2, y + 2, 58, 52, SAND_LIGHT, HOT, 4, 6)
        f.tex(x + 31, y + 28, r"\text{%s}" % m, "middle", size=28, w=50)
    if extra: extra(f)
    return f.svg()


def t_paikka():
    return blank_table("ke14-tp", 320, "Tyhjä jaksollisen järjestelmän pääryhmien ruudukko, jossa on jaksot 1–4 ja ryhmät 1, 2 ja 13–18. "
                       "Yksi ruutu on merkitty kirjaimella X: se on kolmannella rivillä ryhmän 16 sarakkeessa.", {"S": "X"})


def t_portaat():
    def stairs(f):
        f.path(stair_path(70, 66, 62, 56), stroke=COLD, w=7)
        f.tex(400, 312, r"\text{paksu porrasviiva}", "start", COLD, w=200)
    return blank_table("ke14-tpo", 340, "Pääryhmien ruudukko, jossa paksu porrasviiva kulkee boorin kohdan vasemmalta puolelta ja alta sekä piin kohdan vasemmalta puolelta ja alta. Kirjain A on "
                       "ryhmässä 2 jaksossa 3, B ryhmässä 16 jaksossa 2 ja C ryhmässä 13 jaksossa 3.", {"Mg": "A", "O": "B", "Al": "C"}, stairs)


def t_kuori_pii():
    f = Fig("ke14-tk", 280, "Neutraalin atomin kuorimalli, ei mittakaavassa: sisimmällä kuorella kaksi, seuraavalla kahdeksan ja uloimmalla neljä elektronia.")
    shells(f, 300, 140, (2, 8, 4), (55, 90, 125), er=10, core=32)
    return f.svg()


def t_kuori_fluori():
    f = Fig("ke14-tf", 240, "Neutraalin atomin kuorimalli, ei mittakaavassa: sisimmällä kuorella kaksi ja ulommalla seitsemän elektronia.")
    shells(f, 300, 120, (2, 7), (55, 100), er=10, core=32)
    return f.svg()


def t_johtavuus():
    f = Fig("ke14-tj", 376, "Neljän näytteen johtavuuskoe: näyte A on kiiltävä, harmaa ja LED palaa, näyte B on keltainen ja hauras ja LED ei pala, "
            "näyte C on musta ja hauras ja LED palaa, näyte D on punaruskea ja kiiltävä ja LED palaa.")
    rows = (("A", "kiiltävä, harmaa", ALUMINIUM, True), ("B", "keltainen, hauras", SAND_LIGHT, False),
            ("C", "musta, hauras", INK, True), ("D", "punaruskea, kiiltävä", COPPER, True))
    f.tex(60, 26, r"\text{näyte}", "middle", MUTED, w=100)
    f.tex(310, 26, r"\text{ulkonäkö}", "middle", MUTED, w=220)
    f.tex(495, 26, r"\text{LED}", "middle", MUTED, w=90)
    for i, (name, look, col, lit) in enumerate(rows):
        y = 90 + 82 * i
        f.line(20, y - 38, 580, y - 38, RULE, 2)
        f.tex(60, y, name, "middle", size=30, w=50)
        f.rect(110, y - 22, 66, 44, col, INK, 2.5, 8)
        f.tex(196, y, r"\text{%s}" % look, "start", w=250)
        f.circle(450, y, 17, HEAT if lit else WHITE, INK, 3)
        if lit:
            for k in range(6):
                a = 2 * math.pi * k / 6
                f.line(450 + 23 * math.cos(a), y + 23 * math.sin(a), 450 + 32 * math.cos(a), y + 32 * math.sin(a), HEAT, 4)
        f.tex(488, y, r"\text{%s}" % ("palaa" if lit else "ei pala"), "start", w=100)
    return f.svg()


def t_naapurit():
    f = Fig("ke14-tn", 340, "Jaksollisen järjestelmän osa: keskellä ruutu, jossa on kysymysmerkki. Sen yläpuolella on rikki (16), alapuolella telluuri "
            "(52), vasemmalla arseeni (33) ja oikealla bromi (35). Keskiruutu on ryhmien 15, 16 ja 17 keskimmäisessä sarakkeessa jaksossa 4.")
    for i, g in enumerate((15, 16, 17)):
        f.tex(190 + 110 * i, 22, r"\text{ryhmä }%d" % g, "middle", MUTED, w=110)
    for j, p in enumerate((3, 4, 5)):
        f.tex(90, 86 + 96 * j, r"\text{jakso }%d" % p, "middle", MUTED, w=100)
    def cell(i, j, z, s):
        x, y = 140 + 110 * i, 42 + 96 * j
        f.rect(x, y, 100, 88, WHITE if s else SAND_LIGHT, INK if s else HOT, 2.5 if s else 5, 8)
        if s:
            f.tex(x + 50, y + 22, str(z), "middle", MUTED, w=80)
            f.tex(x + 50, y + 60, r"\mathrm{%s}" % s, "middle", size=34, w=90)
        else:
            f.tex(x + 50, y + 44, "?", "middle", size=44, w=60)
    cell(1, 0, 16, "S"); cell(0, 1, 33, "As"); cell(1, 1, 0, ""); cell(2, 1, 35, "Br"); cell(1, 2, 52, "Te")
    return f.svg()


def t_sulamis():
    f = Fig("ke14-ts", 436, "Pylväskaavio alkalimetallien sulamispisteistä celsiusasteina: litium noin 181, natrium noin 98, kalium noin 64 ja "
            "rubidium noin 39 astetta. Cesiumin kohdalla on kysymysmerkki.")
    base, top, vmax = 330, 50, 200
    Y = lambda v: base - v / vmax * (base - top)
    for v in (0, 50, 100, 150, 200):
        f.line(90, Y(v), 560, Y(v), RULE_LIGHT, 1.5)
        f.tex(78, Y(v), str(v), "end", w=60)
    f.line(90, top - 20, 90, base, INK, 2.5); f.line(90, base, 560, base, INK, 2.5)
    for i, (s, v) in enumerate((("Li", 181), ("Na", 98), ("K", 64), ("Rb", 39), ("Cs", None))):
        x = 140 + 90 * i
        if v: f.rect(x - 24, Y(v), 48, base - Y(v), COLD_LIGHT, INK, 2.5)
        else: f.tex(x, Y(20), "?", "middle", size=36, w=50)
        f.tex(x, base + 26, r"\mathrm{%s}" % s, "middle", w=70)
    f.tex(100, 22, r"\text{sulamispiste } (^\circ\mathrm{C})", "start", w=300)
    f.tex(300, 410, r"\text{Lähde: Python-kirjaston mendeleev alkuainetiedot}", "middle", MUTED, w=580)
    return f.svg()


FIGURES = {"hero": hero, "ruutu": ruutu, "jaksot": jaksot, "ryhma1": ryhma1, "ulkoelektronit": ulkoelektronit, "luokat": luokat,
           "ionit": ionit, "reaktiivisuus": reaktiivisuus, "kytkenta": kytkenta,
           "t-ruutu": t_ruutu, "t-paikka": t_paikka, "t-portaat": t_portaat, "t-kuori-pii": t_kuori_pii,
           "t-kuori-fluori": t_kuori_fluori, "t-johtavuus": t_johtavuus, "t-naapurit": t_naapurit, "t-sulamis": t_sulamis}
