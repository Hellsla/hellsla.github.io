"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: light rays
pink, the film glass-blue; the interference colours are computed with the page figure's own film_colour."""
import math
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, GLASS, GOOD_LIGHT, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, n


def _page():
    spec = importlib.util.spec_from_file_location("fy714_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


P = _page()
RAY = P.RAY
FILM_COAT = "#e2daf2"
GLASS_DEEP = "#cfe4f6"


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    f = Fig("kal14-title", 472, "Saippuakuplia, joiden pinnassa on kalvon paksuudesta laskettuja interferenssivärejä.", width=460, size=30)
    f.rect(0, 0, 460, 472, "#101a2b", None, 0, 18)
    f.add('<g transform="translate(0 6)">')
    P._bubble(f, "kal14-b1", 205, 250, 185, 30, 900, 0.95)
    P._bubble(f, "kal14-b2", 385, 80, 58, 150, 700, 0.95)
    P._bubble(f, "kal14-b3", 80, 64, 36, 200, 650, 0.95)
    f.add("</g>")
    return f.svg()


def _rays(f, A, yb, top, th=22, two=True):
    """In-ray and reflected rays 1 and 2, drawn slanted only so that they separate. Returns the x of ray 1 and ray 2 at the top."""
    yt = A[1]
    t = math.radians(th); b = math.asin(math.sin(t) / 1.33)
    B = (A[0] + (yb - yt) * math.tan(b), yb); C = (A[0] + 2 * (yb - yt) * math.tan(b), yt)
    up = (yt - top) * math.tan(t)
    P.ray(f, [(A[0] - up, top), A], w=5, arrow_at=0)
    P.ray(f, [A, (A[0] + up, top)], w=5, arrow_at=0)
    if two: P.ray(f, [A, B, C, (C[0] + up, top)], w=5, arrow_at=[0, 2])
    return A, B, C, up


def film():
    f = Fig("kal14-film", 520, "Saippuakalvo poikkileikkauksena: säde 1 heijastuu yläpinnasta ja säde 2 alapinnasta.", size=34)
    yt, yb = 210, 340
    f.rect(0, yt, 600, yb - yt, GLASS)
    f.line(0, yt, 600, yt, INK, 3); f.line(0, yb, 600, yb, INK, 3)
    A, B, C, up = _rays(f, (210, yt), yb, 70)
    P.ray(f, [B, (B[0] + 55, yb + 140)], w=3, opacity=0.45)
    f.tex(A[0] + up, 38, "1", "middle", INK, 38, 40)
    f.tex(C[0] + up + 8, 38, "2", "middle", INK, 38, 40)
    P.dim_arrow(f, 90, yt, yb)
    f.tex(66, 276, "d", "end", INK, 38, 40)
    f.tex(590, 150, r"\text{ilma}", "end", INK, 34)
    f.tex(590, 276, r"\text{saippuakalvo}", "end", INK, 34, 260)
    f.tex(590, 440, r"\text{ilma}", "end", INK, 34)
    return f.svg()


def _wave(f, x0, x1, y, amp, L, color, w=5, shift=0.0):
    pts = []
    for i in range(241):
        x = x0 + (x1 - x0) * i / 240
        pts.append((x, y - amp * math.sin(2 * math.pi * (x - x0) / L + shift)))
    d = "M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts)
    f.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w:g}" stroke-linejoin="round" stroke-linecap="round"/>')


def _span(f, x0, x1, y):
    f.line(x0, y, x1, y, INK, 3)
    for x in (x0, x1): f.line(x, y - 12, x, y + 12, INK, 3)


def wavelength():
    f = Fig("kal14-wl", 500, "Sama valo ilmassa ja saippuakalvossa: kalvossa aallonpituus on lyhyempi.", size=34)
    f.tex(20, 34, r"\text{ilmassa}", "start", INK, 34)
    _wave(f, 20, 580, 120, 45, 266, RAY)
    _span(f, 86.5, 352.5, 188)
    f.tex(219.5, 228, r"\lambda = 550\,\text{nm}", "middle", INK, 34, 300)
    f.rect(0, 262, 600, 238, GLASS, None, 0, 10)
    f.tex(20, 296, r"\text{saippuakalvossa}", "start", INK, 34, 320)
    _wave(f, 20, 580, 376, 45, 200, RAY)
    _span(f, 70, 270, 440)
    f.tex(170, 476, r"\lambda : n", "middle", INK, 34, 160)
    return f.svg()


