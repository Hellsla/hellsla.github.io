"""Pictures of the slide deck of fy14-plasma (work queue 120.2): new drawings beside the page's own figures. Facts and numbers are
the page's own. Positive particles red, electrons blue, as on the page."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14pl_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def ring(f, x, y, rx, ry, colour, w):
    f.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{colour}" stroke-width="{w}"/>')


def sun(f, x, y, r):
    f.circle(x, y, r, "#ffe066", SUN, 8)


def p2():
    f = Fig("fy14pl-kv-p2", 560, "The centre of the Sun, at 15.7 million kelvins, and the ring-shaped plasma of ITER, about ten times hotter. How do their pressures compare?", width=1000)
    sun(f, 250, 220, 160); f.circle(250, 220, 34, WHITE, SUN, 6)
    ring(f, 750, 220, 190, 110, METAL_EDGE, 70); ring(f, 750, 220, 190, 110, PINK, 26)
    word(f, 250, 430, "Sun's centre", 44, w=420); word(f, 750, 430, "ITER", 44, w=200)
    tex(f, 466, 180, r"10\times", 48, w=100); arrow(f, 422, 225, 515, 225, SUN, 10, 30)
    tex(f, 500, 520, r"p_\text{ITER} \text{ } ? \text{ } p_\text{Sun}", 60, w=700, h=90)
    return f.svg()


def states():
    """The four states of matter as particle pictures."""
    f = Fig("fy14pl-kv-st", 330, "Four boxes of particles: a solid with particles in rows, a liquid with particles close but disordered, a gas with particles far apart, and a plasma with separate positive ions and electrons.", width=1200)
    for k, name in enumerate(("solid", "liquid", "gas", "plasma")):
        x = 15 + k * 300
        f.rect(x, 10, 270, 240, WHITE, INK, 4, 16)
        word(f, x + 135, 295, name, 46, PINK if name == "plasma" else INK, w=280)
    for i in range(5):
        for j in range(4):
            f.circle(60 + i * 45, 80 + j * 45, 20, MUTED, WHITE, 2)
    for x, y in ((350, 222), (392, 228), (434, 220), (477, 229), (522, 222), (362, 182), (405, 188), (450, 178), (500, 186), (540, 180), (380, 144), (430, 137), (485, 146)):
        f.circle(x, y, 20, MUTED, WHITE, 2)
    for x, y in ((655, 50), (770, 90), (690, 160), (835, 190), (650, 220), (830, 45)):
        f.circle(x, y, 20, MUTED, WHITE, 2)
    for x, y in ((950, 60), (1060, 120), (965, 185), (1130, 205), (1120, 50)):
        pos(f, x, y)
    for x, y in ((1020, 45), (940, 125), (1150, 130), (1055, 200), (995, 110)):
        ele(f, x, y)
    return f.svg()


def current():
    f = Fig("fy14pl-kv-cu", 480, "A plasma between two electrodes: the positive ions drift towards the negative electrode and the electrons towards the positive one. Together the moving charges form a current.", width=1000)
    f.rect(150, 90, 700, 260, "#fff0f6", PINK, 4, 24)
    f.rect(110, 90, 40, 260, GREY, INK, 4, 6); f.rect(850, 90, 40, 260, GREY, INK, 4, 6)
    tex(f, 130, 50, "+", 60, w=80); tex(f, 870, 50, "-", 60, w=80)
    for x, y in ((300, 150), (520, 280), (700, 160)):
        pos(f, x, y, 26); arrow(f, x + 30, y, x + 120, y, RED, 9, 28)
    for x, y in ((350, 260), (570, 135), (760, 290)):
        ele(f, x, y, 20); arrow(f, x - 24, y, x - 114, y, BLUE, 9, 28)
    g = "quasi-neutral"
    word(f, 500, 420, "as many + as -, and they can move", 46, w=900)
    return f.svg()


def sort():
    """Seven cards of the page's sorting task; the answers come with the reveal."""
    f = Fig("fy14pl-kv-so", 560, "Seven picture cards: classroom air, a lightning channel, the centre of the Sun, a neon sign, ice on a frozen lake, the air at 110 kilometres during an aurora, and the fuel inside ITER.", width=1200)
    spots = ((15, 10), (315, 10), (615, 10), (915, 10), (165, 290), (465, 290), (765, 290))
    names = ("classroom air", "lightning", "Sun's centre", "neon sign", "lake ice", "aurora", "ITER fuel")
    for (x, y), name in zip(spots, names):
        f.rect(x, y, 270, 250, WHITE, INK, 4, 16)
        word(f, x + 135, y + 212, name, 38, w=270)
    # classroom air
    for dx, dy in ((60, 50), (140, 90), (215, 45), (90, 140), (190, 145)):
        f.circle(15 + dx, 10 + dy, 14, MUTED); f.circle(15 + dx + 22, 10 + dy, 14, MUTED)
    f.path("M460,30 L425,100 L455,104 L420,170", "none", SUN, 10)
    sun(f, 750, 100, 70); f.circle(750, 100, 16, WHITE, SUN, 4)
    f.rect(955, 55, 190, 90, "#212529", INK, 4, 20); f.path("M980,100 Q1005,60 1030,100 T1080,100 T1125,100", "none", "#ff6b6b", 9)
    f.rect(195, 355, 210, 70, "#d0ebff", "#74c0fc", 6, 10); f.line(230, 372, 285, 400, WHITE, 6)
    for k, c in enumerate((GREEN, "#40c057", "#69db7c")):
        f.path(f"M{515 + k * 55},450 Q{545 + k * 55},390 {520 + k * 55},320", "none", c, 18)
    ring(f, 900, 390, 90, 50, METAL_EDGE, 30); ring(f, 900, 390, 90, 50, PINK, 12)
    f.add('<g class="f" data-f="g1">')
    for (x, y), yes in zip(spots, (False, True, True, True, False, True, True)):
        f.rect(x, y, 270, 250, "none", PINK if yes else MUTED, 12 if yes else 5, 16)
    f.add("</g>")
    return f.svg()


