"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours of light and the wavy photon
as in the page's figures (figures.py of this lesson)."""
import importlib.util
import pathlib
import re
from figlib import Fig, fi, INK, MUTED, WHITE, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, GLASS, IRON, ALUMINIUM, PAPER, SAND_LIGHT, translate

_spec = importlib.util.spec_from_file_location("fy82_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    svg = page.hero()
    # the box is nearly square: the floor is continued below the page's drawing, so it fills the box
    pad = f'<rect x="0" y="600" width="1200" height="60" fill="{SAND_LIGHT}"/>'
    wall = f'fill="{PAPER}"'
    assert wall in svg
    svg = svg.replace(wall, 'fill="none"')                                  # no pale wall behind the scene
    svg = re.sub(r'<rect x="0" y="0" [^>]*fill="#e9c98a"[^>]*/>', "", svg)      # nor its warm tint
    svg = svg.replace("</svg>", pad + "</svg>")
    return crop(svg, 493, -38, 672, 690)


def _band(f, x0, x1, y, h, lines, kind, gid=None):
    X = lambda l: x0 + (l - 380) / 340 * (x1 - x0)
    if kind == "em":
        f.rect(x0, y, x1 - x0, h, INK)
        for l in lines: f.rect(X(l) - 3, y, 6, h, page.wl_hex(l))
    else:
        page.rainbow(f, gid)
        f.rect(x0, y, x1 - x0, h, f"url(#{gid})")
        for l in lines: f.rect(X(l) - 2.5, y, 5, h, INK)
    f.rect(x0, y, x1 - x0, h, stroke=INK, sw=2)
    return X


def sun_lines():
    f = Fig("kal-sunl", 330, "Kaavakuva: Auringon spektrissä on tummia viivoja samoissa kohdissa, joissa kuuma vetykaasu "
            "lähettää kirkkaita viivoja. Piirrossa on vain vedyn viivat 434, 486 ja 656 nanometriä.", width=900, size=30)
    lines = [page.BALMER[2], page.BALMER[1], page.BALMER[0]]
    f.tex(20, 28, r"\text{Auringon valo}", "start", w=300)
    X = _band(f, 20, 880, 52, 90, lines, "abs", "kal-sunl-rb")
    f.add('<g class="f" data-f="gas">')
    for l in lines: f.line(X(l), 144, X(l), 206, MUTED, 2.5, "6 5")
    f.tex((X(lines[1]) + X(lines[2])) / 2, 176, r"\text{kuuma vetykaasu}", "middle", w=300)
    _band(f, 20, 880, 208, 90, lines, "em")
    for l in lines: f.tex(X(l), 320, fi(round(l)) + r"\,\text{nm}", "middle", w=130)
    f.add("</g>")
    return crop(f.svg(), 0, 0, 900, 345)


def _lamp(f, x, y):
    f.circle(x, y, 30, HEAT_LIGHT, INK, 3)
    f.path(f"M{x - 14},{y + 6} q7,-16 14,0 q7,-16 14,0", stroke=HEAT, w=3)
    f.rect(x - 12, y + 29, 24, 18, ALUMINIUM, INK, 2.5, 3)


def _cell(f, x, y, w, h):
    f.rect(x, y, w, h, GLASS, INK, 3, 16)
    for dx, dy in ((.15, .25), (.4, .7), (.62, .3), (.85, .66), (.28, .5), (.72, .8), (.5, .15), (.9, .22)):
        f.circle(x + dx * w, y + dy * h, 6, COLD)


def photon():
    f = Fig("kal-photon", 400, "Kaaviokuva: atomi siirtyy ylemmästä energiatilasta alempaan ja lähettää yhden fotonin, jonka "
            "energia on tilojen erotus.", width=460, size=32)
    f.line(30, 80, 250, 80, INK, 4); f.line(30, 320, 250, 320, INK, 4)
    f.tex(40, 50, r"E_\text{y}", "start", w=80)
    f.tex(40, 355, r"E_\text{a}", "start", w=80)
    f.arrow(100, 84, 100, 314, MUTED, 6, 22)
    f.circle(100, 320, 13, COLD, WHITE, 3)
    page.wavy(f, 130, 200, 420, 200, HOT, 4, 4, 11, 20)
    f.tex(300, 150, r"hf", "middle", HOT, w=90)
    return crop(f.svg(), 10, 20, 430, 365)


def cold_gas():
    f = Fig("kal-cold", 330, "Koejärjestely: lampun valkoinen valo, jossa on myös ultraviolettia, kulkee kylmän "
            "vetykaasun läpi spektroskooppiin.", width=600, size=30)
    _lamp(f, 70, 110)
    f.tex(70, 190, r"\text{lamppu}", "middle", w=140)
    f.arrow(112, 110, 196, 110, HEAT, 5, 18)
    _cell(f, 204, 60, 190, 100)
    f.tex(299, 190, r"\text{kylmä vetykaasu}", "middle", w=270)
    f.arrow(402, 110, 476, 110, HEAT, 5, 18)
    f.rect(484, 70, 100, 80, IRON, INK, 3, 8)
    f.rect(484, 98, 10, 24, INK)
    f.tex(534, 42, r"\text{spektroskooppi}", "middle", w=220)
    f.rect(100, 230, 400, 70, "none", INK, 3, 4)
    f.tex(300, 265, r"\text{tummat viivat: missä?}", "middle", w=380)
    return crop(f.svg(), 20, 15, 640, 300)


def two_levels():
    f = Fig("kal-two", 420, "Energiatasokaavio: tasot -5,0 ja -3,1 elektronivolttia. Atomi on alemmalla tasolla, ja siihen "
            "osuu fotoni, jonka energia on 2,4 elektronivolttia.", width=600, size=30)
    f.line(170, 320, 420, 320, INK, 4); f.line(170, 130, 420, 130, INK, 4)
    f.tex(160, 320, r"-5{,}0\,\text{eV}", "end", w=140)
    f.tex(160, 130, r"-3{,}1\,\text{eV}", "end", w=140)
    f.circle(330, 320, 13, COLD, WHITE, 3)
    page.wavy(f, 590, 250, 352, 310, HOT, 4, 4, 10, 20)
    f.tex(500, 205, r"2{,}4\,\text{eV}", "middle", HOT, w=150)
    return crop(f.svg(), 10, 90, 600, 270)


def scatter():
    f = Fig("kal-scat", 420, "Kaasun läpi kulkee valoa. Atomi absorboi fotonin, jonka energia on täsmälleen tilojen erotus, "
            "ja lähettää sen satunnaiseen suuntaan. Muut fotonit kulkevat läpi.", width=600, size=30)
    f.circle(290, 150, 46, GLASS, INK, 3)
    f.circle(290, 150, 12, IRON, INK, 2)
    f.circle(322, 122, 9, COLD, WHITE, 2)
    page.wavy(f, 20, 150, 238, 150, HOT, 4, 4, 10, 18)
    page.wavy(f, 310, 196, 420, 310, HOT, 4, 3, 10, 18)
    f.add('<g class="f" data-f="other">')
    page.wavy(f, 20, 370, 580, 370, COLD, 4, 8, 10, 18)
    f.tex(300, 402, r"\text{muu energia: läpi}", "middle", COLD, w=300)
    f.add("</g>")
    f.tex(100, 105, r"hf = \Delta E", "middle", HOT, w=190)
    f.tex(430, 262, r"\text{satunnainen suunta}", "start", HOT, w=290)
    return crop(f.svg(), 0, 75, 720, 350)


def _levels34(f, arrow_label):
    f.line(150, 90, 440, 90, INK, 4); f.line(150, 260, 440, 260, INK, 4)
    f.tex(140, 90, r"-0{,}85\,\text{eV}", "end", w=150)
    f.tex(140, 260, r"-1{,}51\,\text{eV}", "end", w=150)
    f.tex(452, 90, r"n = 4", "start", w=110)
    f.tex(452, 260, r"n = 3", "start", w=110)
    f.arrow(250, 92, 250, 256, MUTED, 6, 22)
    page.wavy(f, 270, 175, 500, 175, HOT, 4, 4, 10, 20)
    f.tex(385, 135, arrow_label, "middle", HOT, w=190)


def ex_levels():
    f = Fig("kal-ex", 340, "Vetyatomin tasot n = 4, energia -0,85 elektronivolttia, ja n = 3, energia -1,51 elektronivolttia. "
            "Atomi siirtyy tasolta 4 tasolle 3 ja lähettää fotonin.", width=600, size=30)
    _levels34(f, r"\lambda = ?")
    return crop(f.svg(), 0, 50, 570, 260)


def ex_axis():
    f = Fig("kal-exax", 330, "Aallonpituusasteikko 0-2200 nanometriä: näkyvä valo on välillä 380-750 nanometriä ja "
            "laskettu viiva noin 1900 nanometrin kohdalla infrapuna-alueella.", width=420, size=30)
    X = lambda l: 30 + l / 2200 * 360
    page.rainbow(f, "kal-exax-rb", 380, 750)
    f.rect(X(380), 80, X(750) - X(380), 140, "url(#kal-exax-rb)", INK, 2)
    f.tex((X(380) + X(750)) / 2, 52, r"\text{näkyvä}", "middle", w=130)
    f.tex(X(1700), 52, r"\text{infrapuna}", "middle", w=160)
    f.line(X(0), 220, X(2200), 220, INK, 3)
    for l in (0, 1000, 2000):
        f.line(X(l), 220, X(l), 232, INK, 2)
        f.tex(X(l), 254, fi(l), "middle", w=100)
    f.rect(X(1879) - 4, 80, 8, 140, HOT)
    f.tex(210, 300, r"\lambda\ (\text{nm})", "middle", w=140)
    return crop(f.svg(), 0, 25, 420, 300)


def fluo():
    """The page's fluorescence figure with the energy given to the molecule's vibrations named as internal energy."""
    svg = page.fluorescence()
    heat = translate(r"\text{lämpöä}")
    assert heat in svg
    svg = svg.replace(heat, translate(r"\text{sisäenergiaa}"))
    return re.sub(r'(<foreignObject x="312" y="[\d.]+" width=")[\d.]+', r"\g<1>170", svg)


def star():
    f = Fig("kal-star", 380, "Kaavakuva tähdestä: Auringon pinnan jatkuva valo kulkee kaasukehän läpi Maahan, ja "
            "kaasukehän atomit absorboivat omat aallonpituutensa.", width=600, size=30)
    f.circle(20, 190, 192, HOT_LIGHT, HOT, 3)
    f.circle(20, 190, 150, HEAT_LIGHT, HEAT, 3)
    for x, y in ((182, 108), (171, 277), (192, 160), (148, 57), (186, 245)):
        f.circle(x, y, 7, COLD)
    f.arrow(172, 190, 480, 190, HEAT, 7, 24)
    f.tex(118, 190, r"\text{pinta}", "middle", w=100)
    f.tex(400, 350, r"\text{ei mittakaavassa}", "middle", MUTED, w=280)
    f.tex(230, 30, r"\text{kaasukehä}", "start", w=200)
    f.tex(372, 150, r"\text{valo}", "middle", w=100)
    f.circle(535, 190, 36, "#2f6fbf", INK, 3)
    f.tex(535, 255, r"\text{Maa}", "middle", w=100)
    return crop(f.svg(), 0, 0, 600, 380)


FIGURES = {"title": title, "sun-lines": sun_lines, "cold-gas": cold_gas, "two-levels": two_levels, "photon": photon, "scatter": scatter,
           "ex-levels": ex_levels, "ex-axis": ex_axis, "fluo": fluo, "star": star}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