def extra_path():
    f = Fig("kal14-path", 420, "Aalto 2 kulkee kalvon läpi edestakaisin: lisämatka on kaksi kertaa kalvon paksuus.", size=36)
    yt, yb = 110, 320
    f.rect(0, yt, 600, yb - yt, GLASS)
    f.line(0, yt, 600, yt, INK, 3); f.line(0, yb, 600, yb, INK, 3)
    P.ray(f, [(230, 40), (230, yb)], w=6, arrow_at=0)
    P.ray(f, [(310, yb), (310, 40)], w=6, arrow_at=0)
    P.ray(f, [(230, yb), (310, yb)], w=6)
    f.tex(200, 215, "d", "end", INK, 40, 40)
    f.tex(340, 215, "d", "start", INK, 40, 40)
    P.dim_arrow(f, 130, yt, yb)
    f.tex(104, 215, "d", "end", INK, 40, 40)
    f.tex(270, 374, r"\text{lisämatka } 2d", "middle", INK, 40, 300)
    return f.svg()


def _disc(label, fill, bands=False):
    def draw():
        f = Fig(f"kal14-opt-{label[0]}{len(label)}", 330, "Vaihtoehto: kalvo näyttää seuraavalta: " + label + ".", width=440, size=40)
        if bands:
            f.defs_add('<clipPath id="kal14-optc"><circle cx="220" cy="130" r="115"/></clipPath>')
            f.add('<g clip-path="url(#kal14-optc)">')
            for k in range(23):
                f.rect(105, 15 + 10 * k, 230, 11, P.film_colour(200 + 25 * k))
            f.add("</g>")
            f.circle(220, 130, 115, "none", INK, 4)
        else:
            f.circle(220, 130, 115, fill, INK, 4)
        f.tex(220, 295, r"\text{%s}" % label, "middle", INK, 40, 420)
        return f.svg()
    return draw


def _mark(f, x, y):
    f.circle(x, y, 44, WHITE, INK, 3)
    f.tex(x, y, r"\lambda/2", "middle", INK, 34, 84)


def shift():
    f = Fig("kal14-shift", 560, "Aalto heijastuu rajapinnasta: suurempaa taitekerrointa vasten harja palaa pohjana, pienempää vasten harja palaa harjana.", size=34)
    for y0, n1, n2, back, verdict in ((0, "pienempi n", "suurempi n", -1, "kääntyy"), (290, "suurempi n", "pienempi n", 1, "ei käänny")):
        left = "none" if back < 0 else GLASS
        right = GLASS if back < 0 else "none"
        f.rect(0, y0, 400, 260, left); f.rect(400, y0, 200, 260, right)
        f.rect(0, y0, 600, 260, "none", RULE, 3)
        f.line(400, y0, 400, y0 + 260, INK, 4)
        f.tex(20, y0 + 32, r"\text{%s}" % n1, "start", INK, 34, 220)
        f.tex(500, y0 + 32, r"\text{%s}" % n2, "middle", INK, 34, 195)
        def bump(x, y, up, color):
            f.path(f"M{x - 80},{y} C{x - 40},{y} {x - 36},{y - 58 * up} {x},{y - 58 * up} C{x + 36},{y - 58 * up} {x + 40},{y} {x + 80},{y}", "none", color, 6)
        yi, yr = y0 + 126, y0 + 200
        f.line(20, yi, 390, yi, MUTED, 2); f.line(20, yr, 390, yr, MUTED, 2)
        bump(140, yi, 1, RAY)
        f.arrow(240, yi - 30, 350, yi - 30, INK, 5, 18)
        bump(140, yr, back, RAY)
        f.arrow(350, yr - 30 * back, 240, yr - 30 * back, INK, 5, 18)
        f.tex(500, y0 + 150, r"\text{%s}" % verdict, "middle", INK, 36, 195)
    return f.svg()


def phase():
    """The page's two cases, larger: waves 1 and 2 and their sum."""
    f = Fig("kal14-phase", 560, "Hyvin ohuessa kalvossa aallot 1 ja 2 kumoavat toisensa; kun 2nd on puoli aallonpituutta, ne vahvistavat toisiaan.", size=34)
    rows = (125, 235, 385)
    for x0, head, s2, verdict in ((60, r"d \ll \lambda", 0.0, "heikentävä"), (350, r"2nd = \tfrac{1}{2}\lambda", math.pi, "vahvistava")):
        x1 = x0 + 230
        f.tex((x0 + x1) / 2, 32, head, "middle", INK, 36, 240)
        _wave(f, x0, x1, rows[0], 34, 115, RAY, 5, math.pi)
        _wave(f, x0, x1, rows[1], 34, 115, RAY, 5, s2)
        if s2 == 0.0: f.line(x0, rows[2], x1, rows[2], INK, 5)
        else: _wave(f, x0, x1, rows[2], 68, 115, INK, 5, math.pi)
        f.tex((x0 + x1) / 2, 510, r"\text{%s}" % verdict, "middle", INK, 36, 240)
    for y, t in zip(rows, ("1", "2", "\\Sigma")):
        f.tex(46, y, t, "end", INK, 36, 46)
    f.line(320, 20, 320, 530, RULE, 3, "8 7")
    return f.svg()


