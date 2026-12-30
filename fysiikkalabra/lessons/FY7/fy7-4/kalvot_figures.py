"""Figures only the lesson slides of fy7-4 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's
figures: force red, current violet, magnetic field green, N pole and S pole as in figures.py; a dot in a circle is out
of the page, a cross into it."""
import math
import re
from figlib import Fig, INK, MUTED, WHITE, COPPER, IRON, METAL_EDGE, SAND_LIGHT, SAND_DARK, HOT, HOT_LIGHT, COLD_LIGHT, GOOD, n

FORCE, CURRENT, FIELD, NPOLE, SPOLE = HOT, "#7048e8", GOOD, HOT_LIGHT, COLD_LIGHT


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


PAPER = "#fffefa"  # the slide card's colour


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def into(f, x, y, r=22, colour=CURRENT):
    f.circle(x, y, r, WHITE, colour, 4)
    d = r * 0.55
    f.line(x - d, y - d, x + d, y + d, colour, 4); f.line(x + d, y - d, x - d, y + d, colour, 4)


def out(f, x, y, r=22, colour=CURRENT):
    f.circle(x, y, r, WHITE, colour, 4)
    f.circle(x, y, r * 0.33, colour)


def pole(f, x, y, w, h, kind, size=40):
    f.rect(x, y, w, h, NPOLE if kind == "N" else SPOLE, INK, 3, 6)
    f.tex(x + w / 2, y + h / 2, r"\text{" + kind + "}", "middle", INK, size)


def _vertical(f):
    """N above, S below, the field downwards, the wire end-on in the middle."""
    pole(f, 110, 20, 290, 80, "N", 46)
    pole(f, 110, 400, 290, 80, "S", 46)


def title():
    f = Fig("k74-title", 500, "Johdin päästä päin magneetin napojen välissä: kenttä alaspäin, virta paperiin päin ja voima vasemmalle.", size=42)
    _vertical(f)
    def B():
        for x in (150, 360):
            f.arrow(x, 112, x, 388, FIELD, 6, 26)
        f.tex(378, 250, r"\overline{B}", "start", FIELD, 52)
    def I():
        into(f, 255, 250, 34)
        f.tex(255, 318, r"I", "middle", CURRENT, 52)
    def F():
        f.arrow(221, 250, 60, 250, FORCE, 9, 32)
        f.tex(70, 204, r"\overline{F}", "middle", FORCE, 52)
    step(f, "B", B); step(f, "I", I); step(f, "F", F)
    return crop(f.svg(), 20, 0, 420, 500)


def swing():
    f = Fig("k74-swing", 500, "Periaatekuva: johdin päästä päin magneetin napojen välissä. Kenttä osoittaa alaspäin N-navalta S-navalle, virta kulkee paperiin päin ja voima työntää johdinta vasemmalle.", size=42)
    _vertical(f)
    for x in (150, 360):
        f.arrow(x, 112, x, 388, FIELD, 6, 26)
    f.tex(378, 250, r"\overline{B}", "start", FIELD, 52)
    into(f, 255, 250, 34)
    f.tex(255, 318, r"I", "middle", CURRENT, 52)
    f.arrow(221, 250, 60, 250, FORCE, 9, 32)
    f.tex(70, 204, r"\overline{F}", "middle", FORCE, 52)
    return crop(f.svg(), 20, 0, 420, 500)


def hand():
    f = Fig("k74-hand", 460, "Oikean käden sääntö kolmena kohtisuorana nuolena: peukalo virran suuntaan oikealle, sormet kentän suuntaan kohti katsojaa, voima kämmenestä ulos alaspäin.", size=36)
    ox, oy = 220, 130
    f.arrow(ox, oy, ox + 240, oy, CURRENT, 7, 28)
    f.arrow(ox, oy, ox - 120, oy + 110, FIELD, 7, 28)
    f.arrow(ox, oy, ox, oy + 270, FORCE, 7, 28)
    f.circle(ox, oy, 9, INK)
    f.tex(ox + 215, oy - 40, r"I", "middle", CURRENT, 48)
    f.tex(ox + 140, oy + 40, r"\text{peukalo}", "middle", INK, 38, 170)
    f.tex(ox - 138, oy + 100, r"\overline{B}", "end", FIELD, 48)
    f.tex(ox - 110, oy + 164, r"\text{sormet}", "middle", INK, 38, 150)
    f.tex(ox + 24, oy + 230, r"\overline{F}", "start", FORCE, 48)
    f.tex(ox + 24, oy + 290, r"\text{kämmen}", "start", INK, 38, 170)
    return crop(f.svg(), 0, 50, 480, 390)


