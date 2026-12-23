"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in figures.py of the
chapter: photons orange and wavy, soft tissue light red, bone sand. The PET lines are the model's own events."""
import importlib.util, math, pathlib, re
import figlib
from figlib import (Fig, Axes, fi, GRAIN, RULE, INK, MUTED, WHITE, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE,
                    IRON, GLASS, SAND, SAND_LIGHT, n)


def _load(name, mod):
    spec = importlib.util.spec_from_file_location(mod, pathlib.Path(__file__).with_name(name))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


PAGE = _load("figures.py", "fy814_page_figures")
LA = PAGE.LA
photon = PAGE.photon


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def ellipse(f, cx, cy, rx, ry, fill, stroke=INK, w=2.5, extra=""):
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>')


def rontgen():
    """The page's X-ray figure with the label "luiden varjo" pointing into the two shadows, not between them."""
    svg = PAGE.rontgen()
    old = re.search(r'<line x1="400" y1="336" x2="400" y2="330"[^>]*/>', svg)
    assert old
    new = "".join(f'<line x1="{a}" y1="340" x2="{b}" y2="329" stroke="{INK}" stroke-width="2"/>' for a, b in ((350, 328), (450, 474)))
    return svg[:old.start()] + new + svg[old.end():]


def _ring(f, c, R, lit):
    ND = 24
    for d in range(ND):
        a0, a1 = 2 * math.pi * (d - 0.5) / ND + 0.025, 2 * math.pi * (d + 0.5) / ND - 0.025
        pts = [(c[0] + r * math.cos(a), c[1] + r * math.sin(a)) for a, r in ((a0, R), (a1, R), (a1, R + 26), (a0, R + 26))]
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z", HEAT if d in lit else ALUMINIUM, INK, 2)


def _opt(kind):
    f = Fig(f"kal814-opt-{kind}", 440, {"mid": "Kaksi ilmaisinta ja merkitty piste niiden puolivälissä.",
                                       "det": "Kaksi ilmaisinta ja merkitty piste toisen ilmaisimen lähellä.",
                                       "line": "Kaksi ilmaisinta ja koko niiden välinen jana merkittynä."}[kind])
    c, R = (300, 220), 170
    lit = (1, 13)                                                     # opposite detectors, at 15 degrees
    _ring(f, c, R, lit)
    ellipse(f, c[0], c[1] + 6, 125, 90, HOT_LIGHT)
    a = math.radians(15); ux, uy = math.cos(a), math.sin(a)
    p = lambda t: (c[0] + ux * t, c[1] + uy * t)
    if kind == "line":
        f.line(*p(-R), *p(R), HOT, 14)
    else:
        f.line(*p(-R), *p(R), MUTED, 3, "10 8")
        x, y = p(0 if kind == "mid" else R - 24)
        f.circle(x, y, 18, HOT, WHITE, 4)
    return crop(f.svg(), 100, 20, 400, 400)


def pet_start():
    f = Fig("kal814-petq", 440, "Potilaan poikkileikkaus ilmaisinrenkaan keskellä. Kaksi vastakkaista ilmaisinta on väritetty oransseiksi.", size=30)
    c, R = (300, 220), 170
    _ring(f, c, R, (1, 13))
    ellipse(f, c[0], c[1] + 6, 125, 90, HOT_LIGHT)
    a = math.radians(15); ux, uy = math.cos(a), math.sin(a)
    for s in (1, -1):
        x0, y0 = c[0] + s * ux * (R - 70), c[1] + s * uy * (R - 70)
        photon(f, x0, y0, c[0] + s * ux * (R - 2), c[1] + s * uy * (R - 2), HEAT, 4, 7, 18)
    return crop(f.svg(), 100, 20, 400, 400)


def _panel(f, ox, N):
    k, cx, cy, half = 8, ox + 170, 215, 20
    f.rect(cx - half * k, cy - half * k, 2 * half * k, 2 * half * k, "none", INK, 2)
    ellipse(f, cx, cy, 16 * k, 10.5 * k, HOT_LIGHT)
    for (x, y, ux, uy) in LA.pet_events(1, N):
        ts = []
        lo, hi = -1e9, 1e9
        for p0, u in ((x, ux), (y, uy)):
            if abs(u) > 1e-9:
                a, b = (-half - p0) / u, (half - p0) / u
                lo, hi = max(lo, min(a, b)), min(hi, max(a, b))
        f.line(cx + k * (x + ux * lo), cy + k * (y + uy * lo), cx + k * (x + ux * hi), cy + k * (y + uy * hi),
               INK, 2 if N < 50 else 0.7)
    tx, ty = LA.TUM[1][0]
    f.circle(cx + k * tx, cy + k * ty, 13, "none", HOT, 5)
    f.tex(cx, 30, r"N = %d" % N, "middle", INK, 30, 200)