def two_films():
    f = Fig("kal14-two", 760, "Saippuakalvossa ilmassa vain yläpinnan heijastus kääntää aallon; lasin pinnoitteessa molemmat heijastukset kääntävät.", size=36)
    for y0, film_fill, below, names, marks, head in (
            (0, GLASS, "none", (r"\text{ilma } 1{,}00", r"\text{kalvo } 1{,}33", r"\text{ilma } 1{,}00"), 1, "saippuakalvo: 1 kääntö"),
            (390, FILM_COAT, GLASS_DEEP, (r"\text{ilma } 1{,}00", r"\text{pinnoite } 1{,}38", r"\text{lasi } 1{,}52"), 2, "pinnoite lasilla: 2 kääntöä")):
        f.tex(10, y0 + 26, r"\text{%s}" % head, "start", INK, 38, 580)
        yt, yb = y0 + 160, y0 + 270
        f.rect(0, yt, 600, yb - yt, film_fill); f.rect(0, yb, 600, 90, below)
        f.line(0, yt, 600, yt, INK, 3); f.line(0, yb, 600, yb, INK, 3)
        _rays(f, (175, yt), yb, y0 + 62)
        _mark(f, 70, yt)
        if marks == 2: _mark(f, 70, yb)
        for y, t in zip((y0 + 115, y0 + 215, y0 + 318), names):
            f.tex(592, y, t, "end", INK, 36, 300)
    return f.svg()


def bands():
    f = Fig("kal14-bands", 370, "Saippuakalvosta heijastuneen valkoisen valon laskettu väri paksuuden funktiona, 0–1000 nm.", size=34)
    x0, x1, y0, y1 = 25, 575, 130, 250
    X = lambda d: x0 + (x1 - x0) * d / 1000
    for k in range(0, 1000, 8):
        f.rect(X(k), y0, (x1 - x0) * 8 / 1000 + 0.6, y1 - y0, P.film_colour(k + 4))
    f.rect(x0, y0, x1 - x0, y1 - y0, "none", INK, 3)
    for d in range(0, 1001, 200):
        f.line(X(d), y1, X(d), y1 + 10, INK, 3)
        f.tex(X(d) if d < 1000 else X(d) - 12, y1 + 34, str(d), "middle", INK, 30, 90)
    f.tex(300, 345, r"\text{paksuus } d\ (\text{nm})", "middle", INK, 34, 400)
    def mark():
        f.line(X(200), 75, X(200), y0, INK, 4, "9 7")
        f.tex(X(200), 42, r"d = 200\,\text{nm}", "middle", INK, 36, 260)
    step(f, "200", mark)
    return f.svg()


def film380():
    f = Fig("kal14-380", 460, "Saippuakuplan seinämä, paksuus 380 nanometriä; valkoinen valo tulee kalvoon ylhäältä.", size=38)
    yt, yb = 190, 310
    f.rect(0, yt, 600, yb - yt, GLASS)
    f.line(0, yt, 600, yt, INK, 3); f.line(0, yb, 600, yb, INK, 3)
    f.tex(300, 32, r"\text{valkoinen valo}", "middle", INK, 38, 360)
    for x in (230, 300, 370):
        f.arrow(x, 70, x, yt - 6, "#d8a843", 9, 26)
    P.dim_arrow(f, 130, yt, yb)
    f.tex(460, 250, r"n = 1{,}33", "middle", INK, 38, 220)
    f.tex(130, 362, r"d = 380\,\text{nm}", "middle", INK, 38, 260)
    f.tex(580, 140, r"\text{ilma}", "end", INK, 34)
    f.tex(580, 362, r"\text{ilma}", "end", INK, 34)
    return f.svg()