def _option(fid, dx, dy):
    """The wire end-on between an N pole (left) and an S pole (right), current out of the page; a force arrow (dx, dy)."""
    f = Fig(fid, 360, "Vaihtoehto: magneetin N-napa vasemmalla, S-napa oikealla, johtimen virta paperista ulos ja punainen voiman nuoli.", width=360, size=44)
    pole(f, 6, 80, 58, 210, "N", 46)
    pole(f, 296, 80, 58, 210, "S", 46)
    for y in (58, 312):
        f.arrow(70, y, 290, y, FIELD, 4, 20)
    f.tex(180, 28, r"\overline{B}", "middle", FIELD, 44)
    out(f, 180, 185, 26)
    f.arrow(180 + 25 * dx, 185 + 25 * dy, 180 + 108 * dx, 185 + 108 * dy, FORCE, 9, 30)
    return f.svg()


def opt_left(): return _option("k74-oa", -1, 0)
def opt_right(): return _option("k74-ob", 1, 0)
def opt_up(): return _option("k74-oc", 0, -1)
def opt_down(): return _option("k74-od", 0, 1)


def reverse():
    f = Fig("k74-rev", 560, "Kaksi kuvaa: kenttä oikealle. Ylemmässä virta paperista ulos ja voima ylös. Alemmassa virta paperiin päin, ja voima ilmestyy alaspäin.", size=40)
    for y0 in (0, 290):
        pole(f, 10, y0 + 35, 66, 210, "N")
        pole(f, 424, y0 + 35, 66, 210, "S")
        for y in (y0 + 14, y0 + 268):
            f.arrow(90, y, 410, y, FIELD, 4, 20)
        f.tex(370, y0 + 48, r"\overline{B}", "middle", FIELD, 40)
    f.line(10, 286, 490, 286, MUTED, 2, "8 8")
    out(f, 230, 140, 26)
    f.arrow(230, 115, 230, 36, FORCE, 8, 28)
    f.tex(252, 92, r"\overline{F}", "start", FORCE, 44)
    f.tex(130, 140, r"I", "middle", CURRENT, 44)
    into(f, 230, 430, 26)
    f.tex(130, 430, r"I", "middle", CURRENT, 44)
    def F():
        f.arrow(230, 455, 230, 536, FORCE, 8, 28)
        f.tex(252, 484, r"\overline{F}", "start", FORCE, 44)
    step(f, "vast", F)
    return crop(f.svg(), 0, -2, 500, 576)


def angle():
    f = Fig("k74-angle", 500, "Periaatekuva ylhäältä: kenttä oikealle, johdin kulmassa alfa kenttään nähden. Kentän johdinta vastaan kohtisuora komponentti on B sin alfa, ja voima osoittaa paperiin päin.", size=40)
    for y in (70, 190, 310, 430):
        f.line(20, y, 580, y, FIELD, 3)
        f.path(f"M520,{y} l-22,-11 v22 Z", FIELD)
    f.tex(566, 36, r"\overline{B}", "end", FIELD, 46)
    cx, cy, a = 280, 310, math.radians(40)
    dx, dy = math.cos(a), -math.sin(a)
    f.line(cx - 250 * dx * 0.7, cy - 250 * dy * 0.7, cx + 330 * dx, cy + 330 * dy, COPPER, 11, cap="round")
    nx, ny = -math.sin(a), -math.cos(a)
    f.arrow(cx + 50 * dx + 32 * nx, cy + 50 * dy + 32 * ny, cx + 200 * dx + 32 * nx, cy + 200 * dy + 32 * ny, CURRENT, 6, 24)
    f.tex(cx + 110 * dx + 68 * nx, cy + 110 * dy + 68 * ny, "I", "middle", CURRENT, 46)
    f.path(f"M{cx + 90},{cy} A90,90 0 0 0 {n(cx + 90 * dx)},{n(cy + 90 * dy)}", stroke=INK, w=3)
    f.tex(cx + 122, cy - 38, r"\alpha", "middle", INK, 44)
    px, py = cx + 180 * dx, cy + 180 * dy
    perp = (math.sin(a), math.cos(a))
    L = 118
    tx, ty = px + L * perp[0], py + L * perp[1]
    f.add(f'<line x1="{n(px)}" y1="{n(py)}" x2="{n(tx - 16 * perp[0])}" y2="{n(ty - 16 * perp[1])}" stroke="{FIELD}" stroke-width="5" stroke-dasharray="12 8"/>')
    f.path(f"M{n(tx)},{n(ty)} L{n(tx - 22 * perp[0] - 11 * perp[1])},{n(ty - 22 * perp[1] + 11 * perp[0])} L{n(tx - 22 * perp[0] + 11 * perp[1])},{n(ty - 22 * perp[1] - 11 * perp[0])} Z", FIELD)
    f.tex(594, ty + 78, r"B\sin\alpha", "end", FIELD, 42, 260)
    into(f, cx, cy, 26, FORCE)
    f.tex(cx + 8, cy + 62, r"\overline{F}", "start", FORCE, 46)
    return f.svg()