def lines():
    f = Fig("kal814-lines", 420, "Simulaation mallin janat 10 ja 200 koinsidenssin jälkeen; kasvaimen paikka on merkitty punaisella renkaalla.", size=30)
    _panel(f, -40, 10)
    step(f, "200", lambda: _panel(f, 300, 200))
    return crop(f.svg(), -40, 5, 680, 380)


def isotope():
    f = Fig("kal814-iso", 420, "Kaavakuva, ei mittakaavassa: potilas makaa gammakameran alla, ja kehosta tulee gammasäteilyä ilmaisimeen.", size=32)
    f.rect(150, 40, 300, 60, ALUMINIUM, INK, 3, 8)
    f.rect(165, 100, 270, 18, GLASS, INK, 2)
    f.tex(300, 70, r"\text{gammakamera}", "middle", INK, 32, 260)
    f.rect(60, 320, 480, 22, METAL_EDGE, INK, 3, 6)
    f.path("M130,320 Q130,262 200,262 L470,272 Q505,280 505,320 Z", COLD_LIGHT, INK, 3)
    f.circle(98, 292, 30, SAND_LIGHT, INK, 3)
    f.circle(300, 288, 17, HEAT_LIGHT, HEAT, 3)
    for x in (230, 300, 370):
        photon(f, 300 + (x - 300) * 0.2, 266, x, 122, HEAT, 4, 6, 18)
    f.tex(405, 190, r"\gamma", "start", HEAT, 44)
    f.tex(300, 376, r"\text{merkkiaine potilaassa}", "middle", INK, 32, 400)
    return crop(f.svg(), 55, 25, 500, 380)


def tt():
    f = Fig("kal814-tt", 460, "Kaavakuva, ei mittakaavassa: tietokonetomografiassa röntgenputki ja ilmaisimet kiertävät potilaan ympäri.", size=32)
    cx, cy = 300, 230
    f.circle(cx, cy, 190, "none", METAL_EDGE, 3)
    ellipse(f, cx, cy, 115, 82, HOT_LIGHT)
    for x, y, r in ((268, 222, 26), (335, 245, 18)):
        f.circle(x, y, r, SAND_LIGHT, INK, 2.5)
    for x in (218, 260, 300, 340, 382):
        photon(f, cx + (x - cx) * 0.15, 68, x, 394, HEAT, 3, 4, 15)
    f.rect(262, 22, 76, 44, IRON, INK, 3, 8)
    f.path("M180,398 Q300,446 420,398 L432,420 Q300,478 168,420 Z", ALUMINIUM, INK, 3)
    f.tex(352, 36, r"\text{röntgenputki}", "start", INK, 32, 230)
    f.tex(445, 420, r"\text{ilmaisimet}", "start", INK, 32, 190)
    f.path("M118,180 A190,190 0 0 1 180,82", "none", INK, 6)
    f.path("M198,68 L168,74 L186,98 Z", INK)
    return crop(f.svg(), 80, 0, 540, 470)


def _rays(fid, label):
    f = Fig(fid, 460, label, size=32)
    k, top = 24, 90                                                   # 24 units = 1 cm, both stacks 12 cm
    for x, name, layers in ((150, "A", ((12, 0),)), (330, "B", ((4, 0), (4, 1), (4, 0)))):
        y = top
        for d, bone in layers:
            f.rect(x, y, 110, d * k, SAND_LIGHT if bone else HOT_LIGHT, INK, 2.5)
            y += d * k
        photon(f, x + 55, 30, x + 55, top - 2, HEAT, 4, 7, 18)
        f.tex(x + 8, 42, r"\text{%s}" % name, "start", INK, 36)
        f.rect(x - 15, y + 24, 140, 22, IRON, INK, 2)
    f.tex(135, 234, r"12{,}0\,\text{cm}", "end", INK, 32, 150)
    for yy, t in ((138, "4{,}0"), (234, "4{,}0"), (330, "4{,}0")):
        f.tex(455, yy, t + r"\,\text{cm}", "start", INK, 32, 130)
    f.tex(385, 234, r"\text{luu}", "middle", INK, 32, 90)
    f.tex(295, 448, r"\text{ilmaisin}", "middle", INK, 32, 140)
    return crop(f.svg(), -20, 0, 610, 472)


