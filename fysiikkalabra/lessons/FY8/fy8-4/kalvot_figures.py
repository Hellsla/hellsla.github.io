"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The hit patterns are drawn from the
page figures' model (figures.py sample()); colours as on the page: light red, electron blue, momentum violet."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, ICE, IRON, METAL_EDGE, ALUMINIUM, HOT, HOT_LIGHT, COLD, n

_spec = importlib.util.spec_from_file_location("fy84_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _hits(f, x, y, w, h, count, seed, r=3, both=True, color=HOT):
    f.rect(x, y, w, h, "none", INK, 3, 8)
    for xx, yy in page.sample(count, seed, both):
        if -8 <= xx <= 8:
            f.circle(x + 8 + (xx + 8) / 16 * (w - 16), y + 10 + yy * (h - 20), r, color)


def title():
    f = Fig("kal-title", 540, "Varjostin, jolle yksittäiset osumat ovat kertyneet pystysuoriksi raidoiksi.", size=28)
    _hits(f, 40, 20, 520, 500, 2600, 29, 2.8)
    return crop(f.svg(), 20, 0, 560, 540)


def _plate(f, x, cy, top, bottom, gap=44, slit=16):
    for a, b in ((top, cy - gap - slit / 2), (cy - gap + slit / 2, cy + gap - slit / 2), (cy + gap + slit / 2, bottom)):
        f.rect(x, a, 18, b - a, ALUMINIUM, INK, 2.5, 2)


def _source(f, x, cy):
    f.rect(x, cy - 36, 90, 72, IRON, INK, 3, 8)
    f.rect(x + 90, cy - 12, 14, 24, ALUMINIUM, INK, 2, 3)


def setup():
    f = Fig("kal-setup", 420, "Koejärjestely ylhäältä: lähde lähettää yhden kvantin kerrallaan kohti kahta rakoa, ja varjostin rekisteröi osuman.", size=32)
    cy = 200
    _source(f, 14, cy)
    f.circle(190, cy, 11, HOT, INK, 2)
    f.arrow(210, cy, 272, cy, INK, 4, 16)
    _plate(f, 300, cy, 40, 360)
    f.rect(540, 40, 22, 320, "none", INK, 3, 3)
    f.tex(430, cy, r"?", "middle", INK, 60)
    f.tex(62, 390, r"\text{lähde}", "middle", INK, 32)
    f.tex(309, 390, r"\text{kaksi rakoa}", "middle", INK, 32, 220)
    f.tex(548, 390, r"\text{varjostin}", "middle", INK, 32, 160)
    return crop(f.svg(), 0, 26, 634, 392)


def dual():
    f = Fig("kal-dual", 460, "Aalto kulkee molempien rakojen läpi, ja varjostimella kvantti havaitaan yhtenä pisteenä.", size=32)
    cy = 220
    for x in (50, 90, 130, 170):
        f.line(x, 70, x, 370, HOT, 4)
    _plate(f, 210, cy, 50, 390)
    for r in (40, 80, 120, 160, 200):
        for y in (cy - 44, cy + 44):
            f.path(f"M{n(228 + r * 0.5)},{n(y - r * 0.866)} A{r},{r} 0 0 1 {n(228 + r * 0.5)},{n(y + r * 0.866)}", "none", HOT_LIGHT, 3.5)
    f.rect(450, 40, 26, 380, "none", INK, 3, 3)
    f.circle(463, cy - 122, 10, HOT, INK, 2)
    f.tex(110, 430, r"\text{aalto}", "middle", INK, 34, 160)
    f.tex(495, cy - 122, r"\text{osuma}", "start", INK, 34, 130)
    return crop(f.svg(), 20, 30, 590, 430)


def two_photons():
    f = Fig("kal-two", 380, "Kaksi fotonia: fotonin A aallonpituus on puolet fotonin B aallonpituudesta.", size=36)
    for y, wl, name in ((100, 60, "A"), (270, 120, "B")):
        f.tex(40, y, r"\text{%s}" % name, "middle", INK, 44, 60)
        page.wavy(f, 90, y, 570, y, wl, 36, HOT, 5, 26)
    for x0, wl, y in ((105, 60, 158), (120, 120, 328)):
        f.line(x0, y, x0 + wl, y, INK, 2.5)
        for x in (x0, x0 + wl): f.line(x, y - 11, x, y + 11, INK, 2.5)
    f.tex(195, 160, r"\lambda_\text{A}", "start", INK, 36, 80)
    f.tex(260, 330, r"\lambda_\text{B}", "start", INK, 36, 80)
    return f.svg()


def buildup():
    f = Fig("kal-build", 470, "Varjostin 10, 200 ja 5000 osuman jälkeen: satunnaisista pisteistä kertyy raitakuvio, jonka huiput vastaavat aaltomallin intensiteettiä.", size=32, width=900)
    x0, w = 220, 660
    X = lambda x: x0 + (x + 12) / 24 * w
    for row, (count, seed) in enumerate(((10, 7), (200, 11), (5000, 13))):
        y = 10 + row * 112
        f.rect(x0, y, w, 96, "none", INK, 2.5)
        r = 4 if count == 10 else 2.6 if count == 200 else 1.2
        for xx, yy in page.sample(count, seed):
            f.circle(X(xx), y + 6 + yy * 84, r, HOT)
        f.tex(x0 - 20, y + 48, r"N = %d" % count, "end", INK, 32, 190)
    pts = [(X(x), 456 - page.inten(x) * 100) for x in [-12 + 24 * k / 480 for k in range(481)]]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", INK, 3)
    f.tex(x0 - 20, 430, r"\text{aalto}", "end", INK, 32, 190)
    return f.svg()


def momentum():
    f = Fig("kal-mom", 360, "Fotoni etenee oikealle, ja sen liikemäärä osoittaa etenemissuuntaan.", size=38)
    page.wavy(f, 40, 130, 420, 130, 46, 34, HOT, 6, 28)
    f.arrow(120, 250, 500, 250, "#7048e8", 9, 30)
    f.tex(230, 55, r"hf,\ \lambda", "middle", INK, 42, 200)
    f.tex(310, 305, r"\overline{p}", "middle", "#7048e8", 48, 80)
    return crop(f.svg(), 20, 16, 510, 330)


def second_slit():
    """Before the click only the one-slit curve; the two-slit curve comes with the answer (step "v")."""
    f = Fig("kal-slits", 545, "Osumajakauma yhden raon kanssa ja kohta x0; kahden raon jakauma paljastuu vastauksen mukana.", size=38)
    def panel(y0, title, both, step):
        yb = y0 + 200
        X = lambda x: 40 + (x + 12) / 24 * 520
        f.tex(300, y0 + 22, r"\text{%s}" % title, "middle", INK, 38, 420)
        f.arrow(40, yb, 580, yb, INK, 3, 16)
        f.line(X(1), y0 + 50, X(1), yb, "#2b8a3e", 3, "8 6")
        f.tex(X(1) + 10, yb + 30, r"x_0", "start", "#2b8a3e", 38, 70)
        f.tex(570, yb + 30, r"x", "end", INK, 38, 40)
        pts = [(X(x), yb - page.inten(x, both) * (2 if both else 1) / 2 * 150) for x in [-12 + 24 * k / 480 for k in range(481)]]
        if step: f.add(f'<g class="f" data-f="{step}">')
        f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", HOT, 4)
        if step: f.add("</g>")
    panel(0, "yksi rako", False, None)
    panel(270, "kaksi rakoa", True, "v")
    return f.svg()


def compton():
    f = Fig("kal-compton", 500, "Comptonin ilmiö, ei mittakaavassa: fotoni törmää levossa olevaan elektroniin, siroaa pidemmällä aallonpituudella, ja elektroni lähtee liikkeelle. Alla liikemäärien vektorisumma.", size=36)
    f.tex(130, 26, r"\text{ennen}", "middle", INK, 36, 160)
    f.tex(450, 26, r"\text{jälkeen}", "middle", INK, 36, 180)
    f.line(300, 10, 300, 300, METAL_EDGE, 2, "7 7")
    page.wavy(f, 12, 170, 215, 170, 22, 16, INK, 4.5, 22)
    f.tex(105, 118, r"hf", "middle", INK, 40, 80)
    f.circle(248, 170, 18, COLD, INK, 3)
    f.tex(215, 232, r"\text{levossa}", "middle", INK, 36, 170)
    page.wavy(f, 335, 160, 585, 70, 44, 16, INK, 4.5, 22)
    f.tex(540, 130, r"hf'", "start", INK, 40, 60)
    f.line(330, 170, 440, 222, MUTED, 2.5, "6 6")
    f.circle(440, 222, 18, COLD, INK, 3)
    f.arrow(460, 231, 560, 278, COLD, 5, 20)
    f.tex(405, 262, r"e^-", "middle", COLD, 40, 60)
    P = "#7048e8"
    f.arrow(60, 440, 540, 440, P, 6, 24)
    f.arrow(60, 440, 340, 342, P, 5, 22)
    f.arrow(340, 342, 540, 440, P, 5, 22)
    f.tex(170, 366, r"\overline{p}'", "middle", P, 42, 70)
    f.tex(490, 372, r"\overline{p}_e", "middle", P, 42, 80)
    f.tex(300, 476, r"\overline{p}", "middle", P, 42, 70)
    return f.svg()


def models():
    f = Fig("kal-models", 460, "Fotonin neljä mallia: kentän tila aaltona, kentän kvantti energiapakettina, kvanttihiukkanen yhtenä osumana ja vuorovaikutuksen välittäjä kahden varauksen välillä.", size=30)
    for x, y in ((0, 0), (302, 0), (0, 232), (302, 232)):
        f.rect(x + 2, y + 2, 294, 224, ICE, METAL_EDGE, 2, 12)
    # field state
    page.wavy(f, 30, 85, 270, 85, 60, 34, HOT, 5, 20)
    f.tex(149, 190, r"\text{kentän tila}", "middle", INK, 30, 290)
    # quantum of the field
    for k in range(3):
        f.line(360, 130 - k * 45, 540, 130 - k * 45, INK, 3)
    f.arrow(450, 40, 450, 82, HOT, 6, 18)
    f.tex(492, 62, r"hf", "middle", HOT, 32, 60)
    f.tex(451, 190, r"\text{kentän kvantti}", "middle", INK, 30, 290)
    # quantum particle
    f.rect(70, 260, 160, 115, "none", INK, 2.5, 6)
    f.circle(150, 316, 12, HOT, INK, 2)
    f.tex(149, 422, r"\text{kvanttihiukkanen}", "middle", INK, 30, 290)
    # mediator
    for x, s in ((350, "-"), (552, "-")):
        f.circle(x, 318, 24, COLD, INK, 2.5)
        f.line(x - 11, 318, x + 11, 318, WHITE, 5)
    page.wavy(f, 378, 318, 524, 318, 36, 18, HOT, 5, 2)
    f.tex(451, 422, r"\text{välittäjä}", "middle", INK, 30, 290)
    return f.svg()


def _laser(f, x, cy):
    f.rect(x, cy - 40, 170, 80, ALUMINIUM, INK, 3, 10)
    f.rect(x + 170, cy - 18, 20, 36, IRON, INK, 2.5, 3)
    f.circle(x + 36, cy, 9, "#1971c2", INK, 2)


def laser():
    f = Fig("kal-laser", 400, "Sininen laser, aallonpituus 450 nanometriä; himmennyssuodattimen jälkeen valon teho on hyvin pieni, ja valo osuu kahteen rakoon.", size=36)
    cy = 190
    _laser(f, 14, cy)
    f.line(204, cy, 290, cy, "#1971c2", 7)
    f.rect(290, cy - 80, 28, 160, MUTED, INK, 3, 6)
    f.path(f"M318,{cy - 18} L510,{cy - 62} L510,{cy + 62} L318,{cy + 18} Z", fill="#1971c2", extra='fill-opacity="0.2"')
    _plate(f, 510, cy, 60, 320)
    f.tex(130, 100, r"\lambda = 450\,\text{nm}", "middle", INK, 36, 300)
    f.tex(304, 310, r"\text{suodatin}", "middle", INK, 34, 200)
    f.tex(519, 355, r"\text{raot}", "middle", INK, 34, 100)
    return crop(f.svg(), 0, 56, 600, 326)


def _laser_known():
    f = Fig("kal-laserk", 420, "Sininen laser, 450 nanometriä; suodattimen jälkeen leveä säde peittää molemmat raot, ja fotoneja tulee yksitellen.", size=36)
    cy = 170
    _laser(f, 14, cy)
    f.line(204, cy, 290, cy, "#1971c2", 7)
    f.rect(290, cy - 80, 28, 160, MUTED, INK, 3, 6)
    f.path(f"M318,{cy - 18} L540,{cy - 62} L540,{cy + 62} L318,{cy + 18} Z", fill="#1971c2", extra='fill-opacity="0.2"')
    f.circle(420, cy, 11, "#1971c2", INK, 2)
    f.arrow(350, cy - 50, 480, cy - 50, INK, 4, 16)
    f.tex(415, cy - 85, r"c", "middle", INK, 40, 60)
    _plate(f, 540, cy, 40, 300)
    f.tex(130, 80, r"\lambda = 450\,\text{nm}", "middle", INK, 36, 300)
    f.tex(330, 340, r"P = 2{,}0 \cdot 10^{-13}\,\text{W}", "middle", INK, 36, 380)
    return crop(f.svg(), 0, 36, 600, 332)


def push():
    f = Fig("kal-push", 460, "Valo työntää pintaa: musta pinta absorboi fotonin, ja voima on P jaettuna c:llä; peili heijastaa fotonin, ja voima on kaksinkertainen.", size=34)
    for y, mirror in ((110, False), (340, True)):
        f.rect(360, y - 80, 34, 160, ALUMINIUM if mirror else INK, INK, 3, 4)
        if mirror:
            page.wavy(f, 60, y - 55, 356, y - 55, 40, 16, HOT, 5, 22)
            page.wavy(f, 356, y - 10, 60, y - 10, 40, 16, HOT, 5, 22)
        else:
            page.wavy(f, 60, y - 35, 356, y - 35, 40, 16, HOT, 5, 22)
        length = 180 if mirror else 90
        f.arrow(360 - length, y + 45, 359, y + 45, "#c92a2a", 9, 28)     # a pushing force: its tip touches the lit face
        f.circle(360, y + 45, 7, "#c92a2a")
    f.tex(190, 30, r"\text{musta pinta}", "middle", INK, 34, 260)
    f.tex(235, 155, r"\overline{F}", "middle", "#c92a2a", 44, 80)
    f.tex(190, 236, r"\text{peili}", "middle", INK, 34, 200)
    f.tex(125, 385, r"2\overline{F}", "middle", "#c92a2a", 44, 100)
    return f.svg()


def lasers():
    f = Fig("kal-lasers", 420, "Punainen ja sininen laser, joiden teho on sama.", size=36)
    for y, col, name in ((110, HOT, "punainen"), (300, "#1971c2", "sininen")):
        _laser(f, 20, y)
        f.circle(56, y, 9, col, INK, 2)
        f.line(212, y, 560, y, col, 12)
        f.tex(390, y - 44, r"\text{%s},\ P" % name, "middle", col, 40, 340)
    return crop(f.svg(), 0, 30, 590, 340)


def paths():
    f = Fig("kal-paths", 420, "Yksi elektroni lähteestä kohti kahta rakoa: kulkeeko se vain toisen raon kautta?", size=36)
    cy = 210
    _source(f, 14, cy)
    _plate(f, 290, cy, 40, 380, 70, 26)
    f.line(120, cy, 290, cy - 70, COLD, 4, "10 9")
    f.line(120, cy, 290, cy + 70, COLD, 4, "10 9")
    f.line(308, cy - 70, 468, cy, COLD, 4, "10 9")
    f.line(308, cy + 70, 468, cy, COLD, 4, "10 9")
    f.circle(140, cy, 13, COLD, INK, 2)
    _hits(f, 470, 40, 210, 340, 1100, 41, 1.6, color=COLD)
    f.tex(240, cy, r"?", "middle", INK, 64, 60)
    return crop(f.svg(), 0, 26, 692, 368)


FIGURES = {"second-slit": second_slit, "compton": compton, "buildup": buildup, "momentum": momentum, "title": title, "setup": setup, "dual": dual, "two-photons": two_photons, "models": models, "laser": laser,
           "laser-known": _laser_known, "push": push, "lasers": lasers, "paths": paths}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


def _screens():
    """The page's build-up figure with the screens in the slide's own colour."""
    svg = page.buildup()
    new = svg.replace('fill="#ffffff"', 'fill="none"').replace("background:#ffffff;", "")
    assert new != svg
    return new


FIGURES["screens"] = _screens
