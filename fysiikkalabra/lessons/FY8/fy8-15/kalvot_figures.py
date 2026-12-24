"""Figures only the lesson slides of fy8-15 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours and drawing helpers
are those of the page's figures (figures.py beside this file, which is not edited). Every figure is a schematic."""
import math
import re
import pathlib
import importlib.util
from figlib import (Fig, n, INK, MUTED, WHITE, RULE, COLD, COLD_LIGHT, HOT, HOT_LIGHT, HEAT, ALUMINIUM, METAL_EDGE,
                    GOOD_LIGHT, SAND_LIGHT)

_spec = importlib.util.spec_from_file_location("fy815_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(page)

VEL = COLD


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    """The page's opening scene without the empty paper at its sides, with more wall and floor so it fills the box."""
    svg = crop(page.hero(), 275, -110, 750, 770)
    more = '<rect x="0" y="-130" width="1200" height="131" fill="#f5f1e8"/><rect x="0" y="599" width="1200" height="81" fill="#cbc3b3"/>'
    paper = re.search(r'<rect x="0" y="0" width="1200" height="600" fill="([^"]+)"', svg)
    floor = re.search(r'<rect x="0" y="560" width="1200" height="40" fill="([^"]+)"', svg)
    if paper and floor:
        more = more.replace("#f5f1e8", "none").replace("#cbc3b3", floor[1])          # no pale wall behind the scene
        svg = svg.replace(paper[0], paper[0].replace(f'fill="{paper[1]}"', 'fill="none"'))
    end = svg.index(">", svg.index("<svg")) + 1
    return svg[:end] + more + svg[end:]


def _nucleon(f, cx, cy, R, kinds, edge):
    f.circle(cx, cy, R, "none", edge, 5)
    k = R / 98
    pos = [(cx - 40 * k, cy - 22 * k), (cx + 40 * k, cy - 22 * k), (cx, cy + 44 * k)]
    for i in range(3):
        (x1, y1), (x2, y2) = pos[i], pos[(i + 1) % 3]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        page.gluon(f, x1 + ux * 27 * k, y1 + uy * 27 * k, x2 - ux * 27 * k, y2 - uy * 27 * k, 3, 7 * k)
    for (x, y), q in zip(pos, kinds):
        page.quark(f, x, y, 26 * k, q, 34)


def np_pair():
    f = Fig("kal815-np", 520, "Kaavakuva, ei mittakaavassa: neutroni, jossa on kvarkit u, d ja d, ja protoni, jossa on "
            "kvarkit u, u ja d.", size=32)
    _nucleon(f, 150, 170, 135, "udd", METAL_EDGE)
    _nucleon(f, 450, 170, 135, "uud", HOT)
    f.tex(150, 342, r"\text{neutroni}", "middle")
    f.tex(450, 342, r"\text{protoni}", "middle")
    f.tex(150, 396, r"\text{vapaana noin}", "middle", MUTED, 30)
    f.tex(150, 440, r"15\,\text{min}", "middle", MUTED, 30)
    f.tex(450, 396, r"\text{hajoamista ei}", "middle", MUTED, 30)
    f.tex(450, 440, r"\text{ole havaittu}", "middle", MUTED, 30)
    return crop(f.svg(), 0, 20, 600, 450)


def charges():
    """The hook's two nucleons without captions."""
    f = Fig("kal815-np2", 320, "Kaavakuva, ei mittakaavassa: neutroni udd ja protoni uud.", size=32)
    _nucleon(f, 150, 150, 135, "udd", METAL_EDGE)
    _nucleon(f, 450, 150, 135, "uud", HOT)
    f.tex(150, 320, r"\text{neutroni}\ udd", "middle")
    f.tex(450, 320, r"\text{protoni}\ uud", "middle")
    return crop(f.svg(), 0, 0, 600, 350)


def hadrons():
    f = Fig("kal815-had", 420, "Kaavakuva, ei mittakaavassa: protoni uud, varaus plus e, ja neutroni udd, varaus nolla.", size=32)
    _nucleon(f, 150, 150, 135, "uud", HOT)
    _nucleon(f, 450, 150, 135, "udd", METAL_EDGE)
    for x, name, kinds, q in ((150, "protoni", "uud", "q = +e"), (450, "neutroni", "udd", "q = 0")):
        f.tex(x, 328, r"\text{" + name + r"}\ " + kinds, "middle")
        f.tex(x, 386, q, "middle", w=240)
    return crop(f.svg(), 0, 0, 600, 420)


def annihilation():
    """As the page's figure "annihilaatio", with shorter labels so they stand large."""
    f = Fig("kal815-ann", 345, "Kaavakuva, ei mittakaavassa. Vasemmalla annihilaatio: elektroni ja positroni muuttuvat "
            "kahdeksi vastakkaisiin suuntiin lähteväksi 511 keV fotoniksi. Oikealla parinmuodostus: fotoni muuttuu ytimen "
            "lähellä elektroniksi ja positroniksi.", size=30)
    f.line(300, 20, 300, 325, RULE, 1.5, "6 5")
    f.tex(150, 30, r"\text{annihilaatio}", "middle")
    y1 = 100
    page.electron(f, 50, y1); f.arrow(64, y1, 112, y1, COLD, 3, 13)
    page.electron(f, 250, y1, True); f.arrow(236, y1, 188, y1, COLD, 3, 13)
    f.tex(50, y1 + 34, "e^-", "middle"); f.tex(250, y1 + 34, "e^+", "middle")
    f.block_arrow(150, 138, 150, 190, RULE, 12, 28, 18)
    y2 = 242
    f.circle(150, y2, 5, HEAT)
    page.wavy(f, 140, y2, 16, y2, HEAT, 16, 6, 3, 15)
    page.wavy(f, 160, y2, 284, y2, HEAT, 16, 6, 3, 15)
    f.tex(76, y2 + 40, r"511\,\text{keV}", "middle"); f.tex(224, y2 + 40, r"511\,\text{keV}", "middle")
    f.tex(450, 30, r"\text{parinmuodostus}", "middle")
    vx, vy = 440, 170
    page.wavy(f, 318, vy, vx - 4, vy, HEAT, 16, 6, 3, 15)
    f.tex(372, vy - 34, r"hf", "middle")
    f.circle(396, 244, 17, HOT, INK, 2); f.circle(416, 254, 17, ALUMINIUM, INK, 2)
    f.tex(406, 304, r"\text{ydin}", "middle")
    f.line(vx, vy, 530, 104, INK, 2, "5 4"); page.electron(f, 540, 97); f.arrow(552, 88, 578, 69, COLD, 3, 12)
    f.line(vx, vy, 530, 214, INK, 2, "5 4"); page.electron(f, 540, 219, True); f.arrow(553, 226, 581, 240, COLD, 3, 12)
    f.tex(520, 80, "e^-", "end"); f.tex(532, 258, "e^+", "end")
    return f.svg()


def scales():
    """As the page's figure "skaalat", but with five electrons for the nucleus's five protons, and larger."""
    f = Fig("kal815-skaalat", 640, "Kaavakuva, ei mittakaavassa: atomi, sen ydin suurennettuna ja yksi ytimen protoni "
            "suurennettuna, jolloin näkyvät kvarkit u, u ja d.", size=32)
    y = 130
    f.circle(100, y, 92, COLD_LIGHT, COLD, 2)
    for a in (0.6, 1.86, 3.11, 4.37, 5.63):
        f.circle(100 + 62 * math.cos(a), y + 62 * math.sin(a), 9, COLD, INK, 1.5)
    f.circle(100, y, 7, HOT, INK, 1.5)
    f.line(104, y - 6, 300, y - 88, MUTED, 1.5, "6 5"); f.line(104, y + 6, 300, y + 88, MUTED, 1.5, "6 5")
    f.circle(300, y, 88, "none", MUTED, 1.5)
    nuc = [(-34, -14, True), (-6, -30, False), (24, -22, True), (-26, 18, False), (4, 4, True), (34, 10, True),
           (-4, 34, True), (26, 38, False)]
    for dx, dy, pr in nuc:
        f.circle(300 + dx * 1.2, y + dy * 1.2, 20, HOT if pr else ALUMINIUM, INK, 2)
    px, py = 300 + 34 * 1.2, y + 10 * 1.2
    f.line(px + 6, py - 19, 500, y - 92, MUTED, 1.5, "6 5"); f.line(px + 6, py + 19, 500, y + 92, MUTED, 1.5, "6 5")
    _nucleon(f, 500, y, 92, "uud", HOT)
    for x, name, size in ((100, r"\text{atomi}", r"10^{-10}\,\text{m}"), (300, r"\text{ydin}", r"10^{-14}\,\text{m}"),
                          (500, r"\text{protoni}", r"10^{-15}\,\text{m}")):
        f.tex(x, 258, name, "middle")
        f.tex(x, 306, size, "middle", MUTED)
    f.tex(300, 358, r"\text{koot suuruusluokkina, ei mittakaavassa}", "middle", MUTED, 28)
    return crop(f.svg(), 0, 30, 600, 350)


def _qbl(f, y0, rows):
    xs = (110, 280, 400, 520)
    f.rect(10, y0, 580, 62, SAND_LIGHT, INK, 2, 8)
    f.tex(xs[0], y0 + 31, r"\text{hiukkanen}", "middle")
    for x, h in zip(xs[1:], ("q/e", "B", "L")):
        f.tex(x, y0 + 31, h, "middle")
    for i, row in enumerate(rows):
        y = y0 + 62 + i * 60
        f.line(10, y + 60, 590, y + 60, RULE, 2)
        for x, v in zip(xs, row):
            f.tex(x, y + 31, v, "middle")


def qbl():
    f = Fig("kal815-qbl", 440, "Taulukko: protonin, neutronin, elektronin, positronin, elektronin antineutriinon ja "
            "neutraalin pionin varaus q, baryoniluku B ja leptoniluku L.", size=32)
    _qbl(f, 6, [("p", "+1", "1", "0"), ("n", "0", "1", "0"), ("e^-", "-1", "0", "1"), ("e^+", "+1", "0", "-1"),
                (r"\bar{\nu}_e", "0", "0", "-1"), (r"\pi^0", "0", "0", "0")])
    return f.svg()


def mass_bars():
    f = Fig("kal815-q", 470, "Kaavakuva, ei mittakaavassa: alkutilan massa korkeana pylväänä ja lopputilan hiukkasten "
            "massojen summa matalampana pylväänä. Erotus on Q jaettuna valon nopeuden neliöllä, missä Q on vapautuva energia.", size=34)
    base = 390
    f.line(30, base, 570, base, INK, 3)
    f.rect(90, 70, 150, base - 70, ALUMINIUM, INK, 3, 4)
    f.rect(360, 170, 150, base - 170, COLD_LIGHT, INK, 3, 4)
    f.tex(165, 430, r"m_\text{alku}", "middle")
    f.tex(435, 430, r"m_\text{loppu}", "middle")
    def q():
        f.line(240, 70, 530, 70, MUTED, 2, "7 6")
        f.rect(360, 70, 150, 100, "none", HEAT, 4, 4)
        f.tex(435, 120, r"Q/c^2", "middle", HEAT, 40)
    step(f, "q", q)
    f.tex(300, 25, r"\text{ei mittakaavassa}", "middle", MUTED, 28)
    return f.svg()


def proton_mass():
    f = Fig("kal815-pm", 470, "Kaavakuva, ei mittakaavassa: neutroni ja protoni. Klikkauksella näkyy, että neutroni on "
            "ylemmällä massatasolla ja voi hajota protoniksi, ja että protonia kevyempää baryonia ei ole.", size=32)
    f.circle(170, 420, 36, HOT, INK, 3); f.tex(170, 420, "p", "middle", WHITE, 36)
    f.circle(430, 420, 36, ALUMINIUM, INK, 3); f.tex(430, 420, "n", "middle", INK, 36)
    def nd():
        f.tex(300, 24, r"\text{viivat: baryonin massa (ei mittakaavassa)}", "middle", MUTED, 28)
        f.line(300, 110, 560, 110, INK, 5); f.tex(430, 76, r"\text{neutroni}\ n", "middle")
        f.line(40, 240, 300, 240, HOT, 5); f.tex(170, 206, r"\text{protoni}\ p", "middle")
        f.arrow(350, 122, 270, 228, INK, 4, 18)
        f.tex(346, 176, r"+\,e^- + \bar{\nu}_e", "start", INK, 32, 240)
    def pd():
        f.rect(40, 268, 520, 84, "none", HOT, 3, 12)
        f.tex(300, 310, r"\text{ei protonia kevyempää baryonia}", "middle", HOT, 30)
    step(f, "n", nd); step(f, "p", pd)
    return f.svg()


def decay():
    """A free neutron at rest and what it decays into (directions only schematic)."""
    f = Fig("kal815-decay", 560, "Kaavakuva, ei mittakaavassa: levossa oleva vapaa neutroni hajoaa protoniksi, "
            "elektroniksi ja elektronin antineutriinoksi.", size=34)
    f.circle(300, 92, 52, ALUMINIUM, INK, 3); f.tex(300, 92, "n", "middle", INK, 44)
    f.tex(300, 188, r"\text{vapaa neutroni}", "middle")
    f.block_arrow(300, 220, 300, 280, RULE, 16, 40, 26)
    cx, cy = 300, 388
    f.circle(cx, cy, 6, MUTED)
    f.arrow(cx - 8, cy, 244, cy, VEL, 5, 18)
    f.circle(188, cy, 52, HOT, INK, 3); f.tex(188, cy, "p", "middle", WHITE, 44)
    f.arrow(cx + 7, cy - 4, 450, 340, VEL, 5, 18)
    f.circle(478, 330, 24, COLD, INK, 3); f.tex(532, 330, "e^-", "middle")
    f.arrow(cx + 6, cy + 5, 420, 478, VEL, 5, 18)
    f.circle(446, 494, 20, WHITE, INK, 3); f.tex(506, 494, r"\bar{\nu}_e", "middle")
    f.tex(210, 522, r"\text{nuolet: suunnat}", "middle", MUTED, 28)
    return crop(f.svg(), 50, 20, 520, 530)


def proton_share():
    f = Fig("kal815-share", 470, "Kaavakuva: protonin kvarkit u, u ja d. Palkki näyttää, että kvarkkien massat ovat vain "
            "noin yksi prosentti protonin massasta.", size=32)
    _nucleon(f, 300, 145, 135, "uud", HOT)
    def bar():
        f.tex(300, 320, r"\text{protonin massa}", "middle")
        f.rect(50, 350, 500, 56, COLD_LIGHT, INK, 3, 2)
        f.rect(50, 350, 5, 56, HOT, HOT, 0)
        f.tex(50, 438, r"\text{kvarkit}\ 1\,\%", "start", HOT, 30)
        f.tex(304, 378, r"\text{vahvan vuorovaikutuksen energia}", "middle", INK, 28, 480)
    step(f, "bar", bar)
    return crop(f.svg(), 20, 0, 560, 465)


FIGURES = {"title": title, "np": np_pair, "charges": charges, "hadrons": hadrons, "annihilation": annihilation, "scales": scales, "qbl": qbl, "mass-bars": mass_bars,
           "proton-mass": proton_mass, "decay": decay, "proton-share": proton_share}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