def aurora_path():
    f = Fig("fy14pl-kv-au", 640, "The solar wind, a plasma from the Sun, disturbs the Earth's magnetic field. Electrons of a few kiloelectronvolts follow the field lines down towards the polar regions and hit the air 100 to 150 kilometres up, which glows.", width=1100)
    sun(f, 90, 300, 70)
    for y in (200, 300, 400):
        arrow(f, 190, y, 340, y, SUN, 9, 28)
    word(f, 270, 470, "solar wind", 44, w=320)
    cx, cy = 750, 330
    for s in (1, -1):
        for a, b in ((150, 210), (220, 300)):
            f.path(f"M{cx + s * 40},{cy - 118} C{cx + s * a},{cy - b} {cx + s * (a + 90)},{cy - 40} {cx + s * (a + 90)},{cy} C{cx + s * (a + 90)},{cy + 40} {cx + s * a},{cy + b} {cx + s * 40},{cy + 118}", "none", METAL_EDGE, 4)
    f.circle(cx, cy, 130, "#a5d8ff", INK, 4)
    ring(f, cx, cy - 122, 66, 17, GREEN, 14); ring(f, cx, cy + 122, 66, 17, GREEN, 14)
    for x, y in ((cx - 92, cy - 185), (cx + 92, cy - 185)):
        ele(f, x, y, 18); arrow(f, x + (14 if x < cx else -14), y + 14, x + (38 if x < cx else -38), y + 46, BLUE, 7, 22)
    word(f, cx, cy, "Earth", 44, w=200)
    word(f, cx, 60, "electrons follow the field lines", 40, BLUE, w=700)
    word(f, cx, 600, "green ring: auroral oval", 40, GREEN, w=600)
    return f.svg()


def colours():
    f = Fig("fy14pl-kv-co", 520, "Height above Finland: electrons hit the air at about 100 to 150 kilometres. There oxygen gives green light and nitrogen blue and violet light; higher up oxygen gives red light.", width=900)
    f.rect(0, 0, 900, 520, "#0b1d3a")
    for x in (80, 170, 260, 350):
        f.line(x, 90, x, 200, "#fa5252", 26); f.line(x, 210, x, 420, "#40c057", 26); f.line(x, 420, x, 470, "#9775fa", 26)
    for x in (125, 215, 305):
        ele(f, x, 35, 18); arrow(f, x, 56, x, 108, WHITE, 6, 20)
    word(f, 650, 130, "higher up, red: oxygen", 40, "#ffc9c9", w=470)
    for y in (210, 470):
        f.line(400, y, 440, y, WHITE, 5)
    f.line(440, 210, 440, 470, WHITE, 5)
    tex(f, 660, 245, r"100\text{–}150\,\text{km}", 48, WHITE, w=420)
    word(f, 660, 340, "green: oxygen", 40, "#d3f9d8", w=420)
    word(f, 660, 440, "blue, violet: nitrogen", 40, "#e5dbff", w=440)
    return f.svg()


def box():
    """A box of ITER-like plasma: ions and electrons hit the wall of an imagined surface."""
    f = Fig("fy14pl-kv-bx", 560, "A box of plasma containing ions and an equal number of electrons, all at 150 million kelvins. Both kinds of particle hit the walls.", width=900)
    f.rect(150, 40, 600, 360, "#fff0f6", INK, 6, 12)
    for x, y, dx, dy in ((260, 120, -60, -30), (450, 210, 70, 20), (640, 300, 62, 0), (340, 320, -20, 50)):
        pos(f, x, y, 24); arrow(f, x + (dx and dx * .45), y + dy * .45, x + dx * 1.4, y + dy * 1.4, RED, 7, 22)
    for x, y, dx, dy in ((550, 110, 40, -50), (240, 240, -62, 10), (500, 340, 10, 40), (660, 180, 66, -10)):
        ele(f, x, y, 18); arrow(f, x + dx * .4, y + dy * .4, x + dx * 1.2, y + dy * 1.2, BLUE, 7, 22)
    tex(f, 450, 450, r"n_\text{i} = n_\text{e} = 1.0 \cdot 10^{20}\,\text{m}^{-3}", 48, w=880)
    tex(f, 450, 525, r"T = 1.5 \cdot 10^{8}\,\text{K}", 48, w=600)
    return f.svg()