def _ex1(solved):
    what = "Voima osoittaa kummassakin kuvassa paperiin päin." if solved else "Johtimen osan pituus kentässä on 8,0 senttimetriä."
    f = Fig("k74-ex1s" if solved else "k74-ex1", 620, "Kaksi kuvaa ylhäältä: kenttä oikealle. Kohdassa a johdin on kohtisuorassa kenttää vastaan, kohdassa b 50 asteen kulmassa. " + what, size=40)
    for y0, deg, tag in ((0, 90, "a)"), (310, 50, "b)")):
        for y in (y0 + 60, y0 + 160, y0 + 260):
            f.line(70, y, 470, y, FIELD, 3)
            f.path(f"M480,{y} l-22,-11 v22 Z", FIELD)
        cx, cy, a = 260, y0 + 160, math.radians(deg)
        dx, dy = math.cos(a), -math.sin(a)
        L = 120
        f.line(cx - L * dx, cy - L * dy, cx + L * dx, cy + L * dy, COPPER, 12, cap="round")
        nx, ny = -math.sin(a), -math.cos(a)
        f.arrow(cx - 30 * dx + 36 * nx, cy - 30 * dy + 36 * ny, cx + 80 * dx + 36 * nx, cy + 80 * dy + 36 * ny, CURRENT, 6, 24)
        f.tex(cx + 30 * dx + 70 * nx, cy + 30 * dy + 70 * ny, "I", "middle", CURRENT, 46)
        f.tex(22, y0 + 24, r"\text{" + tag + "}", "start", INK, 42)
        f.tex(494, y0 + 160, r"\overline{B}", "start", FIELD, 46)
        if deg != 90:
            f.path(f"M{cx + 72},{cy} A72,72 0 0 0 {n(cx + 72 * dx)},{n(cy + 72 * dy)}", stroke=INK, w=3)
            f.tex(cx + 92, cy - 40, r"50^\circ", "start", INK, 40, 90)
        if solved:
            into(f, cx, cy, 24, FORCE)
            f.tex(cx + 30, cy + 44, r"\overline{F}", "start", FORCE, 46)
        elif deg == 90:
            f.tex(cx + 24, cy + 52, r"8{,}0\,\text{cm}", "start", INK, 38, 170)
    return f.svg()


def ex1(): return _ex1(False)
def ex1s(): return _ex1(True)


def wires():
    f = Fig("k74-wires", 690, "Kaksi periaatekuvaa rinnakkaisista johtimista päästä päin. Ylhäällä virrat samaan suuntaan paperista ulos: johtimet vetävät toisiaan. Alhaalla virrat vastakkaisiin suuntiin: johtimet hylkivät.", width=500, size=36)
    for y0, same in ((0, True), (340, False)):
        x1, x2, y, d = 190, 340, y0 + 180, 150
        f.circle(x1, y, d, "none", FIELD, 3)
        f.path(f"M{x1},{y - d} l20,-11 v22 Z", FIELD)
        f.arrow(x2, y - 28, x2, y - 104, FIELD, 6, 22)
        f.tex(x2 + 20, y - 92, r"\overline{B}_1", "start", FIELD, 40)
        out(f, x1, y, 22)
        (out if same else into)(f, x2, y, 22)
        f.tex(x1, y + 60, r"I_1", "middle", CURRENT, 40)
        f.tex(x2 + 30, y + 56, r"I_2", "start", CURRENT, 40)
        if same:
            f.arrow(x2 - 21, y, x2 - 71, y, FORCE, 8, 22); f.arrow(x1 + 21, y, x1 + 71, y, FORCE, 8, 22)
            f.tex(x2 - 48, y - 34, r"\overline{F}", "middle", FORCE, 40)
        else:
            f.arrow(x2 + 21, y, x2 + 100, y, FORCE, 8, 24); f.arrow(x1 - 21, y, x1 - 100, y, FORCE, 8, 24)
            f.tex(x2 + 70, y - 34, r"\overline{F}", "middle", FORCE, 40)
        f.tex(490, y0 + 300, r"\text{vetävät}" if same else r"\text{hylkivät}", "end", INK, 38, 160)
    f.line(20, 335, 480, 335, MUTED, 2, "8 8")
    return f.svg()


