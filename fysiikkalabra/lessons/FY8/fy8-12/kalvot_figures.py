"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the chapter's figures:
alpha violet, beta blue, gamma orange and wavy; a positive ion red, an electron a small blue dot."""
import importlib.util, math, pathlib, re
from figlib import (Fig, n, INK, MUTED, WHITE, RULE, RULE_LIGHT, PAPER, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, HEAT,
                    HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, SAND, SAND_LIGHT, GOOD_LIGHT, translate)

_spec = importlib.util.spec_from_file_location("fy812_page_figures", pathlib.Path(__file__).with_name("figures.py"))
PAGE = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(PAGE)
photon, ion_pair = PAGE.photon, PAGE.ion_pair
ALPHA, BETA, GAMMA, ION = PAGE.ALPHA, PAGE.BETA, PAGE.GAMMA, PAGE.ION
CONCRETE = "#c9c4bb"


def crop(svg, box):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{box}"', svg, count=1)


def label(svg, contains, x=None, y=None, width=None):
    """Move or widen one label of a copied page figure (the page's figure itself is not touched)."""
    for m in re.finditer(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)".*?</foreignObject>', svg, re.S):
        if contains in m[0]:
            new = m[0]
            for k, old, v in (("x", m[1], x), ("y", m[2], y), ("width", m[3], width)):
                if v is not None: new = new.replace(f' {k}="{old}"', f' {k}="{v}"', 1)
            return svg[:m.start()] + new + svg[m.end():]
    raise ValueError(contains)


def decay():
    """The page's attenuation graph with the half-value label on one line and without the repeated formula."""
    svg = PAGE.vaimeneminen()
    svg = label(svg, "I = I_0", y=-200)
    svg = re.sub(r'<foreignObject x="[\d.-]+" y="-200".*?</foreignObject>', "", svg, count=1, flags=re.S)
    al = translate(r"\text{alumiini}")     # the label as the language being drawn writes it
    y = float(re.search(r'<foreignObject x="[\d.-]+" y="([\d.-]+)"(?:(?!</foreignObject>).)*' + re.escape(al), svg, re.S)[1])
    svg = label(svg, al, y=y - 28)
    return label(svg, "d_{1/2} = 5", width=260)


def tube():
    """The page's GM tube with the voltage and wire labels clear of the lines, and the source the right way round:
    the short (-) plate on the wall's side, the long (+) plate on the wire's side."""
    svg = PAGE.gm()
    def swap(svg, pattern, new):
        out, k = re.subn(pattern, new, svg)
        assert k == 1, pattern
        return out
    svg = swap(svg, r'<line x1="410" y1="276" x2="410" y2="304"', '<line x1="410" y1="282" x2="410" y2="298"')
    svg = swap(svg, r'<line x1="420" y1="282" x2="420" y2="298"', '<line x1="420" y1="276" x2="420" y2="304"')
    svg = swap(svg, r'<line x1="300" y1="290" x2="540" y2="290"([^>]*)/>',
               r'<line x1="300" y1="290" x2="410" y2="290"\1/><line x1="420" y1="290" x2="540" y2="290"\1/>')
    svg = label(svg, "500", x=150, y=272, width=140)
    return label(svg, translate(r"\text{lanka}"), x=334, y=180)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def source(f, x, y, w=70, h=110):
    f.rect(x, y, w, h, IRON, INK, 3, 8)
    f.rect(x + w - 6, y + h / 2 - 20, 14, 40, HEAT_LIGHT, INK, 2, 2)


def title():
    f = Fig("kal812-title", 500, "Säteilylähteestä lähtee alfa-, beeta- ja gammasäteilyä kohti estettä, jonka takana on kysymysmerkki.", size=30)
    source(f, 14, 170, 90, 160)
    f.rect(388, 60, 46, 380, METAL_EDGE, INK, 3, 4)
    f.tex(520, 250, r"?", "middle", INK, 130, 120)
    def a():
        f.arrow(118, 190, 384, 130, ALPHA, 8, 26); f.tex(235, 122, r"\alpha", "middle", ALPHA, 56)
    def b():
        f.arrow(120, 250, 384, 250, BETA, 7, 26); f.tex(250, 214, r"\beta", "middle", BETA, 56)
    def g():
        photon(f, 118, 310, 386, 370, GAMMA, 6, 11, 28); f.tex(232, 398, r"\gamma", "middle", GAMMA, 56)
    step(f, "a", a); step(f, "b", b); step(f, "g", g)
    return f.svg()


def water(f, x, y):
    f.circle(x - 36, y + 26, 20, WHITE, INK, 3); f.circle(x + 36, y + 26, 20, WHITE, INK, 3)
    f.circle(x, y, 34, HOT_LIGHT, INK, 3)


def lamp():
    f = Fig("kal812-lamp", 470, "Kaavakuva, ei mittakaavassa: ylhäällä lamppu lähettää monta näkyvän valon fotonia kohti vesimolekyyliä, alhaalla röntgenlähde yhden röntgenfotonin.", size=32)
    f.circle(70, 105, 45, "#ffe08a", INK, 3); f.rect(52, 146, 36, 32, METAL_EDGE, INK, 2.5, 4)
    for k, dy in enumerate((-66, -33, 0, 33, 66)):
        photon(f, 130, 105 + dy, 400, 105 + dy * 0.45, GAMMA if False else "#2b8a3e", 3, 7, 16)
    water(f, 475, 100)
    f.rect(25, 310, 90, 90, IRON, INK, 3, 8)
    photon(f, 130, 355, 420, 355, GAMMA, 5, 6, 24)
    water(f, 475, 345)
    f.tex(265, -8, r"\text{näkyvä valo, } 1{,}7\text{–}3{,}3\,\text{eV}", "middle", INK, 34, 480)
    f.tex(260, 310, r"\text{röntgen, } 60\,\text{keV}", "middle", INK, 34, 380)
    f.tex(470, 438, r"\text{vesi: } 12{,}6\,\text{eV}", "middle", INK, 34, 260)
    def out():
        f.arrow(505, 320, 565, 250, BETA, 4, 16)
        f.circle(578, 236, 12, BETA, WHITE, 2)
        f.tex(566, 196, r"e^-", "middle", BETA, 38)
    step(f, "out", out)
    return crop(f.svg(), "0 -34 600 504")


def _opt(key, passes):
    names = {"a": r"\alpha", "b": r"\beta", "g": r"\gamma"}
    cols = {"a": ALPHA, "b": BETA, "g": GAMMA}
    f = Fig("kal812-opt" + key, 500, "Kolme sädettä osuu alumiinilevyyn; levyn takana jatkuvat: " + (", ".join(passes) or "ei yksikään") + ".", size=54)
    f.rect(280, 40, 46, 420, ALUMINIUM, INK, 4, 4)
    for s, y in (("a", 100), ("b", 250), ("g", 400)):
        c = cols[s]
        f.tex(146, y, names[s], "middle", c, 76, 70)
        if s == "g": photon(f, 184, y, 278, y, c, 10, 12, 28)
        else: f.arrow(184, y, 278, y, c, 11, 32)
        if s in passes:
            if s == "g": photon(f, 332, y, 458, y, c, 10, 12, 32)
            else: f.arrow(332, y, 458, y, c, 11, 32)
    return crop(f.svg(), "105 20 360 460")


def opt_all(): return _opt("all", ("a", "b", "g"))
def opt_g(): return _opt("g", ("g",))
def opt_bg(): return _opt("bg", ("b", "g"))
def opt_none(): return _opt("none", ())


def _skin(f, x0, label, dead):
    for row, y in enumerate((230, 285, 340)):
        for i in range(4):
            x = x0 + i * 68
            f.rect(x, y, 68, 55, SAND_LIGHT, SAND, 2, 8)
            f.add(f'<ellipse cx="{x + 34}" cy="{y + 30}" rx="14" ry="10" fill="{RULE}" stroke="{MUTED}" stroke-width="2"/>')
    if dead:
        for k in range(4):
            f.rect(x0, 152 + k * 19, 272, 17, "#d9cdb4", "#a5967a", 1.5, 8)
    f.tex(x0 + 136, 30, label, "middle", INK, 36, 300)


def skin():
    f = Fig("kal812-skin", 470, "Kaavakuva, ei mittakaavassa: vasemmalla alfasäteilijä ihon päällä, ihossa kuollut pintakerros ja sen alla eläviä soluja; oikealla alfasäteilijä keuhkojen elävien solujen pinnalla.", size=30)
    _skin(f, 10, r"\text{iholla}", True)
    _skin(f, 318, r"\text{keuhkoissa}", False)
    for x, y in ((146, 130), (454, 207)):
        f.circle(x, y, 22, HEAT, INK, 3)
    f.tex(146, 90, r"\text{alfasäteilijä}", "middle", MUTED, 30, 260)
    f.path("M2,152 h-12 v74 h12", "none", INK, 3)
    f.tex(-105, 172, r"\text{kuollut}", "middle", INK, 30, 150)
    f.tex(-105, 208, r"\text{pintakerros}", "middle", INK, 30, 160)
    f.tex(146, 428, r"\text{elävät solut}", "middle", MUTED, 28, 260)
    f.tex(454, 428, r"\text{elävät solut}", "middle", MUTED, 28, 260)
    def tracks():
        for dx in (-26, 0, 26):
            f.line(146 + dx * 0.5, 150, 146 + dx * 1.3, 205, ALPHA, 6, cap="round")
            for t in (0.3, 0.65, 1.0):
                ion_pair(f, 146 + dx * (0.5 + 0.8 * t) + 9, 150 + 55 * t, 4.5)
        for ang in (35, 62, 90, 118, 145):
            a = math.radians(ang)
            x2, y2 = 454 + 115 * math.cos(a), 207 + 115 * math.sin(a)
            f.line(454 + 24 * math.cos(a), 207 + 24 * math.sin(a), x2, y2, ALPHA, 6, cap="round")
            for t in (42, 62, 82, 102):
                ion_pair(f, 454 + t * math.cos(a) + 8, 207 + t * math.sin(a), 4.5)
    step(f, "t", tracks)
    return crop(f.svg(), "-195 0 795 470")


def _layers(f):
    for x in (215, 375):
        f.rect(x, 62, 50, 320, IRON, INK, 3, 4)
        f.tex(x + 25, 410, r"d_{1/2}", "middle", INK, 40, 120)
    f.tex(320, 26, r"\text{lyijy}", "middle", INK, 36, 160)


def layers():
    f = Fig("kal812-layers", 450, "Kaksi lyijylevyä, kumpikin puoliintumispaksuuden paksuinen. Vasemmalta tulee kahdeksan gammafotonia; napsautuksen jälkeen ensimmäisen levyn jälkeen jatkaa neljä ja toisen jälkeen kaksi.", size=34)
    _layers(f)
    ys = [85 + 39 * k for k in range(8)]
    for y in ys: photon(f, 30, y, 212, y, GAMMA, 3.5, 6, 18)
    f.tex(90, 26, r"8\ \text{fotonia}", "middle", INK, 34, 180)
    def one():
        for y in ys[::2]: photon(f, 268, y, 372, y, GAMMA, 3.5, 6, 18)
    def two():
        for y in ys[::4]: photon(f, 428, y, 560, y, GAMMA, 3.5, 6, 18)
    step(f, "ans", one); step(f, "ans", two)
    return f.svg()


def bars():
    f = Fig("kal812-bars", 440, "Pylväät mittakaavassa: cesium-137:n gammasäteilyn puoliintumispaksuus lyijyssä 5,5, raudassa 12, alumiinissa 34, betonissa 39 ja vedessä 81 millimetriä.", size=32)
    f.tex(300, 24, r"d_{1/2}\ (\text{Cs-137},\ 662\,\text{keV})", "middle", INK, 34, 520)
    rows = (("lyijy", 5.5, "5{,}5", IRON), ("rauta", 12, "12", METAL_EDGE), ("alumiini", 34, "34", ALUMINIUM),
            ("betoni", 39, "39", CONCRETE), ("vesi", 81, "81", COLD_LIGHT))
    for k, (name, v, lab, col) in enumerate(rows):
        y = 66 + 74 * k
        f.tex(150, y + 26, r"\text{%s}" % name, "end", INK, 34, 160)
        f.rect(166, y, v * 3.9, 52, col, INK, 2.5, 4)
        f.tex(166 + v * 3.9 + 14, y + 26, lab + r"\,\text{mm}", "start", INK, 34, 130)
    return f.svg()


def walls():
    f = Fig("kal812-walls", 470, "Kaavakuva, ei mittakaavassa: ylhäällä gammasäteily kulkee tuntemattoman paksuisen lyijykerroksen läpi, ja läpi pääsee 5,0 prosenttia; alhaalla 100 millimetrin betonikerros.", size=34)
    for y, w, col, name, thick, out in ((40, 70, IRON, "lyijy", "d = ?", r"5{,}0\,\%"), (270, 170, CONCRETE, "betoni", r"100\,\text{mm}", r"?\,\%")):
        x = 300 - w / 2
        f.rect(x, y, w, 130, col, INK, 3, 4)
        photon(f, 40, y + 65, x - 4, y + 65, GAMMA, 6, 10, 26)
        photon(f, x + w + 4, y + 65, 560, y + 65, GAMMA, 2.5, 6, 18)
        f.tex(90, y + 24, r"100\,\%", "middle", INK, 34, 150)
        f.tex(505, y + 24, out, "middle", INK, 36, 140)
        f.tex(300, y - 20, r"\text{%s}" % name, "middle", INK, 34, 160)
        f.tex(300, y + 164, thick, "middle", INK, 36, 180)
    return f.svg()


def steril():
    f = Fig("kal812-steril", 430, "Kaavakuva, ei mittakaavassa: koboltti-60-lähteen gammasäteily osuu pakattuihin ruiskuihin.", size=34)
    source(f, 20, 110, 100, 180)
    for y in (140, 200, 260):
        photon(f, 140, y, 300, y, GAMMA, 5, 9, 24)
    f.rect(315, 90, 260, 240, "none", INK, 3, 12)
    for k in range(3):
        y = 125 + 70 * k
        f.rect(360, y, 150, 30, ICE, INK, 2.5, 6)
        f.line(510, y + 15, 555, y + 15, INK, 3)
        f.rect(335, y + 10, 26, 10, METAL_EDGE, INK, 2, 2)
        f.line(335, y, 335, y + 30, INK, 4)
    f.tex(115, 330, r"\text{koboltti-60}", "middle", INK, 34, 220)
    f.tex(445, 368, r"\text{sairaalatarvikkeita}", "middle", INK, 34, 320)
    f.tex(220, 100, r"\gamma", "middle", GAMMA, 50, 60)
    return f.svg()


FIGURES = {"title": title, "lamp": lamp, "opt-all": opt_all, "opt-g": opt_g, "opt-bg": opt_bg, "opt-none": opt_none,
           "skin": skin, "decay": decay, "tube": tube, "layers": layers, "bars": bars, "walls": walls, "steril": steril}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


def _tracks():
    """The page's track figure, each description under its own band and no pale panels."""
    f = Fig("kal812-tr", 445, "Kaavakuva, ei mittakaavassa: kolme vaakasuoraa kudoskaistaa, joissa solut ovat vierekkäin. "
            "Ylimmässä kaistassa alfahiukkanen kulkee vain muutaman solun matkan ja pysähtyy, ja sen rata on täynnä "
            "ionipareja tiheästi vierekkäin. Keskimmäisessä beetahiukkanen eli elektroni kulkee mutkitellen koko kaistan läpi, "
            "ja ionipareja on sen radalla harvakseltaan. Alimmassa gammafotoni kulkee suoraan kaistan läpi ja vuorovaikuttaa vain "
            "kerran: se irrottaa elektronin, joka ionisoi lyhyellä matkalla muutaman molekyylin. Ionipari on piirretty "
            "punaisena positiivisena ionina ja sinisenä elektronina.")
    rows = ((ALPHA, r"\alpha", 70), (BETA, r"\beta", 190), (GAMMA, r"\gamma", 320))
    for _, _, y in rows:                                     # tissue: a band of cells with nuclei
        f.rect(70, y - 38, 500, 76, "none", RULE, 1.5, 8)
        for i in range(8):
            x = 70 + i * 62.5
            if i: f.line(x, y - 38, x, y + 38, RULE, 1.5)
            f.add(f'<ellipse cx="{n(x + 31)}" cy="{n(y + 14)}" rx="13" ry="9" fill="{RULE_LIGHT}" stroke="{MUTED}" stroke-width="1.5"/>')
    for col, sym, y in rows:
        f.tex(40, y, sym, "middle", col, size=30)
    # alpha: short, straight, dense
    f.line(70, 70, 205, 70, ALPHA, 4, cap="round")
    for x in range(80, 202, 9): PAGE.ion_pair(f, x, 70 - 12 if (x // 9) % 2 else 70 + 12, 3)
    f.circle(208, 70, 7, ALPHA, WHITE, 2)
    f.tex(320, 128, r"\text{tiheä ionisaatio, lyhyt matka}", "middle", INK, w=480)
    # beta: long, wiggly, sparse
    pts = [(70 + 6 * i, 190 + 12 * math.sin(i / 5.3) + 6 * math.sin(i / 2.1)) for i in range(84)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), stroke=BETA, w=3, extra='stroke-linecap="round"')
    for i in (8, 22, 37, 51, 66, 80):
        PAGE.ion_pair(f, pts[i][0], pts[i][1] - 16, 3)
    f.tex(320, 248, r"\text{harva ionisaatio}", "middle", INK)
    # gamma: passes, one interaction makes a fast electron that ionises a little
    PAGE.photon(f, 70, 320, 584, 320, GAMMA, 3, 6, 14)
    f.circle(300, 320, 7, HEAT_LIGHT, INK, 1.5)
    sec = [(300, 320), (316, 336), (330, 343), (346, 350)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in sec), stroke=BETA, w=2.5)
    for x, y in sec[1:]: PAGE.ion_pair(f, x + 4, y - 10, 2.6)
    f.tex(320, 378, r"\text{harvoja vuorovaikutuksia}", "middle", INK)
    # legend
    PAGE.ion_pair(f, 160, 420, 3.5)
    f.tex(174, 420, r"\text{ionipari: positiivinen ioni ja}\ e^-", "start", MUTED)
    return f.svg()


FIGURES["tracks"] = _tracks

# the page's figure without white label tags
FIGURES["energy"] = lambda: PAGE.FIGURES["energia"]().replace("background:#ffffff;", "")
