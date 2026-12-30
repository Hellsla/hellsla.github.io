"""Figures only the lesson slides of fy8-3 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Line colours and the
photon as in the page's figures (figures.py); levels E_n = -13,6 eV / n² are to scale from n = 2 up, the gap to n = 1
is shortened and marked with a break."""
import importlib.util
import math
import pathlib
from figlib import Fig, INK, MUTED, WHITE, HEAT, HOT, COLD

_spec = importlib.util.spec_from_file_location("fy83_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
LINE, photon, electron, En = page.LINE, page.photon, page.electron, page.En
ENERGY = {1: r"-13{,}6\,\text{eV}", 2: r"-3{,}40\,\text{eV}", 3: r"-1{,}51\,\text{eV}", 4: r"-0{,}85\,\text{eV}"}

Y0, K, Y1 = 60, 105, 500                                   # y of E = 0, px per eV, y of n = 1


def Y(m):
    return Y1 if m == 1 else Y0 - K * En(m)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def ladder(f, x0, x1, names=True, energies=True, low=True):
    """Level lines from x0 to x1 with "n = k" on the left and the energy on the right."""
    f.line(x0, Y0, x1, Y0, INK, 2.5, "9 6")
    for m in ([1] if low else []) + [2, 3, 4, 5, 6]:
        f.line(x0, Y(m), x1, Y(m), INK, 3.5 if m < 5 else 2.5)
    for m in ([1] if low else []) + [2, 3, 4]:
        if names: f.tex(x0 - 14, Y(m), f"n = {m}", "end", INK, 32, 110)
        if energies: f.tex(x1 + 14, Y(m), ENERGY[m], "start", INK, 32, 170)
    if energies: f.tex(x1 + 14, Y0, r"0\,\text{eV}", "start", INK, 32, 110)
    if low:
        xm = x0 + 24
        f.path(f"M{xm - 16},459 L{xm + 16},447 M{xm - 16},473 L{xm + 16},461", stroke=INK, w=3)


def title():
    f = Fig("kal83-title", 540, "Vetyatomin energiatasot: elektroni putoaa tasolta 3 tasolle 2, ja atomista lähtee fotoni.", size=34)
    ladder(f, 110, 330, energies=False)
    def jump():
        f.arrow(250, Y(3), 250, Y(2) - 2, COLD, 6, 22)
        electron(f, 250, Y(3), 13)
    def out():
        photon(f, 268, 300, 540, 300, HOT, 6, 14, None, 28)
    def lab():
        f.tex(455, 248, "hf", "middle", HOT, 46, 100)
    step(f, "j", jump); step(f, "p", out); step(f, "h", lab)
    return f.svg()


def _band(f, x0, y, w, h, labels=True, size=40):
    """The four visible lines on a dark band, on a true wavelength scale 380-690 nm."""
    f.rect(x0, y, w, h, "#111827", None, 0, 12)
    for m, lam in ((6, 410), (5, 434), (4, 486), (3, 656)):
        x = x0 + (lam - 380) / 310 * w
        f.rect(x - 6, y + 10, 12, h - 20, LINE[m])
        if labels:
            row = y - 30 if m != 5 else y + h + 34
            f.tex(x, row, str(lam), "middle", INK, size, 100)


def lines():
    f = Fig("kal83-lines", 330, "Vedyn näkyvä spektri: tummalla pohjalla neljä viivaa, 410, 434, 486 ja 656 nanometriä.", size=40)
    _band(f, 30, 80, 540, 150)
    f.tex(300, 305, r"\lambda\ (\text{nm})", "middle", INK, 36, 200)
    return f.svg()


def levels():
    f = Fig("kal83-lv", 540, "Vetyatomin energiatasot n = 1, 2, 3 ja 4 sekä energia nolla; tasot tihenevät ylöspäin.", size=32)
    ladder(f, 130, 420)
    return f.svg()


def emit():
    f = Fig("kal83-emit", 440, "Elektroni siirtyy ylemmältä tasolta alemmalle, ja atomista lähtee yksi fotoni.", size=40)
    for y, name in ((90, r"E_\text{y}"), (340, r"E_\text{a}")):
        f.line(40, y, 300, y, INK, 4)
        f.tex(318, y, name, "start", INK, 44, 90)
    f.circle(150, 90, 14, WHITE, COLD, 3)
    f.arrow(150, 108, 150, 322, COLD, 6, 22)
    electron(f, 150, 340, 15)
    photon(f, 176, 215, 570, 215, HEAT, 6, 15, None, 28)
    f.tex(440, 158, "hf", "middle", HEAT, 48, 100)
    return f.svg()


def mistake():
    f = Fig("kal83-mis", 540, "Vetyatomin tasot 2 ja 4; fotonin energia on tasojen erotus, ei yhden tason energia.", size=32)
    ladder(f, 130, 420, low=False)
    def diff():
        f.arrow(280, Y(4), 280, Y(2) - 2, LINE[4], 7, 24)
        f.tex(300, 300, r"2{,}55\,\text{eV}", "start", INK, 40, 180)
    step(f, "ans", diff)
    return f.svg().replace('viewBox="0 0 600 540"', 'viewBox="0 0 600 440"')


def series():
    f = Fig("kal83-ser", 540, "Vetyatomin siirtymäsarjat: tasolle 1 päättyvät Lymanin, tasolle 2 Balmerin ja tasolle 3 Paschenin sarja.", size=32)
    ladder(f, 110, 560, energies=False)
    def lyman():
        for x, m in ((150, 2), (184, 3), (218, 4)):
            f.arrow(x, Y(m), x, Y(1) - 2, INK, 5, 18)
    def balmer():
        for x, m in ((300, 3), (336, 4), (372, 5), (408, 6)):
            f.arrow(x, Y(m), x, Y(2) - 2, LINE[m], 5, 18)
    def paschen():
        for x, m in ((480, 4), (514, 5)):
            f.arrow(x, Y(m), x, Y(3) - 2, "#7a4b2a", 5, 16)
    step(f, "l", lyman); step(f, "b", balmer); step(f, "p", paschen)
    return f.svg()


def _red(f, answer):
    ladder(f, 110, 320, low=False)
    f.arrow(200, Y(3), 200, Y(2) - 2, HOT, 7, 24)
    electron(f, 200, Y(3), 13)
    photon(f, 222, 300, 560, 300, HOT, 6, 14, None, 28)
    f.tex(470, 348, answer, "middle", HOT, 42, 220)


def red():
    f = Fig("kal83-red", 440, "Elektroni siirtyy tasolta 3 tasolle 2, ja syntyy punaisen viivan fotoni; aallonpituutta kysytään.", size=32)
    _red(f, r"\lambda = \,?")
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="-20 25 620 385"')


def red_done():
    f = Fig("kal83-redd", 440, "Siirtymä tasolta 3 tasolle 2 tuottaa punaisen fotonin, aallonpituus 656 nanometriä.", size=32)
    _red(f, r"656\,\text{nm}")
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="-20 25 620 385"')


def photon_in():
    f = Fig("kal83-in", 440, "Perustilassa oleva vetyatomi ja siihen saapuva fotoni, energia 11,0 elektronivolttia; tasot 1, 2 ja 3 mittakaavassa.", size=34)
    top, k = 50, 26
    y = lambda m: top - k * En(m)
    f.line(415, top, 540, top, INK, 2.5, "9 6")
    for m in (1, 2, 3):
        f.line(415, y(m), 540, y(m), INK, 4)
    for m, dy in ((1, 0), (2, 0), (3, -4)):
        f.tex(556, y(m) + dy, str(m), "start", INK, 34, 40)
    f.tex(556, top - 14, "0", "start", MUTED, 34, 40)
    electron(f, 470, y(1), 15)
    photon(f, 20, y(1), 405, y(1), HEAT, 6, 15, None, 28)
    f.tex(160, y(1) - 80, r"hf = 11{,}0\,\text{eV}", "middle", HEAT, 36, 300)
    return f.svg()


def absorb():
    """The page's three cases, drawn with larger labels."""
    f = Fig("kal83-abs", 540, "Kolme tilannetta: 10,2 eV:n fotoni absorboituu, 11,0 eV:n fotoni menee läpi ja 14,0 eV:n fotoni ionisoi atomin.", size=30)
    top, k = 70, 22
    y = lambda e: top - k * e
    for x in (200, 400):
        f.line(x, 20, x, 520, MUTED, 1.5, "6 6")
    for i, (e, cap) in enumerate(((r"10{,}2", "absorboituu"), (r"11{,}0", "menee läpi"), (r"14{,}0", "ionisoi"))):
        x0 = 200 * i
        f.line(x0 + 45, top, x0 + 180, top, INK, 2.5, "8 6")
        for m in (1, 2, 3):
            f.line(x0 + 45, y(En(m)), x0 + 180, y(En(m)), INK, 3.5)
        ex, y1 = x0 + 135, y(En(1))
        if i == 1:
            photon(f, x0 + 12, y1 + 40, x0 + 188, y1 + 40, HEAT, 4, 8, None, 20)
            electron(f, ex, y1, 11)
        else:
            photon(f, x0 + 12, y1 + 58, ex - 14, y1 + 14, HEAT, 4, 8, None, 20)
            f.circle(ex, y1, 11, WHITE, COLD, 3)
            yt = y(En(2)) if i == 0 else y(14.0 - 13.6)
            f.arrow(ex, y1 - 14, ex, yt + 12, COLD, 4, 16)
            electron(f, ex, yt, 11)
        f.tex(x0 + 100, 458, e + r"\,\text{eV}", "middle", HEAT, 34, 180)
        f.tex(x0 + 100, 506, r"\text{%s}" % cap, "middle", INK, 30, 195)
    for m, dy in ((1, 0), (2, 2), (3, -4)):
        f.tex(32, y(En(m)) + dy, str(m), "end", INK, 30, 30)
    f.tex(32, top - 16, "0", "end", MUTED, 30, 30)
    return f.svg()


def bohr():
    """Bohr's model as on the page (radii 1 : 4 : 9, jump 3 -> 2), larger, with the labels clear of the orbits."""
    f = Fig("kal83-bohr", 540, "Bohrin malli: protonin ympärillä sallitut radat n = 1, 2 ja 3; elektroni siirtyy radalta 3 radalle 2, ja lähtee fotoni.", size=30)
    cx, cy, r1 = 235, 250, 25
    for m in (1, 2, 3):
        f.circle(cx, cy, r1 * m * m, "none", MUTED, 3)
    f.circle(cx, cy, 11, HOT, INK, 2)
    a = math.radians(24)
    xa, ya = cx + 225 * math.cos(a), cy - 225 * math.sin(a)
    xb, yb = cx + 100 * math.cos(a), cy - 100 * math.sin(a)
    f.circle(xa, ya, 12, WHITE, COLD, 3)
    f.arrow(xa - 16, ya + 8, xb + 16, yb - 8, COLD, 4, 18)
    electron(f, xb, yb, 12)
    photon(f, xa + 32, ya + 14, 590, 285, HEAT, 5, 10, None, 24)
    f.tex(562, 178, "hf", "middle", HEAT, 40, 60)
    f.tex(cx + 24, cy + 4, r"p^+", "start", HOT, 34, 60)
    f.tex(cx, cy + 162, r"n = 2", "middle", INK, 32, 110)
    f.tex(cx, 510, r"n = 3", "middle", INK, 32, 110)
    lx, ly = cx - r1 * math.cos(math.radians(45)), cy - r1 * math.sin(math.radians(45))
    f.line(lx, ly, 70, 62, MUTED, 2)
    f.tex(62, 36, r"n = 1", "middle", INK, 32, 110)
    return f.svg()


FIGURES = {"title": title, "lines": lines, "levels": levels, "emit": emit, "mistake": mistake, "series": series,
           "absorb": absorb, "bohr": bohr, "red": red, "red-done": red_done, "photon-in": photon_in}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
