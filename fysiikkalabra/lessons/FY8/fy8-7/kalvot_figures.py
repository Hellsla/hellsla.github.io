"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures."""
import re
import pathlib
import importlib.util
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, GOOD, ALUMINIUM, METAL_EDGE, IRON, n

_spec = importlib.util.spec_from_file_location("fy87_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    f = Fig("kal87-title", 618, "Laserosoitin tekee varjostimeen pienen kirkkaan pisteen, taskulamppu laajan himmeän läiskän.", size=30)
    f.rect(0, 0, 600, 618, "#1f2933", None, 0, 16)
    f.add('<g transform="translate(0,39)">')
    f.rect(470, 30, 100, 480, WHITE, None, 0, 6)
    f.path("M180,372 L470,240 L470,490 L180,408 Z", HEAT_LIGHT, None, 0, 'fill-opacity="0.45"')
    f.add(f'<ellipse cx="520" cy="365" rx="42" ry="125" fill="{HEAT_LIGHT}" fill-opacity="0.8"/>')
    f.rect(30, 362, 120, 56, IRON, METAL_EDGE, 3, 12)
    f.path("M150,362 L182,348 L182,432 L150,418 Z", ALUMINIUM, METAL_EDGE, 3)
    f.rect(30, 130, 150, 40, ALUMINIUM, METAL_EDGE, 3, 12)
    f.rect(92, 120, 26, 10, HOT, None, 0, 3)
    f.line(180, 150, 512, 150, HOT_LIGHT, 11, cap="round")
    f.line(180, 150, 512, 150, HOT, 5, cap="round")
    f.circle(515, 150, 20, HOT_LIGHT); f.circle(515, 150, 11, HOT)
    f.add("</g>")
    return f.svg()


def pulse():
    f = Fig("kal87-pulse", 420, "Kaavakuva, ei mittakaavassa: 1000 fotonin valopulssi tulee aineeseen, jossa on paljon virittyneitä atomeja.", size=30)
    f.rect(215, 90, 170, 220, HOT_LIGHT, INK, 2.5, 14)
    for i in range(3):
        for j in range(3):
            f.circle(250 + 50 * i, 135 + 65 * j, 16, HEAT, WHITE, 3)
    page.photon(f, 20, 200, 182, 200, HOT, 4, 11, 4, 20)
    page.photon(f, 418, 200, 580, 200, HOT, 4, 11, 4, 20)
    f.tex(103, 150, r"1000\ \text{fotonia}", "middle", INK, 30, 200)
    f.tex(100, 252, r"650\,\text{nm}", "middle", HOT)
    f.tex(500, 150, r"?\ \text{fotonia}", "middle")
    f.tex(300, 55, r"\text{virittyneitä atomeja}", "middle", INK, 30, 340)
    f.tex(300, 370, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 300)
    return f.svg()


def two_level():
    f = Fig("kal87-two", 420, "Kaksi energiatasoa E1 ja E2. Pumppausvalon fotoni nostaa atomin tasolta E1 tasolle E2.", size=34)
    for y in (90, 330):
        f.line(80, y, 560, y, INK, 4)
    f.tex(64, 90, "E_2", "end", INK, 40); f.tex(64, 330, "E_1", "end", INK, 40)
    f.arrow(170, 322, 170, 98, GOOD, 7, 24)
    f.tex(170, 370, r"\text{viritys}", "middle", GOOD)
    def down():
        f.arrow(450, 98, 450, 322, HOT, 7, 24)
        f.tex(430, 370, r"\text{stimuloitu emissio}", "middle", HOT, 34, 320)
    step(f, "b", down)
    return f.svg()


def cavity():
    return page.cavity()


def inversion():
    """The page's figure without the N2 > N1 label (it wraps when enlarged; the slide states it beside the figure)."""
    svg = page.inversion()
    out = re.sub(r'<foreignObject(?:(?!</foreignObject>).)*N_2 > N_1(?:(?!</foreignObject>).)*</foreignObject>', "", svg, flags=re.S)
    assert out != svg
    return out.replace('viewBox="0 0 600 360"', 'viewBox="60 25 500 300"')


def rate():
    f = Fig("kal87-rate", 440, "Kuvaaja mittakaavassa: tehon 1,0 mW laserin fotonien määrä sekunnissa aallonpituuden funktiona, origon kautta kulkeva suora, jolla pisteet 405 nm ja 650 nm.", size=28)
    ax = Axes(f, (90, 370), (450, 90), x=(0, 700), y=(0, 3.5), xticks=[200, 400, 600], yticks=[1, 2, 3],
              xlabel=r"\lambda\,(\text{nm})", ylabel=r"N/t\ (10^{15}\,\text{1/s})")
    def draw():
        rate_ = lambda nm: 1.0e-3 * nm * 1e-9 / page.HC / 1e15
        ax.line([(0, 0), (700, rate_(700))], INK, 3)
        for nm, col in ((405, page.VIOLET), (650, page.RED)):
            ax.point(nm, rate_(nm), col, 9)
            f.tex(ax.X(nm) - 16, ax.Y(rate_(nm)) - 26, rf"{nm}\,\text{{nm}}", "end", col, 28, 150)
        f.tex(365, 330, r"P = 1{,}0\,\text{mW}", "middle", INK, 28, 200)
    step(f, "c", draw)
    return f.svg()


def laser_box():
    f = Fig("kal87-las", 420, "Laserosoitin lähettää kapean valosäteen.", size=34)
    f.rect(40, 170, 250, 80, ALUMINIUM, INK, 3, 18)
    f.rect(290, 190, 30, 40, METAL_EDGE, INK, 3, 4)
    f.rect(130, 156, 54, 14, HOT, INK, 2, 4)
    f.line(320, 210, 580, 210, HOT_LIGHT, 14, cap="round")
    f.line(320, 210, 580, 210, HOT, 6, cap="round")
    f.tex(165, 300, r"\text{laser}", "middle")
    f.tex(450, 165, r"\text{teho}\ P", "middle", HOT)
    return f.svg()


def example():
    f = Fig("kal87-ex", 440, "Laserin lasertasot E2 ja E1, joiden energiaero on 2,10 eV, ja laser, jonka teho on 3,0 mW.", size=34)
    for y in (60, 240):
        f.line(100, y, 380, y, INK, 4)
    f.tex(84, 60, "E_2", "end", INK, 40); f.tex(84, 240, "E_1", "end", INK, 40)
    f.arrow(170, 68, 170, 232, HEAT, 6, 22)
    f.tex(196, 150, r"2{,}10\,\text{eV}", "start", INK, 38, 200)
    f.rect(60, 320, 220, 70, ALUMINIUM, INK, 3, 16)
    f.rect(280, 338, 26, 34, METAL_EDGE, INK, 3, 4)
    f.line(306, 355, 570, 355, HEAT_LIGHT, 14, cap="round")
    f.line(306, 355, 570, 355, HEAT, 6, cap="round")
    f.tex(440, 305, r"P = 3{,}0\,\text{mW}", "middle", INK, 36, 280)
    return f.svg()


def dots():
    f = Fig("kal87-dots", 420, "Kaksi kadmiumselenidikvanttipistettä, halkaisijat 2,0 nm ja 6,0 nm, keskenään mittakaavassa.", size=34)
    f.circle(160, 190, 38, RULE, INK, 3)
    f.circle(410, 190, 114, RULE, INK, 3)
    f.tex(160, 350, r"d = 2{,}0\,\text{nm}", "middle", INK, 34, 230)
    f.tex(410, 350, r"d = 6{,}0\,\text{nm}", "middle", INK, 34, 230)
    def colours():
        f.circle(160, 190, 38, "#1098ad", INK, 3)
        f.circle(410, 190, 114, HOT, INK, 3)
        f.tex(160, 45, r"\text{syaani}", "middle", "#1098ad")
        f.tex(410, 45, r"\text{punainen}", "middle", HOT)
    step(f, "b", colours)
    return f.svg()


def display():
    f = Fig("kal87-disp", 440, "Kvanttipistenäytön periaate, ei mittakaavassa: sininen taustavalo osuu kvanttipisteisiin, jotka lähettävät vihreää tai punaista valoa.", size=34)
    f.rect(60, 350, 480, 44, "#1971c2", INK, 2.5, 8)
    f.tex(300, 420, r"\text{sininen taustavalo}", "middle", COLD, 34, 360)
    for x, r, col, name, lam in ((175, 34, GOOD, "vihreä", 36), (425, 56, HOT, "punainen", 46)):
        page.photon(f, x, 344, x, 230 + r - 6, COLD, 5, 11, (344 - (230 + r - 6) - 20) / 26, 20)
        f.circle(x, 220, r, col, INK, 3)
        page.photon(f, x, 220 - r - 6, x, 50, col, 5, 11, (220 - r - 6 - 50 - 20) / lam, 20)
        f.tex(x, 22, rf"\text{{{name}}}", "middle", col)
    f.tex(300, 220, r"\text{pisteet}", "middle")
    return f.svg()


def waves():
    f = Fig("kal87-waves", 440, "Kaavakuva: laservalon aallot ovat samanpituisia, samansuuntaisia ja samassa tahdissa; taskulampun aallot ovat eripituisia ja kulkevat eri suuntiin.", size=34)
    def draw():
        f.tex(300, 30, r"\text{laser}", "middle", HOT)
        for y in (80, 130, 180):
            page.photon(f, 60, y, 540, y, HOT, 4, 15, 3.24, 20)
        f.line(40, 232, 560, 232, RULE, 2, "8 8")
        f.tex(300, 262, r"\text{taskulamppu}", "middle")
        for x2, y2, col, w, ph in ((520, 290, "#7048e8", 8, 0.0), (540, 360, GOOD, 5, 2.0), (500, 425, HOT, 3, 4.0)):
            page.photon(f, 60, 360, x2, y2, col, 4, 15, w, 20, ph)
    step(f, "b", draw)
    return f.svg()


FIGURES = {"title": title, "pulse": pulse, "two-level": two_level, "cavity": cavity, "inversion": inversion, "rate": rate, "laser": laser_box, "example": example,
           "dots": dots, "display": display, "waves": waves}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
