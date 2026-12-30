"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Light in its real colour and photons as
wavy arrows, as in the chapter's figures.py (imported, never changed)."""
import importlib.util
import math
import pathlib
import re
from figlib import Fig, Axes, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, ALUMINIUM, METAL_EDGE, IRON, COLD, COLD_LIGHT, HOT, translate

spec = importlib.util.spec_from_file_location("fy86_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
photon, spectral = page.photon, page.spectral


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def led(f, x, y, col, lit, s=1.0):
    """An LED seen from the side: dome, rim and two legs; (x, y) is the middle of the rim."""
    f.line(x - 14 * s, y, x - 14 * s, y + 70 * s, METAL_EDGE, 5 * s)
    f.line(x + 14 * s, y, x + 14 * s, y + 90 * s, METAL_EDGE, 5 * s)
    f.path(f"M{x - 36 * s},{y} L{x - 36 * s},{y - 52 * s} A{36 * s},{36 * s} 0 0 1 {x + 36 * s},{y - 52 * s} L{x + 36 * s},{y} Z",
           col if lit else COLD_LIGHT, INK, 3, extra="" if lit else 'fill-opacity="0.8"')
    f.rect(x - 44 * s, y - 4 * s, 88 * s, 13 * s, col, INK, 3, 3)


def title():
    f = Fig("kal86-title", 460, "Kolme LEDiä, punainen, vihreä ja sininen, loistavat ja lähettävät fotoneja.", size=34)
    for x, lam, key in ((120, 630, "r"), (300, 525, "g"), (480, 470, "b")):
        col = spectral(lam)
        led(f, x, 300, col, True, 1.45)
        f.add(f'<g class="f" data-f="{key}">')
        for dx, ang in ((-30, -20), (0, 0), (30, 20)):
            a = math.radians(ang - 90)
            x0, y0 = x + dx, 168 - (14 if dx == 0 else 0)
            photon(f, x0, y0, x0 + 115 * math.cos(a), y0 + 115 * math.sin(a), col, period=lam / 30, amp=6, w=4, head=18)
        f.add("</g>")
    f.tex(300, 20, "hf", "middle", INK, 40)
    return crop(f.svg(), 35, -10, 530, 450)


def six():
    f = Fig("kal86-six", 420, "Kuusi eriväristä LEDiä rinnakkain samassa jännitteessä 2,20 V; suojavastukset on jätetty pois kuvasta. Yksikään ei vielä loista.", size=32)
    xs = [60 + 96 * i for i in range(6)]
    f.line(46, 90, 526, 90, HOT, 6); f.line(74, 340, 554, 340, INK, 6)
    for x, (name, lam, _) in zip(xs, page.LEDS):
        col = spectral(lam)
        f.line(x - 14, 90, x - 14, 190, METAL_EDGE, 5); f.line(x + 14, 250, x + 14, 340, METAL_EDGE, 5)
        f.path(f"M{x - 30},{240} L{x - 30},{195} A30,30 0 0 1 {x + 30},{195} L{x + 30},{240} Z", col, INK, 3, extra='fill-opacity="0.45"')
        f.rect(x - 36, 237, 72, 13, col, INK, 3, 3)
    f.tex(300, 40, r"U = 2{,}20\,\text{V}", "middle", INK, 36, 300)
    f.tex(108, 385, r"\text{punainen}", "middle", spectral(630))
    f.tex(492, 385, r"\text{violetti}", "middle", spectral(405))
    return crop(f.svg(), 14, 8, 572, 405)


def circuit():
    f = Fig("kal86-circ", 420, "Kytkentä: säädettävä jännitelähde, suojavastus, virtamittari ja LED sarjassa; jännitemittari LEDin napojen välissä.", size=30)
    L, R, T, B = 90, 400, 100, 340
    f.path(f"M{L},{T} L{R},{T} L{R},{B} L{L},{B} Z", "none", INK, 4)
    # source with an arrow: adjustable
    f.circle(L, 220, 36, WHITE, INK, 4); f.tex(L, 205, "+", "middle"); f.tex(L, 236, "-", "middle")
    f.arrow(L - 48, 262, L + 50, 172, INK, 3, 14)
    # resistor
    f.rect(150, T - 20, 90, 40, WHITE, INK, 4)
    f.tex(195, 45, r"\text{suojavastus}", "middle")
    # ammeter
    f.circle(320, T, 34, WHITE, INK, 4); f.tex(320, T, r"\text{A}", "middle")
    # LED (diode symbol) with two photons
    f.rect(R - 30, 190, 60, 60, WHITE)
    f.path(f"M{R - 26},{195} L{R + 26},{195} L{R},{240} Z", spectral(630), INK, 4)
    f.line(R - 28, 242, R + 28, 242, INK, 5); f.line(R, 188, R, 196, INK, 4); f.line(R, 242, R, 252, INK, 4)
    for dy in (0, 30):
        photon(f, R - 36, 200 + dy, R - 100, 180 + dy, spectral(630), period=14, amp=5, w=3, head=14)
    # voltmeter across the LED
    f.path(f"M{R},{160} L{510},{160} L{510},{285} L{R},{285}", "none", INK, 4)
    f.circle(R, 160, 6, INK); f.circle(R, 285, 6, INK)
    f.circle(510, 222, 34, WHITE, INK, 4); f.tex(510, 222, r"\text{V}", "middle")
    f.tex(250, 385, r"\text{säädettävä jännitelähde}", "middle")
    return crop(f.svg(), 24, 14, 540, 395)


def energy():
    f = Fig("kal86-en", 420, "Kaavakuva: kaksi likimain yhtä korkeaa energiapylvästä; elektronin jännitteestä saama energia e U k on hieman pienempi kuin LEDistä lähtevän fotonin energia h f.", size=36)
    col = spectral(630)
    f.line(50, 350, 550, 350, INK, 4)
    f.rect(90, 121, 110, 229, COLD, INK, 3)
    f.rect(290, 110, 110, 240, col, INK, 3)
    f.tex(145, 86, r"eU_\text{k}", "middle", COLD, 46)
    f.tex(345, 75, "hf", "middle", col, 46)
    f.tex(245, 230, r"\approx", "middle", INK, 52)
    f.tex(145, 390, r"\text{elektroni}", "middle")
    f.tex(345, 390, r"\text{fotoni}", "middle")
    photon(f, 420, 200, 560, 200, col, period=26, amp=10, w=5, head=24)
    return crop(f.svg(), 40, 30, 540, 390)


def offset():
    f = Fig("kal86-off", 420, "Kaavakuva, ei mittakaavassa: mallin suora kulkee origon kautta, mitattu suora on sen suuntainen mutta hieman alempana ja leikkaa pystyakselin nollan alapuolella.", size=30)
    ox, oy = 90, 300
    f.arrow(ox - 10, oy, 530, oy, INK, 3, 15)
    f.arrow(ox, 400, ox, 45, INK, 3, 15)
    f.tex(545, oy, "f", "start", INK, 36)
    f.tex(ox + 16, 40, r"U_\text{k}", "start", INK, 36)
    f.line(ox, oy, 470, 80, MUTED, 4, "10 8")
    f.line(ox, oy + 50, 510, oy + 50 - 420 * (220 / 380), INK, 5)
    f.tex(320, 105, r"\text{malli}", "end", MUTED)
    f.tex(400, 230, r"\text{mitattu}", "start", INK)
    f.tex(ox - 14, oy - 20, "0", "end")
    f.circle(ox, oy + 50, 8, HOT)
    f.tex(300, 385, r"\text{ei mittakaavassa}", "middle", MUTED)
    return crop(f.svg(), 45, 14, 540, 395)


def _line(solution):
    f = Fig("kal86-ex" + ("s" if solution else ""), 420, "Kuvaaja: kynnysjännite taajuuden funktiona; sovitettu suora kulkee pisteiden (4,50 kertaa 10 potenssiin 14 Hz; 1,74 V) ja (7,50 kertaa 10 potenssiin 14 Hz; 2,96 V) kautta.", size=30)
    ax = Axes(f, (90, 350), (470, 60), x=(4, 8), y=(1.5, 3.5), xticks=[5, 6, 7, 8], yticks=[2.0, 2.5, 3.0, 3.5],
              xlabel="", ylabel=r"U_\text{k}\ (\text{V})", xfmt=lambda v: fi(v), yfmt=lambda v: fi(v, 1))
    f.tex(ax.x0, ax.y0 + 24, "4", "middle"); f.tex(ax.x0 - 12, ax.y0, fi(1.5, 1), "end")
    f.tex(300, 415, r"f\ (10^{14}\,\text{Hz})", "middle")
    k = 1.22 / 3.0
    line = lambda x: 1.74 + k * (x - 4.5)
    ax.line([(4.15, line(4.15)), (7.85, line(7.85))], INK, 4)
    if solution:
        f.line(ax.X(4.5), ax.Y(1.74), ax.X(7.5), ax.Y(1.74), MUTED, 3, "9 7")
        f.line(ax.X(7.5), ax.Y(1.74), ax.X(7.5), ax.Y(2.96), MUTED, 3, "9 7")
        f.tex(ax.X(6), ax.Y(1.74) - 26, r"\Delta f", "middle", INK, 34)
        f.tex(ax.X(7.5) + 14, ax.Y(2.3), r"\Delta U_\text{k}", "start", INK, 34)
    for x, y in ((4.5, 1.74), (7.5, 2.96)):
        ax.point(x, y, HOT, 10)
    if not solution:
        f.tex(ax.X(4.5) + 26, ax.Y(1.74) + 14, r"(4{,}50;\ 1{,}74)", "start")
        f.tex(ax.X(7.5) - 14, ax.Y(2.96) - 24, r"(7{,}50;\ 2{,}96)", "end")
    return crop(f.svg(), 20, 0, 560, 436)


def sovitus():
    """The page's figure with the slope label on one line when the slide enlarges it."""
    svg = page.sovitus()
    slope = re.escape(translate("kulmakerroin ", tex=False).strip())
    new, count = re.subn(r'(<foreignObject x="[\d.]+" y="[\d.]+" width=")[\d.]+("(?=(?:(?!</foreignObject>).)*' + slope + '))', r'\g<1>300\2', svg)
    assert count == 1
    old = r"k = \tfrac{h}{e}"
    assert old in new
    return new.replace(old, r"k \approx \tfrac{h}{e}").replace("padding:0 5px", "white-space:nowrap;padding:0 5px")


def ex_line():
    return _line(False)


def ex_sol():
    return _line(True)


FIGURES = {"title": title, "six": six, "circuit": circuit, "energy": energy, "offset": offset, "sovitus": sovitus, "ex-line": ex_line, "ex-sol": ex_sol}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


# the page's figures with the English labels clear of the energy and intensity axes
def _page():
    spec = importlib.util.spec_from_file_location("page_figures_fy8_6", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES


def _nudge(svg, contains, old, new):
    return re.sub(r'<foreignObject\b(?:(?!</foreignObject>).)*</foreignObject>',
                  lambda m: m[0].replace(old(m[0]), new(m[0]), 1) if contains in m[0] else m[0], svg, flags=re.S)


def _bands():
    """The energy axis 20 units further left, so the longer English band name does not reach it."""
    svg = _page()["vyot"]()
    for old, new in (('x1="26" y1="300" x2="26"', 'x1="6" y1="300" x2="6"'), ('M26,34 L32,47 L20,47', 'M6,34 L12,47 L0,47'),
                     ('<foreignObject x="40" y="19.5"', '<foreignObject x="18" y="19.5"')):
        assert old in svg, old
        svg = svg.replace(old, new)
    return svg


def _spectra():
    x = lambda s: re.search(r' x="([\d.-]+)"', s)[1]
    return _nudge(_page()["spektrit"](), translate(r"\text{hehkulamppu}"), lambda s: f' x="{x(s)}"', lambda s: f' x="{float(x(s)) + 16}"')


FIGURES["bands"] = _bands
FIGURES["spectra"] = _spectra