def spectrum():
    f = Fig("kal14-spec", 420, "Näkyvän valon alue 400–700 nanometriä: 404 ja 674 nanometriä vahvistuvat, 505 nanometriä kumoutuu.", size=34)
    x0, x1, y0, y1 = 45, 555, 160, 250
    X = lambda l: x0 + (x1 - x0) * (l - 400) / 300
    for l in range(400, 700, 4):
        c = P._cmf(min(l + 2, 680))
        lin = [max(0.0, sum(P._M[i][j] * c[j] for j in range(3))) for i in range(3)]
        m = max(lin) or 1
        rgb = "#%02x%02x%02x" % tuple(round(255 * (v / m) ** (1 / 2.2)) for v in lin)
        f.rect(X(l), y0, (x1 - x0) * 4 / 300 + 0.6, y1 - y0, rgb)
    f.rect(x0, y0, x1 - x0, y1 - y0, "none", INK, 3)
    for l in (400, 500, 600, 700):
        f.line(X(l), y1, X(l), y1 + 10, INK, 3)
        f.tex(X(l), y1 + 36, str(l), "middle", INK, 30, 90)
    f.tex(300, 345, r"\lambda\ (\text{nm})", "middle", INK, 34, 200)
    for l in (404.3, 673.9):
        f.arrow(X(l), 85, X(l), y0 - 4, INK, 6, 20)
    f.tex(X(404.3) + 20, 50, r"404\,\text{nm}", "middle", INK, 36, 170)
    f.tex(X(673.9) - 20, 50, r"674\,\text{nm}", "middle", INK, 36, 170)
    f.line(X(505.4), 110, X(505.4), y1, INK, 4, "9 7")
    f.tex(X(505.4) + 14, 88, r"505\,\text{nm pois}", "middle", INK, 32, 230)
    return f.svg()


def _coating(f, yt, yb):
    f.rect(0, yt, 600, yb - yt, FILM_COAT); f.rect(0, yb, 600, 440 - yb, GLASS_DEEP)
    f.line(0, yt, 600, yt, INK, 3); f.line(0, yb, 600, yb, INK, 3)


def coating():
    f = Fig("kal14-coat", 440, "Lasin pinnalla on heijastuksenestopinnoite: heijastuneet aallot 1 ja 2 heikentävät toisiaan.", size=36)
    yt, yb = 180, 290
    _coating(f, yt, yb)
    A, B, C, up = _rays(f, (230, yt), yb, 70)
    f.tex(A[0] + up, 36, "1", "middle", INK, 40, 40)
    f.tex(C[0] + up + 8, 36, "2", "middle", INK, 40, 40)
    P.dim_arrow(f, 110, yt, yb)
    f.tex(84, 236, "d", "end", INK, 40, 40)
    f.tex(590, 140, r"\text{ilma } 1{,}00", "end", INK, 34, 260)
    f.tex(590, 236, r"\text{pinnoite } 1{,}38", "end", INK, 34, 290)
    f.tex(590, 360, r"\text{lasi } 1{,}52", "end", INK, 34, 260)
    return f.svg()


def lens():
    f = Fig("kal14-lens", 520, "Kameran objektiivi edestä: linssin pinta kiiltää heikosti purppuraisena.", size=34)
    f.rect(40, 60, 520, 420, IRON, INK, 4, 46)
    f.rect(210, 20, 180, 50, IRON, INK, 4, 12)
    f.circle(300, 270, 195, "#2b3037", INK, 4)
    f.circle(300, 270, 165, ALUMINIUM, INK, 3)
    f.circle(300, 270, 142, "#141821", METAL_EDGE, 5)
    f.circle(300, 270, 112, "#3b2350")
    f.circle(300, 270, 68, "#20263a")
    f.path("M215,225 A96,96 0 0 1 285,175", "none", "#c59ae8", 14, 'stroke-linecap="round"')
    f.path("M370,335 A92,92 0 0 1 335,358", "none", "#c59ae8", 10, 'stroke-linecap="round"')
    f.circle(492, 110, 20, "#c0563a", INK, 3)
    return f.svg()


def coating580():
    f = Fig("kal14-coat580", 440, "Ohuin pinnoite: paksuus 105 nanometriä, aallonpituus 580 nanometriä heijastuu heikoimmin.", size=36)
    yt, yb = 160, 290
    _coating(f, yt, yb)
    f.tex(300, 40, r"\lambda = 580\,\text{nm}", "middle", INK, 40, 300)
    P.ray(f, [(300, 75), (300, yt)], w=6, arrow_at=0)
    P.dim_arrow(f, 90, yt, yb)
    f.tex(120, 226, r"d \approx 105\,\text{nm}", "start", INK, 40, 290)
    f.tex(590, 226, r"1{,}38", "end", INK, 36, 110)
    f.tex(590, 120, r"\text{ilma } 1{,}00", "end", INK, 34, 260)
    f.tex(590, 365, r"\text{lasi } 1{,}52", "end", INK, 34, 260)
    return f.svg()


FIGURES = {"title": title, "film": film, "wavelength": wavelength, "path": extra_path,
           "opt-white": _disc("kirkkaan valkoinen", "#ffffff"), "opt-rainbow": _disc("monivärinen", None, True),
           "opt-black": _disc("lähes musta", "#14161c"), "opt-red": _disc("punainen", "#d9363e"),
           "shift": shift, "phase": phase, "two-films": two_films, "bands": bands, "film380": film380,
           "spectrum": spectrum, "coating": coating, "lens": lens, "coating580": coating580}