def loop():
    f = Fig("k74-loop", 500, "Virtasilmukka akselin suunnasta N- ja S-navan välissä. Toisessa sivussa virta paperiin päin ja voima alas, toisessa virta paperista ulos ja voima ylös: silmukka kääntyy vastapäivään.", size=40)
    pole(f, 10, 100, 80, 300, "N", 46)
    pole(f, 510, 100, 80, 300, "S", 46)
    for y in (130, 370):
        f.arrow(100, y, 500, y, FIELD, 3, 20)
    f.tex(470, 405, r"\overline{B}", "middle", FIELD, 46)
    cx, cy, R, t = 300, 250, 130, math.radians(25)
    ax, ay = cx - R * math.cos(t), cy + R * math.sin(t)
    bx, by = cx + R * math.cos(t), cy - R * math.sin(t)
    f.line(ax, ay, bx, by, COPPER, 8)
    f.circle(cx, cy, 11, INK)
    into(f, ax, ay, 22); out(f, bx, by, 22)
    f.arrow(ax, ay + 26, ax, ay + 140, FORCE, 8, 26)
    f.arrow(bx, by - 26, bx, by - 140, FORCE, 8, 26)
    f.tex(ax + 24, ay + 110, r"\overline{F}", "start", FORCE, 46)
    f.tex(bx - 24, by - 110, r"\overline{F}", "end", FORCE, 46)
    rr = 150
    a0, a1 = math.radians(105), math.radians(148)
    f.path(f"M{n(cx + rr * math.cos(a0))},{n(cy - rr * math.sin(a0))} A{rr},{rr} 0 0 0 {n(cx + rr * math.cos(a1))},{n(cy - rr * math.sin(a1))}", stroke=INK, w=5)
    px, py = cx + rr * math.cos(a1), cy - rr * math.sin(a1)
    ux, uy = -math.sin(a1), -math.cos(a1)
    f.path(f"M{n(px + 22 * ux)},{n(py + 22 * uy)} L{n(px - 4 * ux - 13 * uy)},{n(py - 4 * uy + 13 * ux)} L{n(px - 4 * ux + 13 * uy)},{n(py - 4 * uy - 13 * ux)} Z", INK)
    return f.svg()


def commutator():
    f = Fig("k74-comm", 330, "Kommutaattori: akselin ympärillä kahteen osaan halkaistu rengas, jota kaksi hiiliharjaa koskettaa. Harjat on kytketty virtalähteen plus- ja miinusnapaan.", size=40)
    kx, ky, kr = 300, 165, 82
    for s, sw in ((-1, 0), (1, 1)):
        f.path(f"M{kx + 10 * s},{ky - kr} A{kr},{kr} 0 0 {sw} {kx + 10 * s},{ky + kr} V{ky + kr - 30} A{kr - 30},{kr - 30} 0 0 {1 - sw} {kx + 10 * s},{ky - kr + 30} Z", COPPER, INK, 3)
    f.circle(kx, ky, 16, INK)
    for s in (-1, 1):
        x = kx + s * (kr + 2) - (56 if s < 0 else 0)
        f.rect(x, ky - 30, 56, 60, IRON, INK, 3, 6)
        f.line(kx + s * (kr + 58), ky, kx + s * (kr + 100), ky, INK, 4)
    f.tex(kx - kr - 112, ky, "+", "end", INK, 52)
    f.tex(kx + kr + 112, ky, "-", "start", INK, 52)
    f.tex(kx, 30, r"\text{kommutaattori}", "middle", INK, 40, 300)
    f.tex(kx, 305, r"\text{hiiliharjat}", "middle", INK, 40, 260)
    f.line(kx - kr - 26, ky + 34, kx - 90, 288, MUTED, 2.5); f.line(kx + kr + 26, ky + 34, kx + 90, 288, MUTED, 2.5)
    return f.svg()


