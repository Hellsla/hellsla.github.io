"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Nuclei, photons and colours as in
the page's figures (figures.py); nothing here is to scale."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, GLASS, ALUMINIUM, METAL_EDGE, HOT, COLD, translate

_spec = importlib.util.spec_from_file_location("fy88_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
ALPHA, BETA, GAMMA = page.ALPHA, page.BETA, page.GAMMA


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def widen(svg, texts, extra=150):
    """A wider box for the labels that would wrap when the slide enlarges them, about the same anchor point."""
    def rep(m):
        head, body = m[0][:m[0].index(">") + 1], m[0]
        if not any(t in body for t in texts): return body
        x, w = float(re.search(r' x="(-?[\d.]+)"', head)[1]), float(re.search(r'width="([\d.]+)"', head)[1])
        at = .5 if "justify-content:center" in body else 1 if "justify-content:flex-end" in body else 0
        new = re.sub(r' x="-?[\d.]+"', f' x="{x - extra * at:g}"', head, count=1)
        new = re.sub(r'width="[\d.]+"', f'width="{w + extra:g}"', new, count=1)
        return new + body[len(head):]
    out = re.sub(r"<foreignObject\b.*?</foreignObject>", rep, svg, flags=re.S)
    assert out != svg, texts
    return out


def isotopes():
    return widen(page.isotopes(), [r"Z = 6,"], 110)


def chart():
    """The page's chart with "liian vähän neutroneja" written out, on two lines so that it stays left of N = Z."""
    svg = page.chart()
    few, neutrons = translate("liian vähän: ", tex=False), translate("neutroneja: ", tex=False)
    assert few in svg
    svg = widen(svg.replace(few, neutrons), [r"N = Z", neutrons], 90)
    f = Fig("kal-chartl", 380, "lisänimiö")
    f.tex(91, 110, r"\text{liian vähän}", "start", HOT, 24, 220)
    return svg.replace("</svg>", f.body[-1] + "</svg>")


def decays():
    """The three decays one under another, so that the labels stay large beside the equations."""
    f = Fig("kal-decays", 600, "Kolme hajoamista allekkain, ei mittakaavassa: alfahajoamisessa lähtee heliumydin, beeta miinus -hajoamisessa elektroni ja antineutriino, gammahajoamisessa gammafotoni.", size=30)
    for y, seed in ((95, 7), (300, 8), (505, 9)):
        page.nucleus(f, 140, y, 9, 11, r=13, seed=seed)
    for y in (197, 402):
        f.line(20, y, 420, y, RULE, 2, "7 7")
    f.tex(40, 95, r"\alpha", "middle", ALPHA, 46, 60)
    f.arrow(215, 80, 290, 62, ALPHA, 5, 18)
    for dx, dy, p in ((0, 0, 1), (24, 0, 0), (0, 24, 0), (24, 24, 1)):
        f.circle(322 + dx, 40 + dy, 13, page.PROTON if p else page.NEUTRON, INK, 2)
    f.tex(335, 135, r"{}^4_2\text{He}", "middle", ALPHA, 36, 140)
    f.tex(40, 300, r"\beta^-", "middle", BETA, 46, 70)
    f.arrow(215, 285, 305, 255, BETA, 5, 18)
    f.circle(325, 248, 12, BETA, WHITE, 2)
    f.tex(375, 248, r"e^-", "middle", BETA, 40, 70)
    f.line(215, 325, 300, 355, MUTED, 3, "8 6")
    f.circle(320, 362, 9, WHITE, MUTED, 3)
    f.tex(365, 366, r"\bar{\nu}", "middle", MUTED, 40, 60)
    f.tex(40, 505, r"\gamma", "middle", GAMMA, 46, 60)
    page.photon(f, 215, 500, 400, 450, GAMMA, 5, 10, 22)
    f.tex(230, 565, r"\text{viritystila}\ {}^{\ast}", "start", INK, 32, 300)
    return f.svg()


def _tracks(f, x, y, lengths, angles):
    for ang, L in zip(angles, lengths):
        a = math.radians(ang)
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
        f.line(x, y, x2, y2, ALPHA, 5, cap="round")
        f.circle(x2, y2, 9, ALPHA, WHITE, 2)


def title():
    f = Fig("kal-title", 540, "Savuilmaisin halkileikattuna: kahden metallilevyn välisessä kammiossa pieni americiumnäyte lähettää alfahiukkasia ilmaan.", size=34)
    f.path("M20,40 L580,40 L545,230 Q300,330 55,230 Z", "none", INK, 4)
    for x in (70, 110, 478, 518):
        f.rect(x, 100, 16, 90, RULE_LIGHT, INK, 2.5, 6)
    f.path("M165,70 L435,70 L475,410 L125,410 Z", GLASS, INK, 4)
    f.rect(175, 90, 250, 22, METAL_EDGE, INK, 3)
    f.rect(145, 372, 310, 22, METAL_EDGE, INK, 3)
    f.rect(268, 342, 64, 30, HEAT, INK, 3, 5)
    _tracks(f, 300, 342, (150, 175, 200, 205, 180, 150), (-155, -128, -102, -76, -52, -26))
    f.circle(540, 75, 14, HOT, INK, 3)
    f.tex(300, 480, r"\text{americium-241}", "middle", INK, 40, 420)
    return crop(f.svg(), 5, 20, 590, 500)


def chamber():
    f = Fig("kal-cham", 660, "Savuilmaisimen kammio kahdessa tilanteessa. Puhtaassa ilmassa alfahiukkaset ionisoivat ilmaa levyjen välissä ja virta kulkee. Kun kammiossa on savua, virta pienenee ja hälytin soi.", size=34)
    for y0, smoke in ((0, False), (330, True)):
        f.tex(300, y0 + 26, r"\text{%s}" % ("savua: virta pienenee, hälytin soi" if smoke else "puhdas ilma: ilma johtaa hieman sähköä"), "middle", INK, 34, 600)
        f.rect(90, y0 + 62, 420, 20, METAL_EDGE, INK, 3)
        f.rect(90, y0 + 272, 420, 20, METAL_EDGE, INK, 3)
        f.rect(272, y0 + 248, 56, 24, HEAT, INK, 3, 4)
        _tracks(f, 300, y0 + 248, (135, 130, 135), (-145, -90, -35))
        if smoke:
            for x, y in ((150, 130), (205, 200), (248, 120), (360, 135), (410, 215), (455, 140), (130, 230), (352, 205), (480, 225)):
                for dx, dy, r in ((0, 0, 17), (17, 6, 13), (-13, 10, 11)):
                    f.circle(x + dx, y0 + y + dy, r, "#9aa0a8")
            for x, y, up in ((150, 130, True), (410, 215, False), (352, 205, True), (205, 200, False), (300, 165, True), (190, 250, False)):
                f.circle(x, y0 + y, 13, HOT if up else COLD, INK, 2)
                f.line(x - 7, y0 + y, x + 7, y0 + y, WHITE, 4)
                if up: f.line(x, y0 + y - 7, x, y0 + y + 7, WHITE, 4)
        else:
            for k, (x, y) in enumerate(((140, 130), (220, 115), (375, 120), (455, 135), (160, 220), (230, 175), (372, 232), (440, 225), (130, 175), (480, 180))):
                up = k % 2 == 0
                f.circle(x, y0 + y, 15, HOT if up else COLD, INK, 2)
                f.line(x - 8, y0 + y, x + 8, y0 + y, WHITE, 4)
                if up: f.line(x, y0 + y - 8, x, y0 + y + 8, WHITE, 4)
    return f.svg()


def u238():
    f = Fig("kal-u238", 465, "Uraani-238-ydin, jossa on 92 protonia ja 146 neutronia, ja siitä lähtevä alfahiukkanen: kaksi protonia ja kaksi neutronia. Ei mittakaavassa.", size=36)
    page.nucleus(f, 200, 215, 92, 146, r=9, seed=3)
    f.arrow(352, 180, 440, 146, ALPHA, 6, 22)
    for dx, dy, p in ((0, 0, 1), (30, 0, 0), (0, 30, 0), (30, 30, 1)):
        f.circle(478 + dx, 102 + dy, 17, page.PROTON if p else page.NEUTRON, INK, 2)
    f.tex(495, 190, r"\alpha", "middle", ALPHA, 46, 60)
    f.tex(200, 26, r"{}^{238}_{\phantom{1}92}\text{U}", "middle", INK, 42, 200)
    f.tex(200, 395, r"92\ p^+,\ 146\ n", "middle", INK, 36, 300)
    f.tex(200, 438, r"\text{ennen hajoamista}", "middle", MUTED, 34, 340)
    return f.svg()


def th234():
    f = Fig("kal-th234", 465, "Torium-234-ydin, josta lähtee elektroni ja antineutriino. Ei mittakaavassa.", size=36)
    page.nucleus(f, 200, 215, 90, 144, r=9, seed=4)
    f.arrow(350, 170, 455, 112, BETA, 6, 22)
    f.circle(480, 98, 16, BETA, WHITE, 3)
    f.tex(525, 70, r"e^-", "middle", BETA, 46, 70)
    f.line(350, 265, 450, 318, MUTED, 4, "10 8")
    f.circle(472, 330, 12, WHITE, MUTED, 4)
    f.tex(520, 360, r"\bar{\nu}", "middle", MUTED, 46, 60)
    f.tex(200, 40, r"{}^{234}_{\phantom{1}90}\text{Th}", "middle", INK, 42, 200)
    f.tex(200, 395, r"90\ p^+,\ 144\ n", "middle", INK, 36, 300)
    f.tex(200, 438, r"\text{ennen hajoamista}", "middle", MUTED, 34, 340)
    return f.svg()


def birth():
    """Before the click only the leaving electron; the neutron turning into a proton comes with the answer (step "v")."""
    f = Fig("kal-birth", 440, "Ytimestä lähtee elektroni. Vastauksen mukana: ytimen neutroni muuttuu protoniksi, ja samalla syntyvät elektroni ja antineutriino.", size=38)
    f.tex(300, 34, r"\text{ytimestä lähtee elektroni}", "middle", INK, 36, 500)
    page.nucleus(f, 150, 135, 6, 8, r=17, seed=5)
    f.arrow(250, 125, 400, 105, BETA, 6, 22)
    f.circle(430, 100, 17, BETA, WHITE, 3)
    f.tex(490, 100, r"e^-", "middle", BETA, 48, 70)
    f.tex(410, 188, r"\text{ydin ennen hajoamista}", "middle", MUTED, 30, 340)
    f.add('<g class="f" data-f="v">')
    f.line(20, 225, 580, 225, RULE, 3, "8 8")
    f.circle(70, 330, 34, page.NEUTRON, INK, 3)
    f.tex(70, 405, r"n", "middle", INK, 44, 50)
    f.arrow(125, 330, 210, 330, INK, 5, 20)
    f.circle(260, 330, 34, page.PROTON, INK, 3)
    f.tex(260, 405, r"p^+", "middle", INK, 44, 70)
    f.tex(343, 330, r"+", "middle", INK, 46, 40)
    f.circle(405, 330, 17, BETA, WHITE, 3)
    f.tex(405, 405, r"e^-", "middle", BETA, 44, 70)
    f.tex(467, 330, r"+", "middle", INK, 46, 40)
    f.circle(530, 330, 13, WHITE, MUTED, 4)
    f.tex(530, 405, r"\bar{\nu}", "middle", MUTED, 44, 60)
    f.add("</g>")
    return f.svg()


def technetium():
    f = Fig("kal-tc", 420, "Viritystilassa oleva teknetium-99m-ydin lähettää gammafotonin.", size=38)
    page.nucleus(f, 160, 225, 43, 56, r=11, seed=9)
    page.photon(f, 275, 190, 540, 90, GAMMA, 6, 14, 30)
    f.tex(500, 165, r"\gamma", "middle", GAMMA, 56, 60)
    f.tex(160, 60, r"{}^{99\text{m}}_{\phantom{1}43}\text{Tc}", "middle", INK, 48, 220)
    f.tex(160, 385, r"43\ p^+,\ 56\ n", "middle", INK, 38, 300)
    return f.svg()


def cesium():
    f = Fig("kal-cs", 420, "Cesium-137:n beeta miinus -hajoaminen: elektroni ja antineutriino lähtevät, ja viritystilaan jäänyt tytärydin lähettää gammafotonin.", size=38)
    page.nucleus(f, 140, 100, 22, 30, r=10, seed=11)
    f.tex(300, 70, r"{}^{137}_{\phantom{1}55}\text{Cs}", "start", INK, 46, 200)
    f.arrow(140, 185, 140, 245, INK, 5, 20)
    f.tex(122, 215, r"\beta^-", "end", BETA, 44, 80)
    f.arrow(215, 190, 280, 215, BETA, 4, 16)
    f.tex(300, 220, r"e^-,\ \bar{\nu}", "start", BETA, 40, 140)
    page.nucleus(f, 140, 325, 23, 29, r=10, seed=12)
    f.tex(32, 325, r"\text{?}^{\ast}", "middle", INK, 46, 80)
    page.photon(f, 228, 325, 470, 325, GAMMA, 6, 13, 28)
    f.tex(350, 375, r"661{,}7\,\text{keV}", "middle", GAMMA, 40, 240)
    f.tex(400, 140, r"\text{kaavakuva}", "middle", MUTED, 34, 220)
    return f.svg()


def americium():
    """Two stages: the alpha leaves Am-241; the daughter comes with the answer (step "v"), its gamma photon after that ("g")."""
    f = Fig("kal-am", 560, "Ennen hajoamista americium-241-ydin, josta lähtee alfahiukkanen. Vastauksen mukana näkyy tytärydin, ja sen jälkeen viritystilaan jäänyt tytärydin lähettää gammafotonin.", size=36)
    page.nucleus(f, 150, 160, 95, 146, r=6, seed=13)
    f.tex(150, 30, r"{}^{241}_{\phantom{1}95}\text{Am}", "middle", INK, 40, 220)
    f.arrow(265, 130, 385, 95, ALPHA, 6, 22)
    for dx, dy, p in ((0, 0, 1), (28, 0, 0), (0, 28, 0), (28, 28, 1)):
        f.circle(420 + dx, 60 + dy, 16, page.PROTON if p else page.NEUTRON, INK, 2)
    f.tex(505, 75, r"\alpha", "middle", ALPHA, 46, 50)
    f.tex(420, 210, r"\text{ennen hajoamista}", "middle", MUTED, 32, 320)
    f.add('<g class="f" data-f="v">')
    f.arrow(150, 270, 150, 325, INK, 5, 20)
    page.nucleus(f, 150, 440, 93, 144, r=6, seed=14)
    f.tex(285, 505, r"\text{?}", "middle", INK, 46, 50)
    f.add("</g>")
    f.add('<g class="f" data-f="g">')
    page.photon(f, 262, 420, 540, 345, GAMMA, 5, 12, 26)
    f.tex(520, 400, r"\gamma", "middle", GAMMA, 48, 60)
    f.tex(430, 505, r"\text{viritystila}\ {}^{\ast}", "middle", INK, 32, 280)
    f.add("</g>")
    return f.svg()


FIGURES = {"title": title, "chamber": chamber, "u238": u238, "th234": th234, "birth": birth, "technetium": technetium,
           "cesium": cesium, "americium": americium,
           "isotopes": isotopes, "chart": chart, "decays": decays}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
