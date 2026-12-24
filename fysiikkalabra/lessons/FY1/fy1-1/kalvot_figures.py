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
    """The page's opening illustration in two rows (the galaxy below), so it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    again = re.sub(r'(id="|url\(#|href="#)', r'\1b-', body)   # the second copy gets ids of its own
    return (f'<svg data-style="house" viewBox="0 0 600 615" role="img" {label}><rect width="600" height="615" fill="#f6f1e6"/>'
            f'<svg x="0" y="10" width="600" height="232" viewBox="6 150 783 300">{body}</svg>'
            f'<svg x="120" y="245" width="360" height="360" viewBox="788 106 388 388">{again}</svg></svg>')


def cycle():
    f = Fig("kal-cycle", 580, "Tutkimuksen kierros: havainto, kysymys, malli, ennuste ja koe. Koe tukee mallia tai pakottaa muuttamaan sitä.", size=34)
    names = ["havainto", "kysymys", "malli", "ennuste", "koe"]
    for k, name in enumerate(names):
        y = 16 + k * 118
        f.rect(70, y, 300, 76, COLD_LIGHT if name == "malli" else "none", COLD, 3, 14)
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
    f.arrow(x, 560, x, 4, INK, 3, 16)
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
    f = Fig("kal-matter", 640, "Aineen rakenne ylhäältä alas, ei mittakaavassa: vesimolekyyli, atomi, ydin, protoni ja neutroni sekä kvarkki. Elektroni on erillinen haara suoraan atomista.", size=32)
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
    f.tex(340, 618, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 320)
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
    f.line(cx, cy - 10, cx, cy - 38, INK, 2.5)
    f.tex(cx, cy - 58, r"\text{ydin} \approx \text{herne}", "middle", INK, 32, 230, True)
    f.tex(cx, cy + 60, r"\text{atomi} \approx \text{stadion}", "middle", INK, 32, 270, True)
    f.line(cx - 290, 380, cx + 290, 380, INK, 2.5)
    for x in (cx - 290, cx + 290): f.line(x, 368, x, 392, INK, 2.5)
    f.tex(cx, 404, r"\approx 200\,\text{m}", "middle", INK, 32, 220)
    f.tex(cx, 448, r"\text{herne piirretty liian suureksi}", "middle", MUTED, 30, 520)
    return f.svg()


def address():
    f = Fig("kal-address", 560, "Maan osoite sisäkkäisinä laatikoina, ei mittakaavassa: havaittava maailmankaikkeus, Virgon superjoukko, Paikallinen ryhmä, "
            "Linnunrata, planeettojen alue sekä Maa ja Kuu.", size=30)
    levels = [("havaittava maailmankaikkeus", "10^{27}", "none"), ("Virgon superjoukko", "10^{24}", GLASS), ("Paikallinen ryhmä", "10^{23}", COLD_LIGHT),
              ("Linnunrata", "10^{21}", ICE), ("planeettojen alue", "10^{13}", HEAT_LIGHT), ("Maa ja Kuu", "10^{9}", GOOD_LIGHT)]
    step = 88
    for i, (name, size, col) in enumerate(levels):
        x0, y0 = 4 + i * 9, 6 + i * step
        x1, y1 = 596 - i * 9, 554 - i * 4
        f.rect(x0, y0, x1 - x0, y1 - y0, col, HEAT if i == 4 else COLD, 2.5, 12)
        f.tex(x0 + 18, y0 + 44, rf"\text{{{name}}}", "start", INK, 30, 430)
        f.tex(x1 - 18, y0 + 44, size + r"\,\text{m}", "end", MUTED, 30)
    return f.svg()


def objects():
    f = Fig("kal-objects", 600, "Tähtitieteellisiä kohteita pienimmästä suurimpaan: neutronitähti, Maa, Aurinko, musta aukko, Orionin sumu ja Linnunrata. Kuvakkeet eivät ole mittakaavassa.", size=32)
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
    f.tex(300, 578, r"\text{kuvakkeet eivät ole mittakaavassa}", "middle", MUTED, 30, 560)
    return f.svg()


def forces():
    page = _page()
    f = Fig("kal-forces", 560, "Neljä perusvuorovaikutusta: gravitaatio, sähkömagneettinen, vahva ja heikko vuorovaikutus, esimerkkikuvineen.", size=34)
    for x, y, name in ((0, 0, "gravitaatio"), (300, 0, "sähkömagneettinen"), (0, 285, "vahva"), (300, 285, "heikko")):
        f.rect(x + 4, y + 4, 292, 271, "none", COLD, 2, 14)
        f.tex(x + 150, y + 36, rf"\text{{{name}}}", "middle", INK, 30, 290)
    # gravitation: the Sun pulls the Earth
    f.add(f'<ellipse cx="135" cy="160" rx="100" ry="58" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="7 6"/>')
    f.circle(135, 160, 26, HEAT_LIGHT, HEAT, 3); f.circle(235, 160, 14, WATER, INK, 2.5)
    f.arrow(235, 160, 172, 160, HOT, 6, 18); f.circle(235, 160, 6, HOT, WHITE, 1.5)
    f.tex(195, 190, r"\overline{F}", "middle", HOT, 34, 40)
    f.tex(150, 250, r"\text{Maa ja Aurinko}", "middle", MUTED, 28, 290)
    # electromagnetic
    f.circle(385, 150, 28, HOT, INK, 2.5); f.tex(385, 150, "+", "middle", WHITE, 34, 40)
    f.circle(520, 150, 17, COLD, INK, 2.5); f.tex(520, 148, "-", "middle", WHITE, 30, 30)
    f.arrow(504, 150, 466, 150, HOT, 6, 18); f.arrow(412, 150, 450, 150, HOT, 6, 18)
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
    f.tex(554, 374, r"\text{e}^-", "start", INK, 28, 36)
    f.add(f'<line x1="488" y1="446" x2="530" y2="476" stroke="{MUTED}" stroke-width="3" stroke-dasharray="6 5"/>')
    f.tex(552, 486, r"\bar{\nu}", "middle", MUTED, 30, 36)
    f.tex(450, 525, r"\beta^{-}\text{-hajoaminen}", "middle", MUTED, 28, 290)
    return f.svg()


FIGURES = {"title": title, "cycle": cycle, "axis": axis, "matter": matter, "stadium": stadium, "address": address, "objects": objects, "forces": forces}


# --- figures for slides that had only text (teacher 2026-12-23: at most two slides without a picture per chapter)
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, GOOD, GOOD_LIGHT, RULE, IRON, ALUMINIUM, SAND_LIGHT


def _t(f, x, y, s, col=INK, size=34, w=300, anchor="middle"):
    """Plain words as a label."""
    f.tex(x, y, r"\text{%s}" % s, anchor, col, size, w)


def _m(f, x, y, tex, col=INK, size=34, w=300, anchor="middle"):
    f.tex(x, y, tex, anchor, col, size, w)


def _watch(f, x, y, r=50, deg=120):
    import math
    f.circle(x, y, r, WHITE, INK, 4); f.rect(x - 9, y - r - 16, 18, 14, INK, None, 0, 3)
    f.line(x, y, x, y - r + 12, INK, 4)
    f.line(x, y, x + (r - 16) * math.sin(math.radians(deg)), y - (r - 16) * math.cos(math.radians(deg)), HEAT, 4)
    f.circle(x, y, 5, INK)


def _dots(f, y, lo, hi, values, col=COLD, step=None, fmt=None, x0=40, x1=560, r=11):
    """A value axis from lo to hi with one dot per value; X is returned for more marks."""
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.arrow(x0 - 20, y, x1 + 30, y, INK, 4, 16)
    if step:
        v = lo
        while v <= hi + 1e-9:
            f.line(X(v), y - 8, X(v), y + 8, INK, 3)
            _m(f, X(v), y + 40, (fmt or "{:g}").format(v).replace(".", "{,}"), INK, 30, 100)
            v += step
    seen = {}
    for v in values:
        k = seen.get(round(v, 3), 0); seen[round(v, 3)] = k + 1
        f.circle(X(v), y - 2 * r * k - r, r, col, WHITE, 2)
    return X


def _ruler(f, x, y, w, n, h=46, labels=()):
    f.rect(x, y, w, h, SAND_LIGHT, INK, 3, 4)
    for i in range(n + 1):
        xi = x + i * w / n
        f.line(xi, y, xi, y + (h * 0.55 if i % 5 == 0 else h * 0.32), INK, 2)
    for frac, s in labels:
        _m(f, x + frac * w, y + h + 30, s, INK, 30, 200)


def powers():
    f = Fig("kal-pow", 480, "Kaksi pientä pituutta kymmenpotenssimuodossa: protonin halkaisija 1,7·10⁻¹⁵ m ja Planckin pituus 1,6·10⁻³⁵ m. Ei mittakaavassa.", size=34)
    f.circle(300, 90, 62, HEAT_LIGHT, HEAT, 4)
    _t(f, 300, 190, "protoni")
    _m(f, 300, 240, r"1{,}7\cdot10^{-15}\,\text{m}", INK, 40, 420)
    f.circle(300, 310, 7, INK)
    _t(f, 300, 356, "Planckin pituus (laskettu)", INK, 34, 560)
    _m(f, 300, 408, r"1{,}6\cdot10^{-35}\,\text{m}", INK, 40, 420)
    _t(f, 300, 456, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def bigaxis():
    f = Fig("kal-big", 280, "Kymmenpotenssien akseli kohdasta 10⁴ m kohtaan 10⁷ m, ja piste 4,2·10⁵ m.", size=34)
    X = lambda e: 60 + (e - 4) * 160
    f.arrow(30, 170, 585, 170, INK, 5, 18)
    for e in (4, 5, 6, 7):
        f.line(X(e), 156, X(e), 184, INK, 4); _m(f, X(e), 226, rf"10^{{{e}}}\,\text{{m}}", INK, 34, 150)
    x = X(5.623)
    f.add('<g class="f" data-f="g1">')
    f.circle(x, 170, 14, HEAT, WHITE, 3)
    _m(f, x, 100, r"4{,}2\cdot10^{5}\,\text{m}", HEAT, 36, 320)
    f.add("</g>")
    return f.svg()


def atom():
    f = Fig("kal-atom", 460, "Vetyatomi ja protoni kaaviona: atomin halkaisija noin 1,1·10⁻¹⁰ m, protonin noin 1,7·10⁻¹⁵ m. Ei mittakaavassa.", size=34)
    f.circle(200, 210, 170, COLD_LIGHT, COLD, 4)
    f.circle(200, 210, 9, HEAT)
    f.circle(470, 210, 80, HEAT_LIGHT, HEAT, 4)
    f.line(207, 204, 420, 148, MUTED, 3, "8 6"); f.line(207, 216, 420, 272, MUTED, 3, "8 6")
    _t(f, 200, 416, "vetyatomi"); _t(f, 470, 330, "protoni", INK, 34, 200)
    _t(f, 450, 438, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def lightyear():
    f = Fig("kal-ly", 460, "Tähti neljän valovuoden päässä Maasta; valo kulkee matkan neljässä vuodessa.", size=34)
    f.circle(80, 200, 36, COLD, WHITE, 3)
    f.path("M520,150 l14,36 h38 l-30,23 l12,37 l-34,-22 l-34,22 l12,-37 l-30,-23 h38 Z", HEAT, INK, 3)
    f.arrow(500, 200, 130, 200, HEAT, 5, 22)
    _t(f, 80, 280, "Maa", INK, 34, 140); _t(f, 520, 290, "tähti", INK, 34, 140)
    f.line(80, 340, 520, 340, INK, 4); f.line(80, 326, 80, 354, INK, 4); f.line(520, 326, 520, 354, INK, 4)
    _m(f, 300, 386, r"4\ \text{valovuotta}", INK, 36, 340)
    _t(f, 310, 160, "valo", HEAT, 34, 140)
    _t(f, 300, 436, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def sunearth():
    f = Fig("kal-grav", 440, "Aurinko ja Maa: gravitaatio vetää kumpaakin toisiaan kohti yhtä suurella voimalla.", size=34)
    f.circle(140, 210, 110, HEAT_LIGHT, HEAT, 4)
    f.circle(490, 210, 42, COLD, INK, 3)
    f.arrow(140, 210, 300, 210, INK, 7, 24); f.arrow(490, 210, 330, 210, INK, 7, 24); f.circle(140, 210, 10, INK); f.circle(490, 210, 10, WHITE, INK, 3)
    _t(f, 140, 360, "Aurinko"); _t(f, 490, 290, "Maa", INK, 34, 140)
    _t(f, 350, 160, "gravitaatio", INK, 34, 220)
    _t(f, 300, 416, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


FIGURES.update({"powers": powers, "bigaxis": bigaxis, "atom": atom, "lightyear": lightyear, "sunearth": sunearth})


def _step(f, key, draw):
    """Draw inside a group that appears together with the blocks of the same step ("f": key)."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")



# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