def rays():
    return _rays("kal814-rays", "Kaavakuva: säde A kulkee 12,0 senttimetriä pehmytkudosta. Säde B kulkee 4,0 senttimetriä pehmytkudosta, 4,0 senttimetriä luuta ja 4,0 senttimetriä pehmytkudosta.")


def beam():
    f = Fig("kal814-beam", 400, "Kaavakuva, ei mittakaavassa: kasvainta säteilytetään ensin yhdellä keilalla ja sitten viidellä keilalla eri suunnista.", size=32)
    T = (250, 205)
    ellipse(f, T[0], T[1] + 4, 168, 112, HOT_LIGHT)
    def one(k):
        a = math.radians(-90 + 72 * k); ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
        L1, L2, w = 165, 140, 18
        q = lambda l, s: (T[0] + ux * l + px * s, T[1] + uy * l + py * s)
        pts = [q(-L1, w), q(L2, w), q(L2, -w), q(-L1, -w)]
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z", HEAT, None, 0, 'fill-opacity="0.26"')
        h = [q(-L1 - 4, 26), q(-L1 - 4, -26), q(-L1 - 20, -26), q(-L1 - 20, 26)]
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in h) + " Z", IRON, INK, 2)
    one(0)
    def rest():
        for k in range(1, 5): one(k)
    step(f, "5", rest)
    f.circle(T[0], T[1], 18, HOT, INK, 2.5)
    f.line(T[0] + 19, T[1] - 6, 434, 150, INK, 2)
    f.tex(442, 144, r"\text{kasvain}", "start", INK, 32, 150)
    f.line(T[0], T[1] + 75, 434, 290, INK, 2)
    f.tex(442, 284, r"\text{terve kudos}", "start", INK, 32, 190)
    step(f, "5", lambda: (f.tex(442, 186, r"2{,}0\,\text{Gy}", "start", HOT, 34, 150),
                          f.tex(442, 328, r"0{,}40\,\text{Gy}", "start", INK, 34, 150)))
    return crop(f.svg(), 55, 0, 580, 370)


def safety():
    f = Fig("kal814-safe", 420, "Kaavakuva: röntgenhoitaja käynnistää kuvauksen suojaseinän takana, ja potilas seisoo ilmaisimen edessä.", size=32)
    f.line(30, 350, 610, 350, INK, 4)
    def person(x, fill):
        f.circle(x, 150, 30, SAND_LIGHT, INK, 3)
        f.rect(x - 32, 184, 64, 110, fill, INK, 3, 20)
        for dx in (-22, 4): f.rect(x + dx, 290, 18, 60, IRON, INK, 2, 4)
    f.rect(36, 150, 26, 160, METAL_EDGE, INK, 3, 4)                    # detector stand
    person(108, COLD_LIGHT)
    f.rect(280, 195, 66, 52, IRON, INK, 3, 8); f.line(313, 195, 313, 40, INK, 8)
    photon(f, 276, 221, 150, 221, HEAT, 4, 7, 18)
    f.rect(400, 80, 34, 270, ALUMINIUM, INK, 3)
    f.rect(406, 130, 22, 64, GLASS, INK, 2)
    person(505, WHITE)
    f.tex(108, 385, r"\text{potilas}", "middle", INK, 32, 150)
    f.tex(313, 385, r"\text{suojaseinä}", "middle", INK, 32, 190)
    f.line(330, 370, 400, 330, INK, 2)
    f.tex(505, 385, r"\text{hoitaja}", "middle", INK, 32, 150)
    f.tex(175, 70, r"\text{röntgensäteily}", "middle", HEAT, 32, 260)
    f.line(195, 90, 215, 205, HEAT, 2)
    return crop(f.svg(), 20, 30, 600, 385)


