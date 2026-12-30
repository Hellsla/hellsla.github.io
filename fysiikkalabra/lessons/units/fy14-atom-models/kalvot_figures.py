"""Pictures of the slide deck of fy14-atom-models (work queue 120.2): new drawings beside the page's own figures. Facts and numbers are the
page's own. Positive particles red, electrons blue."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14am_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
RED, BLUE, GREEN, VIOLET, SUN, PINK, GREY = HOT, COLD, "#2f9e44", "#7048e8", "#f59f00", "#e64980", "#dee2e6"


def tex(f, x, y, s, size=42, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def word(f, x, y, s, size=40, colour=INK, w=300, h=70):
    tex(f, x, y, r"\text{" + s + "}", size, colour, w, h)


def arrow(f, x0, y0, x1, y1, colour, w=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def pos(f, x, y, r=20):
    f.circle(x, y, r, RED, WHITE, 3); f.line(x - r * .5, y, x + r * .5, y, WHITE, 5); f.line(x, y - r * .5, x, y + r * .5, WHITE, 5)


def ele(f, x, y, r=16):
    f.circle(x, y, r, BLUE, WHITE, 3); f.line(x - r * .5, y, x + r * .5, y, WHITE, 5)


def ring(f, x, y, rx, ry, colour, w, extra=""):
    f.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{colour}" stroke-width="{w}" {extra}/>')


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def setup():
    """The Geiger-Marsden set-up: a source, a thin foil, a screen that flashes."""
    f = Fig("fy14am-kv-se", 430, "Sketch of the experiment: a radioactive source sends alpha particles at a very thin metal foil; a zinc sulfide screen flashes where a particle hits it.", width=1000)
    f.rect(40, 170, 130, 90, GREY, INK, 4, 10); f.circle(105, 215, 18, SUN)
    f.rect(470, 80, 22, 270, "#ffd43b", INK, 3, 3)
    for y in (195, 215, 235):
        arrow(f, 180, y, 455, y, RED, 6, 20)
    arrow(f, 500, 195, 800, 130, RED, 6, 20); arrow(f, 500, 215, 830, 215, RED, 6, 20); arrow(f, 500, 235, 800, 300, RED, 6, 20)
    f.path("M850,50 Q960,215 850,380", "none", GREEN, 22)
    for x, y in ((826, 130), (855, 215), (826, 300)):
        f.circle(x, y, 9, SUN)
    word(f, 105, 310, "source", 40, w=220); word(f, 481, 400, "thin metal foil", 40, w=420); word(f, 885, 410, "screen", 40, w=220)
    word(f, 300, 140, "alpha particles", 40, RED, w=340)
    return f.svg()


def nucleus():
    f = Fig("fy14am-kv-nu", 520, "A large pale circle, the atom, with a tiny red dot, the nucleus, at its centre and small blue electrons around it.", width=800)
    f.circle(400, 240, 220, "#e7f5ff", COLD, 4)
    f.circle(400, 240, 6, RED)
    for x, y in ((250, 140), (560, 180), (480, 410), (260, 340)):
        ele(f, x, y, 12)
    arrow(f, 540, 40, 410, 228, INK, 4, 18)
    word(f, 640, 40, "nucleus", 44, RED, w=260)
    word(f, 400, 495, "not to scale", 34, MUTED, w=320)
    return f.svg()


def spiral():
    f = Fig("fy14am-kv-sp", 520, "A red nucleus with an electron whose path spirals inwards: the picture that classical physics predicts.", width=800)
    pts = []
    for k in range(0, 241):
        t = k / 240 * 3.2 * 2 * math.pi
        r = 230 - 190 * k / 240
        pts.append(f"{400 + r * math.cos(t):.1f},{260 - r * math.sin(t):.1f}")
    f.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{COLD}" stroke-width="5"/>')
    pos(f, 400, 260, 28)
    ele(f, 630, 260, 20)
    return f.svg()


def spectra():
    f = Fig("fy14am-kv-sc", 470, "Two spectra on a dark background: the hot filament gives a continuous rainbow, hydrogen gas only four sharp lines.", width=1200)
    X = lambda l: 60 + (l - 380) / 340 * 1080
    stops = ((380, "#7048e8"), (440, "#3b5bdb"), (490, "#15aabf"), (540, "#40c057"), (580, "#fab005"), (620, "#fd7e14"), (670, "#e03131"), (720, "#a61e1e"))
    grad = "".join(f'<stop offset="{(l - 380) / 340:.3f}" stop-color="{c}"/>' for l, c in stops)
    f.add(f'<defs><linearGradient id="fy14am-rainbow" x1="0" x2="1" y1="0" y2="0">{grad}</linearGradient></defs>')
    word(f, 600, 35, "hot filament", 46, w=500); f.rect(60, 70, 1080, 120, "url(#fy14am-rainbow)", INK, 4)
    word(f, 600, 250, "hydrogen gas", 46, w=500); f.rect(60, 285, 1080, 120, "#15191e", INK, 4)
    for lam, col in page.BALMER:
        f.rect(X(lam) - 5, 285, 10, 120, col)
    tex(f, 600, 445, r"\lambda \rightarrow", 40, w=200)
    return f.svg()


def jumps():
    f = Fig("fy14am-kv-ju", 520, "Two downward jumps between energy levels: a smaller one that sends out red light of 656 nanometres, and a bigger one whose light is unknown.", width=900)
    for y in (60, 260, 440):
        f.line(100, y, 760, y, INK, 5)
    arrow(f, 270, 260, 270, 434, "#e03131", 10, 30)
    arrow(f, 560, 60, 560, 434, MUTED, 10, 30)
    tex(f, 160, 350, r"656\,\text{nm}", 46, "#e03131", w=200)
    tex(f, 640, 160, "?", 70, w=100)
    word(f, 450, 495, "a bigger jump releases more energy", 38, w=800)
    return f.svg()


def absorb():
    f = Fig("fy14am-kv-ab", 520, "A hydrogen atom in its ground state with three arriving photons of 10.2, 2.0 and 12.5 electronvolts, and the levels of hydrogen.", width=900)
    for k, y in ((1, 420), (2, 220), (3, 150), (4, 95)):
        E = -13.6 / k ** 2
        f.line(300, y, 640, y, INK, 5)
        tex(f, 740, y, (r"-13.6" if k == 1 else f"{E:.2f}") + r"\,\text{eV}", 34, w=200, h=50)
    ele(f, 470, 400, 18)
    for y, s in ((150, "10.2"), (260, "2.0"), (370, "12.5")):
        pts = " ".join(f"{40 + i * 4},{y + 14 * math.sin(i * .55):.1f}" for i in range(46))
        f.add(f'<polyline points="{pts}" fill="none" stroke="{VIOLET}" stroke-width="5"/>')
        arrow(f, 214, y, 270, y, VIOLET, 6, 22)
        tex(f, 120, y - 45, s + r"\,\text{eV}", 40, VIOLET, w=200, h=60)
    tex(f, 260, 460, r"n = 1", 36, w=160)
    return f.svg()


def closest():
    f = Fig("fy14am-kv-cl", 400, "An alpha particle of charge 2e moves straight at a gold nucleus of charge 79e, stops at a distance d and turns back.", width=1000)
    f.circle(780, 190, 70, RED, WHITE, 3); tex(f, 780, 190, "+79e", 44, WHITE, w=140)
    pos(f, 120, 160, 34); tex(f, 120, 100, "+2e", 40, RED, w=160)
    arrow(f, 165, 160, 330, 160, RED, 10, 30)
    f.add(f'<circle cx="470" cy="190" r="34" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"/>')
    f.path("M440,210 C380,260 300,270 190,250", "none", RED, 6)
    arrow(f, 200, 251, 150, 243, RED, 6, 22)
    f.line(470, 300, 780, 300, INK, 4); f.line(470, 280, 470, 320, INK, 4); f.line(780, 280, 780, 320, INK, 4)
    tex(f, 625, 350, "d", 52, w=100)
    return f.svg()


def error():
    f = Fig("fy14am-kv-er", 340, "A student's calculation on a notebook card: E equals 13.6 electronvolts divided by 3 squared, 1.51 electronvolts, and lambda equals 821 nanometres.", width=1000)
    f.rect(80, 20, 840, 300, WHITE, MUTED, 5, 16)
    tex(f, 500, 105, r"E = \dfrac{13.6\,\text{eV}}{3^2} = 1.51\,\text{eV}", 52, w=800, h=130)
    tex(f, 500, 240, r"\lambda = \dfrac{1240\,\text{eV}\cdot\text{nm}}{1.51\,\text{eV}} = 821\,\text{nm}", 52, w=800, h=130)
    return f.svg()


def fusion():
    f = Fig("fy14am-kv-fu", 340, "Two light nuclei, both positive, that approach each other; the electric forces push them apart.", width=1000)
    pos(f, 330, 180, 60); pos(f, 670, 180, 60)
    arrow(f, 270, 180, 100, 180, INK, 12, 34); arrow(f, 730, 180, 900, 180, INK, 12, 34)
    word(f, 500, 300, "repulsion", 46, w=360)
    return f.svg()


FIGURES = {"hero": hero, "setup": setup, "scatter": own("scatter"), "nucleus": nucleus, "spiral": spiral, "spectra": spectra, "lines": own("lines"),
           "jumps": jumps, "levels": own("levels"), "absorb": absorb, "closest": closest, "error": error, "fusion": fusion,
           "rutherford": photo("rutherford", "Photograph of Ernest Rutherford.", 1185, 1600), "bohr": photo("bohr", "Photograph of Niels Bohr.", 1138, 1600)}
