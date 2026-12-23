"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Icons of particles come from the page's figures.py; values are the page's."""
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, GLASS, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, ALUMINIUM, GOOD, GOOD_LIGHT, WATER, ICE, n


def _page():
    spec = importlib.util.spec_from_file_location("fy11_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The page's opening illustration without the empty paper above and below, so it fills the title slide."""
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 150 1200 300"', _page().hero(), count=1)


def cycle():
    f = Fig("kal-cycle", 580, "Tutkimuksen kierros: havainto, kysymys, malli, ennuste ja koe. Koe tukee mallia tai pakottaa muuttamaan sitä.", size=34)
    names = ["havainto", "kysymys", "malli", "ennuste", "koe"]
    for k, name in enumerate(names):
        y = 16 + k * 118
        f.rect(70, y, 300, 76, COLD_LIGHT if name == "malli" else WHITE, COLD, 3, 14)
        f.tex(220, y + 40, rf"\text{{{name}}}", "middle", INK, 34)
        if k < 4: f.arrow(220, y + 80, 220, y + 114, INK, 4, 14)
    top, bot = 16 + 2 * 118 + 38, 16 + 4 * 118 + 38
    f.line(372, bot, 440, bot, HEAT, 4); f.line(440, bot, 440, top, HEAT, 4); f.arrow(440, top, 376, top, HEAT, 4, 14)
    f.tex(462, (top + bot) / 2 - 24, r"\text{muuta}", "start", HEAT, 34)
    f.tex(462, (top + bot) / 2 + 24, r"\text{mallia}", "start", HEAT, 34)
    return f.svg()


def axis():
    f = Fig("kal-axis", 604, "Pystyakseli kymmenpotensseina: protoni 10 potenssiin −15 metriä, vetyatomi −10, ihminen 0, Maa 7, Linnunrata 21 ja havaittava maailmankaikkeus 27.", size=32)
    x = 130
    Y = lambda e: 540 - (e + 15) * 12
    f.arrow(x, 560, x, 22, INK, 3, 16)
    for e, name, size in ((-15, "protoni", "10^{-15}"), (-10, "vetyatomi", "10^{-10}"), (0, "ihminen", "10^{0}"), (7, "Maa", "10^{7}"),
                          (21, "Linnunrata", "10^{21}"), (27, "havaittava maailmankaikkeus", "10^{27}")):
        y = Y(e)
        f.line(x - 12, y, x + 12, y, INK, 3); f.circle(x, y, 8, COLD, WHITE, 2)
        f.tex(x - 22, y, size, "end", MUTED, 32)
        f.tex(x + 26, y, rf"\text{{{name}}}", "start", INK, 32, 450)
    f.tex(x, 586, r"d\ (\text{m})", "middle", INK, 30, 120)
    return f.svg()


def matter():
    page = _page()
    f = Fig("kal-matter", 600, "Aineen rakenne ylhäältä alas, ei mittakaavassa: vesimolekyyli, atomi, ydin, protoni ja neutroni sekä kvarkki. Elektroni on erillinen haara suoraan atomista.", size=32)
    xi, ys = 70, [62, 180, 298, 416, 534]
    for y in ys[:-1]:
        f.arrow(xi, y + 45, xi, y + 72, MUTED, 3, 12)
    # the electron is not part of a proton: its own branch from the atom
    f.line(xi - 44, ys[1], 8, ys[1], COLD, 3); f.line(8, ys[1], 8, ys[4], COLD, 3); f.arrow(8, ys[4], xi - 45, ys[4], COLD, 3, 12)
    y = ys[0]
    for sg in (-1, 1): f.circle(xi + sg * 27, y + 16, 17, WHITE, INK, 2.5)
    f.circle(xi, y - 4, 27, HOT, INK, 2.5)
    y = ys[1]
    f.circle(xi, y, 42, COLD_LIGHT, COLD, 3); f.circle(xi, y, 6, HOT, WHITE, 2)
    f.circle(xi + 30, y - 17, 6, COLD, WHITE, 2); f.circle(xi - 25, y + 21, 6, COLD, WHITE, 2)
    page._nucleus(f, xi, ys[2], 40)
    page._proton(f, xi, ys[3], 40)
    f.circle(xi, ys[4], 9, HOT, WHITE, 2); f.circle(xi - 32, ys[4], 9, COLD, WHITE, 2)
    rows = [("vesimolekyyli", r"3\cdot10^{-10}\,\text{m}"), ("atomi", r"10^{-10}\,\text{m}"), ("ydin", r"10^{-15}\text{–}10^{-14}\,\text{m}"),
            ("protoni, neutroni", r"10^{-15}\,\text{m}"), ("elektroni, kvarkki", r"{<}\,10^{-18}\,\text{m}")]
    for (name, size), y in zip(rows, ys):
        f.tex(150, y - 20, rf"\text{{{name}}}", "start", INK, 32)
        f.tex(150, y + 24, size, "start", COLD, 32, 440)
    return f.svg()


def stadium():
    f = Fig("kal-stadium", 470, "Vertaus: jos atomi olisi jalkapallostadionin kokoinen, ydin olisi keskellä herneen kokoinen. Herne on piirretty liian suureksi.", size=32)
    cx, cy = 300, 190
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="290" ry="155" fill="{ALUMINIUM}" stroke="{INK}" stroke-width="3"/>')
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="122" fill="{GOOD_LIGHT}" stroke="{GOOD}" stroke-width="2.5"/>')
    f.rect(cx - 170, cy - 85, 340, 170, "none", WHITE, 3)
    f.line(cx, cy - 85, cx, cy + 85, WHITE, 3)
    f.add(f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{WHITE}" stroke-width="3"/>')
    f.circle(cx, cy, 8, HOT, WHITE, 2)
    f.line(cx + 6, cy - 6, cx + 76, cy - 46, INK, 2.5)
    f.tex(cx + 84, cy - 56, r"\text{ydin} \approx \text{herne}", "start", INK, 32, 210, True)
    f.tex(cx, cy + 60, r"\text{atomi} \approx \text{stadion}", "middle", INK, 32, 270, True)
    f.line(cx - 290, 380, cx + 290, 380, INK, 2.5)
    for x in (cx - 290, cx + 290): f.line(x, 368, x, 392, INK, 2.5)
    f.tex(cx, 404, r"\approx 200\,\text{m}", "middle", INK, 32, 220)
    f.tex(cx, 448, r"\text{herne piirretty liian suureksi}", "middle", MUTED, 30, 520)
    return f.svg()


def address():
    f = Fig("kal-address", 560, "Maan osoite sisäkkäisinä laatikoina, ei mittakaavassa: havaittava maailmankaikkeus, Virgon superjoukko, Paikallinen ryhmä, "
            "Linnunrata, Aurinkokunta sekä Maa ja Kuu.", size=30)
    levels = [("havaittava maailmankaikkeus", "10^{27}", WHITE), ("Virgon superjoukko", "10^{24}", GLASS), ("Paikallinen ryhmä", "10^{23}", COLD_LIGHT),
              ("Linnunrata", "10^{21}", ICE), ("planeettojen alue", "10^{13}", HEAT_LIGHT), ("Maa ja Kuu", "10^{9}", WHITE)]
    step = 88
    for i, (name, size, col) in enumerate(levels):
        x0, y0 = 4 + i * 9, 6 + i * step
        x1, y1 = 596 - i * 9, 554 - i * 4
        f.rect(x0, y0, x1 - x0, y1 - y0, col, HEAT if i == 4 else COLD, 2.5, 12)
        f.tex(x0 + 18, y0 + 44, rf"\text{{{name}}}", "start", INK, 30, 430)
        f.tex(x1 - 18, y0 + 44, size + r"\,\text{m}", "end", MUTED, 30)
    return f.svg()


def objects():
    f = Fig("kal-objects", 560, "Tähtitieteellisiä kohteita pienimmästä suurimpaan: neutronitähti, Maa, Aurinko, musta aukko, Orionin sumu ja Linnunrata.", size=32)
    rows = [("neutronitähti", r"2\cdot10^{4}"), ("planeetta: Maa", r"1{,}3\cdot10^{7}"), ("tähti: Aurinko", r"1{,}4\cdot10^{9}"),
            ("musta aukko", r"2{,}5\cdot10^{10}"), ("Orionin sumu", r"2\cdot10^{17}"), ("galaksi: Linnunrata", r"10^{21}")]
    for i, (name, size) in enumerate(rows):
        y = 48 + i * 90
        if i % 2 == 0: f.rect(0, y - 44, 600, 88, ICE, None, 0, 12)
        x = 50
        if i == 0: f.circle(x, y, 12, COLD_LIGHT, COLD, 3)
        elif i == 1:
            f.circle(x, y, 20, WATER, INK, 2.5); f.path(f"M{x - 10},{y - 7} L{x + 3},{y - 13} L{x + 9},{y - 3} L{x - 3},{y + 6} Z", GOOD_LIGHT, GOOD, 2)
        elif i == 2: f.circle(x, y, 24, HEAT_LIGHT, HEAT, 3)
        elif i == 3: f.circle(x, y, 27, HEAT_LIGHT, None); f.circle(x, y, 18, INK, None)
        elif i == 4: f.add(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="21" fill="{HOT_LIGHT}"/><ellipse cx="{x + 9}" cy="{y - 5}" rx="20" ry="12" fill="{COLD_LIGHT}"/>')
        else:
            f.add(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="13" fill="{COLD_LIGHT}" stroke="{COLD}" stroke-width="2"/>'); f.circle(x, y, 6, HEAT, None)
        if i == 3:
            f.tex(104, y - 18, rf"\text{{{name}}}", "start", INK, 32, 300)
            f.tex(104, y + 20, r"\text{(Linnunradan)}", "start", MUTED, 28, 340)
        else:
            f.tex(104, y, rf"\text{{{name}}}", "start", INK, 32)
        f.tex(590, y, size + r"\,\text{m}", "end", MUTED, 32, 220)
    return f.svg()


def forces():
    page = _page()
    f = Fig("kal-forces", 560, "Neljä perusvuorovaikutusta: gravitaatio, sähkömagneettinen, vahva ja heikko vuorovaikutus, esimerkkikuvineen.", size=34)
    for x, y, name in ((0, 0, "gravitaatio"), (300, 0, "sähkömagneettinen"), (0, 285, "vahva"), (300, 285, "heikko")):
        f.rect(x + 4, y + 4, 292, 271, WHITE, COLD, 2, 14)
        f.tex(x + 150, y + 36, rf"\text{{{name}}}", "middle", INK, 30, 290)
    # gravitation: the Sun pulls the Earth
    f.add(f'<ellipse cx="135" cy="160" rx="100" ry="58" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="7 6"/>')
    f.circle(135, 160, 26, HEAT_LIGHT, HEAT, 3); f.circle(235, 160, 14, WATER, INK, 2.5)
    f.arrow(218, 160, 170, 160, HOT, 6, 18)
    f.tex(195, 126, r"\overline{F}", "middle", HOT, 34, 40)
    f.tex(150, 250, r"\text{Maa ja Aurinko}", "middle", MUTED, 28, 290)
    # electromagnetic
    f.circle(385, 150, 28, HOT, INK, 2.5); f.tex(385, 150, "+", "middle", WHITE, 34, 40)
    f.circle(520, 150, 17, COLD, INK, 2.5); f.tex(520, 148, "-", "middle", WHITE, 30, 30)
    f.arrow(498, 150, 464, 150, HOT, 6, 18); f.arrow(418, 150, 452, 150, HOT, 6, 18)
    f.tex(450, 250, r"\text{atomi}", "middle", MUTED, 28, 290)
    # strong: a nucleus and a proton with its quarks
    page._nucleus(f, 85, 425, 44)
    page._proton(f, 215, 425, 50)
    f.tex(150, 525, r"\text{ydin ja protoni}", "middle", MUTED, 28, 290)
    # weak: n -> p + e- + antineutrino
    f.circle(355, 430, 26, ALUMINIUM, INK, 2.5); f.tex(355, 430, r"\text{n}", "middle", INK, 30, 40)
    f.arrow(387, 430, 430, 430, INK, 4, 15)
    f.circle(464, 430, 26, HOT, INK, 2.5); f.tex(464, 430, r"\text{p}", "middle", WHITE, 30, 40)
    f.arrow(488, 414, 528, 385, COLD, 4, 15); f.circle(540, 376, 12, COLD, INK, 2)
    f.tex(562, 374, r"\text{e}^-", "start", INK, 28, 36)
    f.add(f'<line x1="488" y1="446" x2="530" y2="476" stroke="{MUTED}" stroke-width="3" stroke-dasharray="6 5"/>')
    f.tex(552, 486, r"\bar{\nu}", "middle", MUTED, 30, 36)
    f.tex(450, 525, r"\beta^{-}\text{-hajoaminen}", "middle", MUTED, 28, 290)
    return f.svg()


FIGURES = {"title": title, "cycle": cycle, "axis": axis, "matter": matter, "stadium": stadium, "address": address, "objects": objects, "forces": forces}