def after():
    f = Fig("kal814-after", 420, "Kaksi potilasta kuvauksen aikaan: röntgenkuvattu potilas, josta ei tule säteilyä putken sammuttua, ja PET-potilas, jossa on merkkiaine ja josta tulee fotoneja.", size=32)
    def person(x):
        f.circle(x, 112, 34, SAND_LIGHT, INK, 3)
        f.rect(x - 40, 150, 80, 130, COLD_LIGHT, INK, 3, 24)
        for dx in (-28, 8): f.rect(x + dx, 276, 20, 80, IRON, INK, 2, 4)
    person(140); person(460)
    f.tex(140, 385, r"\text{röntgenkuvattu}", "middle", INK, 32, 250)
    f.tex(460, 385, r"\text{PET-potilas}", "middle", INK, 32, 230)
    def emit():
        f.circle(460, 215, 16, HEAT_LIGHT, HEAT, 3)
        for ang in (20, 200):
            for base in (ang, ang - 45):
                a = math.radians(base)
                photon(f, 460 + 52 * math.cos(a), 215 - 52 * math.sin(a), 460 + 145 * math.cos(a), 215 - 145 * math.sin(a), HEAT, 4, 6, 18)
    step(f, "s", emit)
    return crop(f.svg(), 10, 55, 600, 355)


def title():
    svg = crop(PAGE.hero(), 540, 100, 630, 445)
    new = svg.replace('fill="#f6f1e6"', 'fill="none"').replace('fill="#eef5f9"', 'fill="none"', 1)                 # no pale wall behind the scene
    return new


def pet_ring():
    """The page's PET figure without the enlargement on the right."""
    svg = PAGE.pet()
    cut = svg.index('<line x1="360"')                                  # the enlargement starts with its divider
    return crop(svg[:cut] + "</svg>", 22, 4, 328, 374)


def contrast():
    f = Fig("kal814-contrast", 420, "Kuvaaja mittakaavassa: läpi päässeen säteilyn osuus kerroksen paksuuden funktiona. Luun käyrä laskee paljon jyrkemmin kuin pehmytkudoksen.", size=30)
    ax = Axes(f, (105, 340), (520, 60), x=(0, 8), y=(0, 1.08), xticks=[2, 4, 6, 8], yticks=[0.5, 1], xlabel="",
              ylabel="", yfmt=lambda v: fi(v, 1) if v < 1 else "1")
    ax.curve(lambda d: 0.5 ** (d / LA.DT), 0, 8, HOT, 5)
    ax.curve(lambda d: 0.5 ** (d / LA.DB), 0, 8, GRAIN, 5)
    ax.point(0, 1, INK)
    f.tex(105, 24, r"I : I_0", "middle", INK, 32, 130)
    f.tex(548, 340, r"d\ (\text{cm})", "start", INK, 32, 130)
    f.tex(ax.X(3.0), ax.Y(0.86), r"\text{pehmytkudos}", "start", HOT, 32, 260)
    f.tex(ax.X(3.0), ax.Y(0.73), r"d_{1/2} = 3{,}4\,\text{cm}", "start", HOT, 32, 260)
    f.tex(ax.X(3.2), ax.Y(0.32), r"\text{luu}", "start", GRAIN, 32, 100)
    f.tex(ax.X(3.2), ax.Y(0.19), r"d_{1/2} = 1{,}1\,\text{cm}", "start", GRAIN, 32, 260)
    return crop(f.svg(), 30, -5, 660, 405)


def gauge():
    """The page's gauge figure; its conclusion (thicker paper, less gets through) comes only on click."""
    svg = PAGE.mittari()
    label = re.escape(figlib.translate(r"\text{paksumpi paperi: vähemmän läpi}"))  # as drawn, in any language
    m = re.search(r'<foreignObject(?:(?!</foreignObject>).)*' + label + r'(?:(?!</foreignObject>).)*</foreignObject>', svg, re.S)
    assert m
    svg = svg[:m.start()] + '<g class="f" data-f="g">' + m[0] + "</g>" + svg[m.end():]
    return crop(svg, 36, 4, 528, 340)


FIGURES = {"title": title, "pet-ring": pet_ring, "contrast": contrast, "gauge": gauge, "rontgen": rontgen, "opt-mid": lambda: _opt("mid"), "opt-det": lambda: _opt("det"), "opt-line": lambda: _opt("line"),
           "pet-start": pet_start, "lines": lines, "isotope": isotope, "tt": tt, "rays": rays, "beam": beam, "safety": safety, "after": after}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
