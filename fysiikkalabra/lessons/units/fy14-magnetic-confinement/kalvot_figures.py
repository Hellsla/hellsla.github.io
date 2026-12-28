"""Pictures of the slide deck of fy14-magnetic-confinement (work queue 120): new drawings beside the page's own figures. Facts and
numbers are the page's own. Forces red and starting at the body, velocities blue, magnetic field green."""
import importlib.util, math, pathlib
from figlib import Fig, INK, COLD, HOT, GOOD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14mc_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
FOCUS = "#7a5200"


def tex(f, x, y, s, size=34, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def unwrapped(name):
    """The page's own drawing; on a slide its labels stay on one line (the slide's type is wider than the page's)."""
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def arrow(f, x0, y0, x1, y1, colour, w=7, head=22):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def ring(f, x, y, r, colour=FOCUS, w=7, dash=""):
    f.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-dasharray="{dash}"/>')


def plus(f, x, y, r=26, sign="+"):
    f.circle(x, y, r, "#c2255c" if sign == "+" else COLD, WHITE, 3)
    f.line(x - r * .5, y, x + r * .5, y, WHITE, 6)
    if sign == "+": f.line(x, y - r * .5, x, y + r * .5, WHITE, 6)


def into(f, x0, y0, x1, y1, step=110):
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            page.otimes(f, x, y, 9); x += step
        y += step


def orbit0():
    f = Fig("fy14mc-kv-o0", 420, "Two magnetic fields into the page. Left, 1.0 tesla: a proton on a circle. Right, 2.0 tesla: a proton and a question mark instead of the circle.", width=1100)
    into(f, 60, 40, 480, 330); into(f, 640, 40, 1060, 330, 70)
    ring(f, 270, 190, 140, INK, 4, "14 10"); ring(f, 850, 330, 1, INK, 0)
    for x in (270, 850): arrow(f, x, 330, x + 150, 330, COLD, 8, 26); plus(f, x, 330); tex(f, x + 125, 295, r"\overline{v}", 40, COLD, w=60)
    f.circle(850, 190, 55, WHITE, MUTED, 4); tex(f, 850, 190, "?", 64, w=80)
    tex(f, 270, 395, r"B = 1.0\,\text{T}", 44); tex(f, 850, 395, r"B = 2.0\,\text{T}", 44)
    return f.svg()


def along():
    f = Fig("fy14mc-kv-al", 300, "Green magnetic field lines to the right and a proton whose blue velocity arrow points along a field line.", width=1000)
    for y in (60, 150, 240):
        arrow(f, 30, y, 970, y, GOOD, 4, 22)
    arrow(f, 300, 150, 560, 150, COLD, 12, 36); plus(f, 300, 150, 34)
    tex(f, 500, 100, r"\overline{v}", 48, COLD, w=80); tex(f, 940, 20, r"\overline{B}", 44, GOOD, w=80, h=60); tex(f, 180, 105, r"\overline{F} = \,?", 44, HOT)
    return f.svg()


def period():
    f = Fig("fy14mc-kv-per", 440, "Two circles of protons in the same field: the faster one, with speed 2v, has twice the radius. Both circle times are the same.", width=900)
    ring(f, 450, 180, 90, INK, 4); ring(f, 450, 270, 180, INK, 0)
    ring(f, 450, 90, 1, INK, 0)
    ring(f, 450, 200, 180, INK, 4, "14 10")
    f.line(450, 290, 450, 380, "none", 0)
    f.circle(450, 180, 6, INK)
    arrow(f, 450, 270, 540, 270, COLD, 8, 24); plus(f, 450, 270, 20); tex(f, 575, 255, r"\overline{v}", 36, COLD, w=60)
    arrow(f, 450, 380, 630, 380, COLD, 8, 24); plus(f, 450, 380, 20); tex(f, 660, 355, r"2\overline{v}", 36, COLD, w=80)
    f.line(450, 180, 450, 90, MUTED, 3); tex(f, 475, 135, "r", 40, w=50)
    f.line(450, 200, 270, 200, MUTED, 3); tex(f, 330, 180, "2r", 40, w=60)
    tex(f, 140, 410, r"\text{same}\ T", 44); tex(f, 120, 60, r"\overline{B}\ \text{uniform}", 40, GOOD)
    return f.svg()


def deut():
    f = Fig("fy14mc-kv-d", 500, "A deuteron circling in a magnetic field of 5.0 tesla into the page with speed 1.0 times ten to the six metres per second; the radius r is asked.", width=700)
    into(f, 60, 40, 690, 420, 105)
    ring(f, 350, 220, 180, INK, 5, "14 10")
    f.line(350, 220, 350, 40, MUTED, 5); tex(f, 395, 130, "r", 56, w=60)
    arrow(f, 350, 400, 580, 400, COLD, 11, 32); plus(f, 350, 400, 32); tex(f, 540, 355, r"\overline{v}", 52, COLD, w=80)
    tex(f, 560, 470, r"B = 5.0\,\text{T}", 40, GOOD)
    tex(f, 180, 470, r"v = 1.0 \cdot 10^{6}\,\text{m/s}", 40, w=400)
    return f.svg()


def mirror0():
    f = Fig("fy14mc-kv-m0", 440, "A magnetic mirror: green field lines squeezed together at both ends between two coils. In the middle two protons, one moving almost along the field, one mostly across it.", width=1200)
    for s in (-1, 1):
        for a in (60, 150):
            pts = [(x, 220 + s * a / math.sqrt(1 + 3 * ((x - 600) / 450) ** 2)) for x in range(150, 1051, 15)]
            f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", GOOD, 4)
    f.line(120, 220, 1080, 220, GOOD, 4)
    for x in (150, 1050):
        for y in (90, 290): f.rect(x - 22, y, 44, 60, "#e8833a", INK, 3, 6)
    for x, ang, t in ((420, 18, r"\text{small}\ \theta"), (760, 72, r"\text{large}\ \theta")):
        dx, dy = 140 * math.cos(math.radians(ang)), 140 * math.sin(math.radians(ang))
        arrow(f, x, 220, x + dx, 220 - dy, COLD, 9, 28); plus(f, x, 220, 24)
        f.line(x, 248, x, 385, MUTED, 2)
        tex(f, x, 412, t, 42, w=240, h=50)
    tex(f, 150, 40, r"B_{\max}", 42); tex(f, 1050, 40, r"B_{\max}", 42); tex(f, 600, 28, r"B_0", 42, w=100, h=56)
    return f.svg()


def earth():
    f = Fig("fy14mc-kv-e", 460, "The Earth with magnetic field lines from pole to pole; a charged particle spirals along one line and turns back near both poles, where the northern lights glow.", width=900)
    for a in (190, 300):
        for s in (-1, 1):
            f.path(f"M450,120 C{450 + s * a * 1.1},30 {450 + s * a * 1.1},430 450,340", "none", GOOD, 4)
    for y in (116, 344): f.add(f'<ellipse cx="450" cy="{y}" rx="70" ry="20" fill="#69db7c" opacity="0.85"/>')
    f.circle(450, 230, 108, "#4c8fd0", INK, 4)
    f.path("M410,170 q50,-20 80,15 q-15,35 -50,25 q-5,45 25,75 q-55,0 -50,-55 z", "#7ab77a", INK, 2)
    pts = []
    for i in range(241):
        u = 0.17 + 0.66 * i / 240
        b = lambda p0, p1, p2, p3: (1 - u) ** 3 * p0 + 3 * u * (1 - u) ** 2 * p1 + 3 * u * u * (1 - u) * p2 + u ** 3 * p3
        x, y = b(450, 780, 780, 450), b(120, 30, 430, 340)
        r = 8 + 20 * math.sin(math.pi * i / 240)
        pts.append((x + r * math.cos(i * .42), y + r * .55 * math.sin(i * .42)))
    f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", INK, 3)
    tex(f, 450, 40, r"\text{north: northern lights}", 38, w=480); tex(f, 450, 430, r"\text{south}", 38)
    return f.svg()


def drift():
    f = Fig("fy14mc-kv-dr", 460, "Cross-section of the plasma ring, the centre of the ring to the left. Ions drift up, electrons down, an electric field points from the positive top to the negative bottom, and the whole plasma moves outward, to the right.", width=1100)
    f.line(90, 20, 90, 440, MUTED, 4, "16 12"); tex(f, 190, 40, r"\text{centre}", 38, w=200)
    f.circle(500, 230, 200, "#fcc2d7", METAL_EDGE, 8)
    for x in (430, 500, 570): plus(f, x, 90 if x == 500 else 100, 24)
    for x in (430, 500, 570): plus(f, x, 370 if x == 500 else 360, 24, "-")
    arrow(f, 345, 250, 345, 130, "#c2255c", 8, 26); tex(f, 215, 165, r"\text{ions}", 34, w=110)
    arrow(f, 345, 265, 345, 385, COLD, 8, 26); tex(f, 205, 300, r"\text{electrons}", 34, w=190)
    arrow(f, 500, 150, 500, 310, FOCUS, 10, 30); tex(f, 550, 230, r"\overline{E}", 48, FOCUS, w=80)
    arrow(f, 700, 230, 900, 230, INK, 18, 46); tex(f, 915, 170, r"\text{drifts outward}", 40, w=360)
    tex(f, 230, 440, r"B\ \text{stronger}", 36, GOOD, w=200); tex(f, 900, 440, r"B\ \text{weaker}", 36, GOOD, w=240)
    return f.svg()


def collide():
    f = Fig("fy14mc-kv-col", 420, "Two charged particles spiralling on neighbouring field lines collide and jump to other lines; below, a wavy, turbulent band of plasma.", width=1100)
    for y in (50, 120, 190):
        arrow(f, 30, y, 1070, y, GOOD, 3, 18)
    for x0, y0, s in ((120, 50, 1), (120, 190, -1)):
        pts = [(x0 + i * 1.7, y0 + s * max(0, i - 150) * .34 + 22 * math.sin(i * .11)) for i in range(211)]
        f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", INK, 3)
    ring(f, 500, 120, 56); plus(f, 484, 108, 18); plus(f, 518, 134, 18)
    top = [(x, 270 + 26 * math.sin(x * .028) + 12 * math.sin(x * .083)) for x in range(40, 1061, 10)]
    bot = [(x, 350 + 30 * math.sin(x * .028 + .9) + 14 * math.sin(x * .061)) for x in range(1060, 39, -10)]
    f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in top + bot) + " Z", "#fcc2d7", "#c2255c", 4)
    tex(f, 760, 85, r"\text{collisions}", 40, w=260, h=50); tex(f, 550, 410, r"\text{turbulence, instabilities}", 40, w=600, h=50)
    return f.svg()


def pe():
    f = Fig("fy14mc-kv-pe", 320, "A proton on a circle of radius 20.9 mm and an electron whose circle is a question mark.", width=1000)
    ring(f, 270, 140, 110, INK, 4, "14 10"); plus(f, 270, 250, 28)
    ring(f, 740, 140, 60, MUTED, 4, "10 8"); plus(f, 740, 200, 18, "-"); tex(f, 740, 140, "?", 60, w=80)
    tex(f, 270, 300, r"\text{proton: } r = 20.9\,\text{mm}", 40, w=480, h=50); tex(f, 740, 300, r"\text{electron: } r = \,?", 40, w=440, h=50)
    return f.svg()


FIGURES = {"orbit0": orbit0, "along": along, "period": period, "deut": deut, "mirror0": mirror0, "earth": earth, "drift": drift, "collide": collide, "pe": pe,
           "lorentz": unwrapped("lorentz"), "mirror": unwrapped("mirror"), "torus": unwrapped("torus")}
