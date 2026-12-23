"""Figures only the lesson slides of fy8-16 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Numbers come from
lesson-answers.py; spectral lines and galaxies are drawn with the page figures' own helpers."""
import importlib.util
import math
import pathlib
from figlib import Fig, Axes, fi, INK, MUTED, WHITE, HOT, COLD, ALUMINIUM

_spec = importlib.util.spec_from_file_location("fy816_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
LA = P.LA


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _spectra(fid, desc, lines, z, lo, hi, after=None, hidden=None):
    """Laboratory band above, galaxy band below; lines = [(λ0, label0, label, key)]."""
    f = Fig(fid, 355, desc, size=34)
    x0, x1, h = 30, 570, 70
    X = lambda l: x0 + (l - lo) / (hi - lo) * (x1 - x0)
    rb = P.rainbow(f, fid + "-rb", lo, hi)
    f.tex(x0, 24, r"\text{laboratorio}", "start", INK, 30)
    f.tex(x0, 336, r"\text{galaksi}", "start", INK, 30)
    for y in (90, 190):
        f.rect(x0, y, x1 - x0, h, rb)
        f.rect(x0, y, x1 - x0, h, stroke=INK, sw=2)
    def shifted():
        for l, a, b in lines:
            f.rect(X(l * (1 + z)) - 3, 190, 6, h, INK)
            f.line(X(l), 163, X(l * (1 + z)), 187, INK, 2.5, "5 4")
            f.tex(X(l * (1 + z)), 282, b, "middle", INK, 28)
    for l, a, b in lines:
        f.rect(X(l) - 3, 90, 6, h, INK)
        f.tex(X(l), 66, a, "middle", INK, 28)
    if hidden: step(f, hidden, shifted)
    else: shifted()
    if after: after(f, X)
    return f.svg()


def hook():
    lines = [(LA.HB, r"486{,}1\,\text{nm}", fi(round(LA.a["hook-Hb"], 1), 1) + r"\,\text{nm}"), (LA.HA, r"656{,}3\,\text{nm}", fi(round(LA.a["hook-Ha"], 1), 1) + r"\,\text{nm}")]
    return _spectra("kal816-hook", "Vedyn sinivihreä ja punainen absorptioviiva laboratoriossa ja galaksin valossa: "
                    "galaksin viivat ovat pidemmillä aallonpituuksilla.", lines, 0.0200, 450, 700)


def two_lines():
    z = LA.a["fig-z"]
    lines = [(LA.HB, r"486{,}1\,\text{nm}", fi(round(LA.HB * (1 + z), 1), 1) + r"\,\text{nm}"),
             (LA.HA, r"656{,}3\,\text{nm}", fi(round(LA.HA * (1 + z), 1), 1) + r"\,\text{nm}")]

    def after(f, X):
        def arrows():
            for l, *_ in lines:
                x = X(l * (1 + z))
                left = x > 480
                f.tex(X(l) - 16 if left else x + 14, 175, fi(round(l * z, 1), 1) + r"\,\text{nm}", "end" if left else "start", HOT, 30)
        step(f, "d", arrows)
    return _spectra("kal816-two", "Vedyn sinivihreä ja punainen viiva laboratoriossa ja galaksissa, jonka punasiirtymä "
                    "on 0,050.", lines, z, 440, 730, after, hidden="d")


def center():
    """What we observe: galaxies on both sides recede from us, faster the farther they are (to scale: v ∝ d)."""
    f = Fig("kal816-center", 340, "Kaavakuva: Linnunrata keskellä, ja sen molemmilla puolilla galakseja, jotka "
            "loittonevat meistä. Kauempana olevan galaksin nopeusnuoli on pidempi.", size=34)
    cy = 150
    P.galaxy(f, "g", 300, cy, 40, 19, -18, solid=True)
    f.tex(300, cy + 66, r"\text{me}", "middle", INK, 36)
    for d in (-2, -1, 1, 2):
        x = 300 + d * 108
        P.galaxy(f, "g", x, cy, 27, 14, 20, solid=True)
        s = 1 if d > 0 else -1
        f.arrow(x, cy - 40, x + s * 38 * abs(d), cy - 40, COLD, 6, 18)
    for d in (-2, -1, 1, 2):
        x = 300 + d * 108 + (1 if d > 0 else -1) * 19 * abs(d)
        f.tex(x, 66, ("2" if abs(d) == 2 else "") + r"\overline{v}", "middle", COLD, 36)
    return f.svg()


def _scene(f):
    """Us on the left, the galaxy on the right, light coming to us, the distance below."""
    f.rect(0, 0, 600, 330, "#101a2b", None, 0, 14)
    for k in range(34):
        f.circle((k * 137) % 590 + 5, (k * 71) % 320 + 5, 1.5, WHITE)
    P.galaxy(f, "kal816-sc", 80, 150, 70, 30, -20)
    P.galaxy(f, "kal816-sc", 510, 150, 78, 32, 18, first=False)
    pts = [f"{x:.1f},{150 + 24 * math.sin((430 - x) / (44 + (430 - x) * 0.05) * 2 * math.pi):.1f}" for x in range(150, 431, 3)]
    f.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ff6b5e" stroke-width="4"/>')
    f.arrow(176, 90, 120, 90, "#ff6b5e", 5, 18)
    f.line(80, 212, 510, 212, WHITE, 2.5)
    for x in (80, 510): f.line(x, 198, x, 226, WHITE, 2.5)
    f.tex(80, 62, r"\text{me}", "middle", WHITE, 32)
    f.tex(216, 90, r"\text{valo}", "middle", "#ff6b5e", 32)
    f.tex(295, 303, r"\text{ei mittakaavassa}", "middle", "#b8c4d6", 26, 300)


def example():
    f = Fig("kal816-ex", 330, "Galaksin valo tulee meille 150 megaparsekin päästä; Hα-viiva näkyy aallonpituudella "
            "679,3 nanometriä, laboratoriossa 656,3 nanometriä. Ei mittakaavassa.", size=34)
    _scene(f)
    f.tex(295, 248, r"d = 150\,\text{Mpc}", "middle", WHITE, 36, 280)
    f.tex(480, 62, r"\text{galaksi}", "middle", WHITE, 32)
    return f.svg()


def solution():
    f = Fig("kal816-sol", 390, "Galaksi 150 megaparsekin päässä ja Hα-viiva laboratoriossa ja galaksin valossa. "
            "Ei mittakaavassa.", size=34)
    _scene(f)
    f.tex(295, 248, r"d = 150\,\text{Mpc}", "middle", WHITE, 36, 280)
    f.tex(480, 62, r"\text{galaksi}", "middle", WHITE, 32)
    f.tex(300, 362, r"\lambda_0 = 656{,}3\,\text{nm},\ \ \lambda = 679{,}3\,\text{nm}", "middle", INK, 34, 560)
    return f.svg()


def cmb():
    """Before the click: microwaves from every direction. The stretching is the answer and appears on click."""
    f = Fig("kal816-cmb", 450, "Kaavakuva, ei mittakaavassa: taustasäteilyä tulee Maahan joka suunnasta. "
            "Paljastuksessa lyhytaaltoinen säteily venyy pitkäaaltoiseksi.", size=32)
    cx, cy = 300, 145
    f.circle(cx, cy, 34, "#2f6fbf", INK, 2.5)
    f.tex(cx, cy, r"\text{Maa}", "middle", WHITE, 28)
    for k in range(8):
        a = math.radians(45 * k + 22.5)
        f.arrow(cx + 140 * math.cos(a), cy - 130 * math.sin(a), cx + 62 * math.cos(a), cy - 62 * math.sin(a), HOT, 6, 18)

    def wave(x0, x1, y, lam):
        pts = [f"{x:.1f},{y + 22 * math.sin((x - x0) / lam * 2 * math.pi):.1f}" for x in range(x0, x1 + 1, 2)]
        f.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{HOT}" stroke-width="4"/>')

    def stretched():
        f.tex(24, 320, r"\text{silloin}", "start", INK, 30)
        wave(200, 560, 320, 24)
        f.tex(24, 410, r"\text{nyt}", "start", INK, 30)
        wave(200, 560, 410, 180)
        f.tex(380, 365, r"\text{ei mittakaavassa}", "middle", MUTED, 28, 300)
    step(f, "s", stretched)
    return f.svg()


def rotation():
    """The page's rotation-curve sketch, with the visible-matter curve below the measured one near the centre."""
    f = Fig("kal816-rot", 340, "Kaavakuva, ei mittakaavassa: tähtien ratanopeus galaksin keskustasta mitatun etäisyyden "
            "funktiona. Mitattu nopeus pysyy lähes vakiona, näkyvän aineen selittämä pienenee kaukana.", size=34)
    ax = Axes(f, (60, 280), (560, 40), x=(0, 1), y=(0, 1), xticks=[], yticks=[], xlabel="r", ylabel="v", grid=False)
    meas = lambda r: 0.82 * (1 - math.exp(-r / 0.07))
    expd = lambda r: min(meas(r), 0.82 * 1.50 * (r / 0.16) / (1 + (r / 0.16) ** 2) ** 0.75 * (1 - math.exp(-r / 0.03)))
    ax.curve(expd, 0, 1, MUTED, 4, dash="10 8")
    ax.curve(meas, 0, 1, COLD, 4)
    for r in (0.25, 0.4, 0.55, 0.7, 0.85):
        ax.point(r, meas(r), COLD, 7)
    f.tex(ax.X(0.5), ax.Y(0) + 38, r"\text{ei mittakaavassa}", "middle", MUTED, 28, 300)
    f.tex(ax.X(0.97), ax.Y(0.93), r"\text{mitattu}", "end", COLD, 34)
    f.tex(ax.X(0.97), ax.Y(0.3), r"\text{näkyvä aine}", "end", MUTED, 34)
    return f.svg()


def title():
    svg = P.hero()
    return svg.replace('viewBox="0 0 1200 600"', 'viewBox="305 0 580 600"')


def hubble():
    """The page's (d, v) graph of the simulation's galaxies with larger labels."""
    f = Fig("kal816-hub", 460, "Kuvaaja: kahdeksan galaksin mallin arvot ja origon kautta kulkeva suora v = H0 d.", size=28)
    ax = Axes(f, (110, 350), (440, 60), x=(0, 300), y=(0, 21000), xticks=[100, 200, 300], yticks=[7000, 14000, 21000],
              xlabel=r"d\ (\text{Mpc})", ylabel=r"v\ (\text{km/s})", yfmt=P._kfmt)
    ax.line([(0, 0), (300, 21000)], INK, 3)
    for k, d, _ in LA.GALAXIES:
        ax.point(d, LA.a[f"g{k}-v"], HOT, 8)
    f.tex(ax.X(215), ax.Y(18500), r"v = H_0\,d", "end", INK, 34, 200)
    f.tex(300, 436, r"\text{Pisteet: simulaation mallin arvoja}", "middle", HOT, 28, 520)
    return f.svg()


def timeline():
    """The page's timeline with room for every label on one line (not to scale)."""
    rows = [(r"t = 0", r"\text{alkuräjähdys}"), (r"3\text{–}20\,\text{min}", r"\text{vedyn ja heliumin ytimet}"),
            (r"380\,000\,\text{a}", r"\text{atomit ja taustasäteily}"), (r"\approx 2 \cdot 10^{8}\,\text{a}", r"\text{ensimmäiset tähdet}"),
            (r"9{,}2 \cdot 10^{9}\,\text{a}", r"\text{Aurinko ja Maa syntyvät}"), (r"13{,}8 \cdot 10^{9}\,\text{a}", r"\text{nyt}")]
    f = Fig("kal816-time", 485, "Aikajana, ei mittakaavassa: alkuräjähdys, ensimmäiset ytimet, atomit ja taustasäteily, "
            "ensimmäiset tähdet, Aurinko ja Maa, nyt.", size=26)
    f.defs_add('<linearGradient id="kal816-cool" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c92a2a"/>'
               '<stop offset="0.45" stop-color="#ffc078"/><stop offset="1" stop-color="#1971c2"/></linearGradient>')
    f.rect(16, 20, 16, 400, "url(#kal816-cool)", INK, 2, 8)
    for k, (t, ev) in enumerate(rows):
        y = 36 + k * 73
        f.circle(24, y, 10, WHITE, INK, 2.5)
        f.tex(48, y, t, "start", INK, 26, 190)
        f.tex(245, y, ev, "start", INK, 26, 350)
    f.tex(300, 462, r"\text{ei mittakaavassa}", "middle", MUTED, 26, 300)
    return f.svg()


def spectrum():
    """The page's spectrum figure without its bottom formula (the slide shows it) and with room for the labels."""
    svg = P.spektri()
    i = svg.rindex("<foreignObject")
    svg = svg[:i] + svg[svg.index("</foreignObject>", i) + 16:]
    return svg.replace('viewBox="0 0 600 350"', 'viewBox="0 0 600 290"')


def expansion():
    """The page's expansion figure with the row labels moved left, clear of galaxy A."""
    svg = P.laajeneminen()
    assert svg.count('x="12" ') == 2
    f = Fig("kal816-seen", 340, "", size=24)
    f.tex(330, 318, r"\text{nopeudet A:sta katsottuna}", "middle", COLD, 24, 420)
    note = f.svg()
    note = note[note.index("<foreignObject"):note.rindex("</svg>")]
    svg = svg.replace("</svg>", note + "</svg>")
    return svg.replace('x="12" ', 'x="-12" ').replace('viewBox="0 0 600 310"', 'viewBox="-50 25 640 312"')


def composition():
    """The page's composition bar with a heading that says what the shares are of."""
    svg = P.koostumus()
    f = Fig("kal816-comp", 200, "", size=24)
    f.tex(300, -6, r"\text{maailmankaikkeuden energiasisältö}", "middle", INK, 26, 560)
    head = f.svg()
    head = head[head.index("<foreignObject"):head.rindex("</svg>")]
    return svg.replace("</svg>", head + "</svg>").replace('viewBox="0 0 600 200"', 'viewBox="0 -28 600 228"')


FIGURES = {"composition": composition, "spectrum": spectrum, "expansion": expansion, "title": title, "hubble": hubble, "timeline": timeline, "hook": hook, "two-lines": two_lines, "center": center, "example": example, "solution": solution,
           "cmb": cmb, "rotation": rotation}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
