"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Photons, electrons and light colours
as in the page's figures (figures.py of this chapter)."""
import pathlib
import re
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, COLD, GLASS, ALUMINIUM, METAL_EDGE, IRON, COPPER, HEAT_LIGHT, GOOD_LIGHT, translate

_spec = importlib.util.spec_from_file_location("fy81_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
photon, spectral, UV = page.photon, page.spectral, page.UV


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def one_line(svg):
    """Keep every label on one line when the slide enlarges it."""
    return svg.replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def ilmio():
    """The page's figure "ilmio" with the ultraviolet photons farther apart, so no electron arrow crosses a photon."""
    f = Fig("kal-ilmio", 340, "Kaavakuva, ei mittakaavassa: punaisen valon neljä fotonia, 650 nanometriä, osuvat sinkkilevyyn, "
            "eikä elektroneja irtoa. Ultraviolettivalon kaksi fotonia, 254 nanometriä, irrottavat kumpikin elektronin.", size=24)
    plate(f, 30, 262, 560, 34)
    f.tex(310, 318, r"\text{sinkkilevy}", "middle")
    f.line(292, 18, 292, 250, RULE, 2, "6 6")
    red = spectral(650)
    f.tex(34, 28, r"\text{punainen valo}", "start")
    f.tex(34, 60, r"\lambda = 650\,\text{nm}", "start", MUTED)
    for k in range(4):
        photon(f, 70 + 50 * k, 92, 112 + 50 * k, 256, red, period=650 / 40)
    f.tex(68, 168, "hf", "end", red)
    f.tex(322, 28, r"\text{ultraviolettivalo}", "start")
    f.tex(322, 60, r"\lambda = 254\,\text{nm}", "start", MUTED)
    for x in (344, 462):
        photon(f, x, 92, x + 42, 256, UV, period=254 / 40)
        f.circle(x + 66, 224, 7, COLD, WHITE, 1.5)
        f.arrow(x + 73, 217, x + 104, 180, COLD, 3, 13)
    f.tex(342, 168, "hf", "end", UV)
    f.tex(548, 238, "e^-", "start", COLD)
    f.tex(562, 154, r"\overline{v}", "start", COLD)
    return one_line(f.svg())


def energia():
    return one_line(page.energia())


def kuvaaja():
    """The page's figure with the slope label shown only with the answer (step "k")."""
    svg = one_line(page.kuvaaja())
    hit = [m for m in re.finditer(r"<foreignObject (?:(?!</foreignObject>).)*</foreignObject>", svg, re.S) if translate("kulmakerroin", tex=False) in m[0]]
    assert len(hit) == 1
    return svg[:hit[0].start()] + '<g class="f" data-f="k">' + hit[0][0] + "</g>" + svg[hit[0].end():]


def plate(f, x, y, w, h=40):
    f.rect(x, y, w, h, ALUMINIUM, INK, 3, 5)


def electron_off(f, x, y, dx, dy, r=11):
    f.arrow(x + dx * 0.2, y + dy * 0.2, x + dx, y + dy, COLD, 5, 18)
    f.circle(x, y, r, COLD, WHITE, 2)


def title():
    f = Fig("kal-title", 460, "Valon fotonit aaltoviivanuolina osuvat metallilevyyn.", size=30)
    plate(f, 40, 370, 420, 56)
    f.tex(250, 398, r"\text{metalli},\ W", "middle")
    def p():
        for k in range(3):
            photon(f, 70 + 120 * k, 60, 146 + 120 * k, 364, UV, period=26, amp=11, w=6, head=28)
        f.tex(72, 34, r"hf", "start", UV, 44)
    step(f, "p", p)
    return page_crop(f.svg(), 30, 4, 448, 434)


def page_crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _scope(f, cx):
    """An electroscope with a zinc plate on top and its leaves spread (charged)."""
    f.rect(cx - 90, 388, 180, 28, METAL_EDGE, INK, 3, 4)
    f.path(f"M{cx - 76},388 L{cx - 76},300 Q{cx - 76},236 {cx},236 Q{cx + 76},236 {cx + 76},300 L{cx + 76},388 Z", GLASS, INK, 3)
    f.rect(cx - 8, 204, 16, 34, ALUMINIUM, INK, 2)
    f.line(cx, 238, cx, 310, INK, 6)
    f.path(f"M{cx - 2},298 L{cx - 52},362 L{cx - 43},369 Z", COPPER, INK, 2)
    f.path(f"M{cx + 2},298 L{cx + 52},362 L{cx + 43},369 Z", COPPER, INK, 2)
    plate(f, cx - 90, 186, 180, 18)


def lamps():
    f = Fig("kal-lamps", 430, "Kaksi negatiiviseksi varattua elektroskooppia, joiden päällä on sinkkilevy: vasemman yllä pieni "
            "UV-C-lamppu, oikean yllä suuri punainen lamppu. Kummankin lehdet ovat erillään.", size=30)
    red = spectral(650)
    _scope(f, 150); _scope(f, 450)
    f.rect(115, 56, 70, 34, INK, None, 0, 8); f.rect(124, 88, 52, 10, UV, None, 0, 4)
    photon(f, 150, 102, 150, 182, UV, period=16, amp=8, w=4, head=20)
    f.path("M376,30 L524,30 L504,90 L396,90 Z", INK); f.rect(400, 88, 100, 14, red, None, 0, 5)
    for k in range(5):
        photon(f, 394 + 28 * k, 108, 394 + 28 * k, 182, red, period=28, amp=6, w=4, head=18)
    f.tex(150, 24, r"\text{heikko UV-C}", "middle", UV)
    f.tex(450, 10, r"\text{kirkas punainen}", "middle", red)
    return page_crop(one_line(f.svg()), 20, -14, 580, 440)


def delay():
    f = Fig("kal-delay", 420, "Himmeä UV-C-säteily osuu aaltomallin mukaan tasaisesti koko metallilevylle; yksi elektroni kerää energiaa "
            "vain pieneltä, atomin kokoiselta alalta.", size=32)
    plate(f, 40, 300, 520, 60)
    for k in range(5):
        x = 90 + 105 * k
        f.arrow(x, 70, x, 286, UV, 4, 18)
    f.rect(276, 290, 48, 14, HEAT_LIGHT, INK, 3, 2)
    f.tex(300, 28, r"\text{himmeä UV-C}", "middle", UV, 32, 300)
    f.line(300, 362, 300, 388, INK, 2.5)
    f.tex(300, 410, r"A = 1{,}0 \cdot 10^{-19}\,\text{m}^2", "middle", INK, 32, 360)
    return page_crop(one_line(f.svg()), 30, 0, 540, 436)


def photons():
    f = Fig("kal-photons", 420, "Kaksi fotonia aaltoviivanuolina: punaisella on pidempi aallonpituus ja pienempi energia, "
            "violetilla lyhyempi aallonpituus ja suurempi energia.", size=36)
    red, violet = spectral(650), spectral(405)
    f.tex(40, 50, r"\lambda = 650\,\text{nm}", "start", red)
    photon(f, 40, 130, 500, 130, red, period=92, amp=30, w=7, head=34)
    f.tex(40, 196, r"\text{pienempi } E", "start", red)
    f.tex(40, 262, r"\lambda = 405\,\text{nm}", "start", violet)
    photon(f, 40, 334, 500, 334, violet, period=57, amp=30, w=7, head=34)
    f.tex(40, 400, r"\text{suurempi } E", "start", violet)
    return page_crop(one_line(f.svg()), 20, 16, 510, 412)


def split():
    f = Fig("kal-split", 420, "Energiapylväät: fotonin energia hf jakautuu irrotustyöksi W ja elektronin suurimmaksi liike-energiaksi.", size=38)
    f.rect(100, 60, 130, 320, "#e5dbff", UV, 4, 6)
    f.tex(165, 220, "hf", "middle", UV, 52)
    f.rect(330, 180, 130, 200, "#e6e1d6", INK, 4, 6)
    f.tex(395, 280, "W", "middle", INK, 52)
    f.rect(330, 60, 130, 120, "#d0e6fb", COLD, 4, 6)
    f.tex(395, 120, r"E_\text{k,max}", "middle", COLD, 42, 130)
    f.line(60, 380, 500, 380, INK, 4)
    f.tex(165, 28, r"\text{fotoni}", "middle", MUTED)
    f.tex(395, 28, r"\text{elektroni}", "middle", MUTED)
    return page_crop(f.svg(), 60, 2, 440, 396)


def _surface(f, x0, xs):
    blue = spectral(470)
    plate(f, x0, 320, 250, 44)
    for x in xs:
        photon(f, x0 + x, 90, x0 + x + 14, 314, blue, period=16, amp=5, w=3, head=15)
    def electrons():
        for x in xs:
            electron_off(f, x0 + x + 34, 270, 16, -48, 8)
    step(f, "a", electrons)


def bright():
    f = Fig("kal-bright", 420, "Sama sininen valo himmeänä ja kirkkaana: kirkkaampana levylle tulee enemmän fotoneja ja irtoaa enemmän elektroneja.", size=32)
    _surface(f, 20, (50, 150)); _surface(f, 330, (16, 74, 132, 190))
    f.line(300, 60, 300, 370, RULE, 3, "8 8")
    f.tex(145, 50, r"\text{himmeä}", "middle")
    f.tex(455, 50, r"\text{kirkas}", "middle")
    return page_crop(f.svg(), 10, 20, 580, 360)


def _uv_on_mg(f, fid):
    plate(f, 60, 330, 480, 60)
    f.tex(300, 360, r"\text{magnesium}", "middle")
    photon(f, 120, 80, 260, 324, UV, period=28, amp=11, w=6, head=28)


def mg():
    f = Fig("kal-mg", 420, "Ultraviolettisäteily, aallonpituus 280 nanometriä, osuu magnesiumpintaan, jonka irrotustyö on 3,66 elektronivolttia.", size=36)
    _uv_on_mg(f, "mg")
    f.tex(60, 36, r"\lambda = 280\,\text{nm}", "start", UV)
    f.tex(300, 418, r"W = 3{,}66\,\text{eV}", "middle")
    electron_off(f, 300, 300, 100, -120, 14)
    f.tex(416, 160, r"\overline{v}", "start", COLD, 48)
    f.tex(322, 298, r"e^-", "start", COLD, 40)
    return page_crop(one_line(f.svg()), 40, 0, 520, 440)


def cell():
    f = Fig("kal-cell", 440, "Valokennon kytkentä: valo irrottaa katodista elektroneja, jotka lentävät anodille. Piirissä on "
            "virtamittari ja säädettävä jännite, joka hidastaa elektroneja.", size=30)
    f.rect(70, 70, 460, 190, GLASS, INK, 3, 90)
    f.rect(150, 110, 22, 110, ALUMINIUM, INK, 3, 3)
    f.rect(430, 110, 16, 110, ALUMINIUM, INK, 3, 3)
    photon(f, 252, 14, 178, 130, spectral(405), period=20, amp=8, w=4, head=20)
    for x, y in ((222, 150), (262, 196)):
        electron_off(f, x, y, 70, 0, 11)
    f.tex(148, 292, r"\text{katodi}", "end", INK, 30, 110)
    f.tex(452, 292, r"\text{anodi}", "start", INK, 30, 110)
    f.path("M161,220 L161,350 L200,350", "none", INK, 3)
    f.circle(230, 350, 30, WHITE, INK, 3); f.tex(230, 350, r"\text{A}", "middle")
    f.path("M260,350 L330,350", "none", INK, 3)
    f.line(330, 320, 330, 380, INK, 4)       # positive terminal, towards the cathode
    f.line(354, 334, 354, 366, INK, 10)      # negative terminal, towards the anode
    f.path("M354,350 L438,350 L438,220", "none", INK, 3)
    f.arrow(308, 392, 378, 308, INK, 3, 16)
    f.tex(312, 320, "+", "end"); f.tex(386, 336, "-", "start")
    f.tex(343, 418, "U", "middle", INK, 34)
    return page_crop(one_line(f.svg()), 24, 0, 540, 442)


def two_colours():
    f = Fig("kal-two", 420, "Natriumlevy ja kaksi lamppua: keltainen valo, aallonpituus 590 nanometriä, ja sininen valo, 470 nanometriä.", size=34)
    yellow, blue = spectral(590), spectral(470)
    plate(f, 40, 320, 520, 60)
    f.tex(300, 350, r"\text{natrium},\ W = 2{,}36\,\text{eV}", "middle", INK, 34, 420)
    for x, col, lam in ((150, yellow, 590), (450, blue, 470)):
        f.path(f"M{x - 52},62 L{x + 52},62 L{x + 36},104 L{x - 36},104 Z", INK)
        f.rect(x - 36, 102, 72, 14, col, None, 0, 5)
        for dx in (-24, 24):
            photon(f, x + dx, 124, x + dx, 314, col, period=lam / 18, amp=8, w=5, head=22)
    f.tex(150, 30, r"590\,\text{nm}", "middle")
    f.tex(450, 30, r"470\,\text{nm}", "middle")
    return page_crop(f.svg(), 30, 0, 540, 392)


FIGURES = {"ilmio": ilmio, "energia": energia, "kuvaaja": kuvaaja, "title": title, "lamps": lamps, "delay": delay, "photons": photons, "split": split, "bright": bright, "mg": mg,
           "cell": cell, "two-colours": two_colours}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


def _scene():
    """The page's hero without its pale tiled wall."""
    svg = page.hero()
    new = re.sub(r'<(rect|path|line)\b[^>]*(#f6f1e6|#e3dccb)[^>]*/>', "", svg)
    assert new != svg
    return new


FIGURES["scene"] = _scene