def speaker():
    f = Fig("k74-speaker", 430, "Kaiuttimen poikkileikkaus: keskinapa on N-napa ja etulevy S-napa, joten raossa kenttä osoittaa säteittäin ulospäin. Puhekelan virta on ylhäällä paperiin päin ja alhaalla paperista ulos, ja voima osoittaa kummassakin kohdassa kartiota kohti.", size=34)
    cy = 215
    f.rect(20, 40, 34, 350, IRON, INK, 3, 4)
    f.rect(54, 180, 226, 70, IRON, INK, 3, 4)
    f.rect(54, 40, 66, 66, METAL_EDGE, INK, 3, 4); f.rect(54, 324, 66, 66, METAL_EDGE, INK, 3, 4)
    f.rect(120, 40, 100, 66, SPOLE, INK, 3, 4); f.rect(120, 324, 100, 66, SPOLE, INK, 3, 4)
    f.tex(248, cy, r"\text{N}", "middle", WHITE, 40)
    f.tex(170, 73, r"\text{S}", "middle", INK, 40); f.tex(170, 357, r"\text{S}", "middle", INK, 40)
    f.rect(96, 164, 222, 7, SAND_DARK); f.rect(96, 259, 222, 7, SAND_DARK)
    into(f, 130, 143, 17); out(f, 130, 287, 17)
    f.tex(98, 143, "I", "end", CURRENT, 42); f.tex(98, 287, "I", "end", CURRENT, 42)
    f.arrow(215, 178, 215, 110, FIELD, 5, 18); f.arrow(215, 252, 215, 320, FIELD, 5, 18)
    f.tex(227, 112, r"\overline{B}", "start", FIELD, 40)
    f.path("M318,164 L474,48 L492,48 L336,167 Z", SAND_LIGHT, INK, 2.5)
    f.path("M318,266 L474,382 L492,382 L336,263 Z", SAND_LIGHT, INK, 2.5)
    f.path("M318,164 Q362,215 318,266", stroke=INK, w=3)
    f.arrow(146, 143, 340, 143, FORCE, 8, 26); f.arrow(146, 287, 340, 287, FORCE, 8, 26)
    f.tex(316, 106, r"\overline{F}", "start", FORCE, 42); f.tex(316, 324, r"\overline{F}", "start", FORCE, 42)
    f.tex(466, 22, r"\text{kartio}", "middle", INK, 34, 130)
    f.tex(20, 414, r"\text{rengasmagneetti}", "start", INK, 34, 300)
    return f.svg()


def coil():
    f = Fig("k74-coil", 500, "Kaiuttimen puhekela akselin suunnasta: keskellä N-napa, ympärillä S-napa, joten kenttä osoittaa säteittäin ulospäin. Kelan säde on r ja virta kiertää kelaa.", width=500, size=40)
    cx = cy = 250
    f.circle(cx, cy, 238, SPOLE, INK, 3)
    f.circle(cx, cy, 204, PAPER, INK, 3)  # the gap: the colour of the slide, no white disc
    f.circle(cx, cy, 92, NPOLE, INK, 3)
    f.tex(cx - 42, cy, r"\text{N}", "middle", INK, 44)
    f.tex(cx, cy + 221, r"\text{S}", "middle", INK, 28)
    for deg in range(0, 360, 45):
        a = math.radians(deg)
        f.arrow(cx + 100 * math.cos(a), cy - 100 * math.sin(a), cx + 184 * math.cos(a), cy - 184 * math.sin(a), FIELD, 4, 18)
    f.circle(cx, cy, 140, "none", COPPER, 11)
    a = math.radians(22)
    f.line(cx, cy, cx + 140 * math.cos(a), cy - 140 * math.sin(a), INK, 4)
    f.circle(cx, cy, 8, INK)
    f.tex(cx + 48, cy - 45, "r", "middle", INK, 46)
    f.tex(cx + 48, cy - 162, r"\overline{B}", "middle", FIELD, 40)
    # the current clockwise, seen from the cone's side (force towards the viewer)
    a0, a1 = math.radians(128), math.radians(100)
    r = 140
    f.path(f"M{n(cx + r * math.cos(a0))},{n(cy - r * math.sin(a0))} A{r},{r} 0 0 1 {n(cx + r * math.cos(a1))},{n(cy - r * math.sin(a1))}", stroke=CURRENT, w=11)
    px, py = cx + r * math.cos(a1), cy - r * math.sin(a1)
    ux, uy = math.sin(a1), math.cos(a1)
    f.path(f"M{n(px + 26 * ux)},{n(py + 26 * uy)} L{n(px - 4 * ux - 17 * uy)},{n(py - 4 * uy + 17 * ux)} L{n(px - 4 * ux + 17 * uy)},{n(py - 4 * uy - 17 * ux)} Z", CURRENT)
    f.tex(cx - 52, cy - 165, "I", "middle", CURRENT, 44)
    return f.svg()


FIGURES = {"title": title, "swing": swing, "hand": hand, "opt-left": opt_left, "opt-right": opt_right, "opt-up": opt_up,
           "opt-down": opt_down, "reverse": reverse, "angle": angle, "ex1": ex1, "ex1s": ex1s, "wires": wires, "loop": loop,
           "commutator": commutator, "speaker": speaker, "coil": coil}