def compare():
    """The Sun's core and ITER's plasma side by side: hotter, and how many particles in a cubic metre."""
    f = Fig("fy14pl-kv-cp", 575, "Two cubes of one cubic metre. The Sun's core: 15.7 million kelvins and 1.2 times 10 to the 32 particles, ions and electrons. ITER's planned plasma: 150 million kelvins and 2 times 10 to the 20 particles, ions and electrons.", width=1200)
    for x, name, col in ((60, "Sun's core", "#ffe066"), (660, "ITER plasma", "#fcc2d7")):
        f.rect(x, 80, 480, 280, col, INK, 5, 12)
        word(f, x + 240, 40, name, 46, w=420)
    for i in range(19):
        for j in range(11):
            f.circle(83 + i * 24, 101 + j * 24, 8, INK)
    for x, y in ((760, 160), (990, 130), (880, 270), (1070, 300)):
        f.circle(x, y, 8, INK)
    tex(f, 300, 420, r"1.57 \cdot 10^{7}\,\text{K}", 46, w=440); tex(f, 900, 420, r"1.5 \cdot 10^{8}\,\text{K}", 46, w=440)
    tex(f, 300, 485, r"1.2 \cdot 10^{32}\ \text{particles per m}^3", 40, w=580); tex(f, 900, 485, r"2.0 \cdot 10^{20}\ \text{particles per m}^3", 40, w=580)
    word(f, 600, 545, "particles = ions + electrons", 36, MUTED, w=700)
    return f.svg()


def confine():
    """The energy confinement time as a tank that leaks."""
    f = Fig("fy14pl-kv-cf", 520, "A plasma drawn as a tank holding 60 megajoules of energy, leaking 30 megawatts through particle escape and radiation.", width=900)
    f.rect(200, 60, 400, 340, WHITE, INK, 6, 30)
    f.rect(206, 150, 388, 244, "#fcc2d7", rx=24)
    tex(f, 400, 260, r"60\,\text{MJ}", 66, w=340, h=90)
    arrow(f, 600, 340, 780, 440, SUN, 22, 56)
    tex(f, 760, 300, r"30\,\text{MW}", 54, w=280)
    word(f, 400, 470, "particles escape, plasma radiates", 38, w=600)
    return f.svg()


def triple():
    """Three quantities that must all be large at once."""
    f = Fig("fy14pl-kv-tr", 300, "Three circles multiplied together: density n, temperature T and confinement time tau.", width=1000)
    for x, s, name, col in ((160, "n", "density", BLUE), (500, "T", "temperature", RED), (840, r"\tau_\text{E}", "confinement", GREEN)):
        f.circle(x, 110, 100, WHITE, col, 14)
        tex(f, x, 110, s, 80, col, w=180, h=110)
        word(f, x, 260, name, 46, col, w=320)
    tex(f, 330, 110, r"\times", 80, w=90, h=100); tex(f, 670, 110, r"\times", 80, w=90, h=100)
    return f.svg()


def mistake():
    f = Fig("fy14pl-kv-mi", 360, "A student's calculation on a notebook card: p equals n k T with the ion density only, giving 2.1 times 10 to the 5 pascals.", width=1200)
    f.rect(100, 20, 1000, 320, WHITE, MUTED, 5, 16)
    tex(f, 600, 90, r"p = nkT", 56, w=600)
    tex(f, 600, 180, r"= 1.0 \cdot 10^{20}\,\text{m}^{-3} \cdot 1.381 \cdot 10^{-23}\,\text{J/K} \cdot 1.5 \cdot 10^{8}\,\text{K}", 42, w=990)
    tex(f, 600, 270, r"= 2.1 \cdot 10^{5}\,\text{Pa}", 56, w=600)
    return f.svg()


def photo(name, label):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 1600 900" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="1600" height="900"/></svg>'
    return draw


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


FIGURES = {"ionisation": own("ionisation"), "pressure": own("pressure"), "hero": hero, "p2": p2, "states": states, "current": current, "sort": sort, "solarwind": aurora_path, "colours": colours,
           "box": box, "compare": compare, "confine": confine, "triple": triple, "mistake": mistake,
           "lightning": photo("lightning", "Photograph of lightning."), "aurora": photo("aurora", "Photograph of green northern lights in the night sky.")}
