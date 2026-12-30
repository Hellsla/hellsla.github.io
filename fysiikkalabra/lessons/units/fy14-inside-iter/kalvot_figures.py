"""Pictures of the slide deck of fy14-inside-iter (work queue 120.2): new drawings beside the page's own figures. Facts and
numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14ii_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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

PLASMA, PLASMA_L, COIL, STEEL = "#e64980", "#fcc2d7", "#e8590c", "#adb5bd"


def cross(labels):
    """A schematic cross-section of ITER: central solenoid, D-shaped vessel, blanket, divertor, coils and cryostat."""
    f = Fig("fy14ii-kv-cx" + ("l" if labels else ""), 600, "Schematic cross-section of ITER: the central solenoid in the middle, on each side a D-shaped vacuum vessel lined with blanket modules around the pink plasma, divertor targets at the bottom, D-shaped toroidal field coils outside it, small ring-shaped poloidal field coils around them, and the cryostat around everything.", width=1200)
    f.rect(120, 30, 660, 530, "none", INK, 5, 60)
    for y in range(100, 480, 64):
        f.rect(420, y, 60, 54, COIL, INK, 3, 6)
    for side in (1, -1):
        cx = 450 + side * 185
        d = page.d_shape
        f.path(d(cx, 295, 120, 1.7, 0.35, side=side), "none", COIL, 22)
        f.path(d(cx, 295, 98, 1.7, 0.35, side=side), "none", STEEL, 14)
        f.path(d(cx, 295, 82, 1.68, 0.35, side=side), "none", "#5c677d", 10)
        f.path(d(cx, 280, 56, 1.55, 0.33, side=side), PLASMA_L, PLASMA, 5)
        for x in (cx - 28, cx + 28):
            f.rect(x - 18, 396, 36, 18, "#343a40", INK, 2, 3)
        for x, y in ((cx + side * 148, 160), (cx + side * 148, 430), (cx + side * 70, 55)):
            f.rect(x - 17, y - 17, 34, 34, "#f08c00", INK, 3, 5)
    if labels:
        for x0, y0, y1, s in ((450, 130, 60, "central solenoid"), (783, 160, 135, "poloidal field coil"), (740, 215, 205, "toroidal field coil"),
                              (715, 295, 275, "vacuum vessel"), (700, 330, 345, "blanket"), (663, 405, 415, "divertor"), (770, 520, 495, "cryostat")):
            f.line(x0, y0, 850, y1, MUTED, 2)
            word(f, 1030, y1, s, 46, w=360)
    svg = f.svg()
    return svg if labels else re.sub(r'viewBox="[^"]*"', 'viewBox="100 10 700 570"', svg, count=1)


def leak():
    f = Fig("fy14ii-kv-lk", 470, "A plasma loses heat by conduction, turbulence and radiation; external heating and the helium nuclei from fusion replace it.", width=1000)
    f.circle(500, 210, 130, PLASMA_L, PLASMA, 8)
    for x1, y1, x2, y2 in ((590, 115, 720, 40), (630, 210, 790, 210), (590, 300, 720, 380)):
        arrow(f, x1, y1, x2, y2, SUN, 12, 34)
    arrow(f, 130, 210, 360, 210, RED, 14, 38)
    word(f, 500, 210, "plasma", 40, w=240)
    word(f, 875, 30, "conduction", 36, w=260); word(f, 885, 165, "turbulence", 36, w=240); word(f, 875, 392, "radiation", 36, w=260)
    word(f, 170, 150, "heating", 38, RED, w=240)
    word(f, 500, 440, "helium nuclei heat it from inside", 36, VIOLET, w=700)
    for x, y in ((470, 150), (560, 250), (440, 270)):
        f.circle(x, y, 16, VIOLET, WHITE, 3)
    return f.svg()


def loop():
    f = Fig("fy14ii-kv-lp", 480, "The tritium fuel cycle: the fuel goes into the plasma, about one per cent fuses, cryopumps remove the rest, the tritium plant separates the isotopes and sends deuterium and tritium back.", width=1200)
    boxes = ((150, "plasma"), (600, "cryopumps"), (1050, "tritium plant"))
    for x, s in boxes:
        f.rect(x - 130, 90, 260, 110, WHITE, INK, 5, 16); word(f, x, 145, s, 40, w=260)
    arrow(f, 285, 145, 465, 145, INK, 9, 28); arrow(f, 735, 145, 915, 145, INK, 9, 28)
    f.path("M1050,205 C1050,370 150,370 150,218", "none", GREEN, 9)
    arrow(f, 150, 240, 150, 208, GREEN, 9, 28)
    word(f, 600, 355, "deuterium and tritium back", 38, GREEN, w=600)
    tex(f, 600, 445, r"{}^{6}_{3}\text{Li} + \text{n} \to {}^{4}_{2}\text{He} + {}^{3}_{1}\text{H} + 4.8\,\text{MeV}", 44, w=1100, h=70)
    word(f, 375, 90, "exhaust", 34, MUTED, w=200)
    word(f, 210, 45, "about 1 per cent fuses", 34, PLASMA, w=420)
    return f.svg()


def plant():
    f = Fig("fy14ii-kv-pl", 640, "Power flow of a future plant: electricity goes to the heating systems, which are 40 per cent efficient and give 100 megawatts to the plasma; the plasma has Q = 20; turbines turn one third of the fusion heat into electricity.", width=760)
    for y, a, b in ((20, "heating systems", r"40\,\% \text{ efficient}"), (270, "plasma", "Q = 20"), (520, "turbines", r"\text{one third to electricity}")):
        f.rect(130, y, 500, 100, "none", INK, 5, 16); word(f, 380, y + 32, a, 40, w=480); tex(f, 380, y + 74, b, 36, w=480)
    arrow(f, 380, 120, 380, 262, RED, 12, 34); tex(f, 530, 195, r"100\,\text{MW}", 40, RED, w=240)
    arrow(f, 380, 370, 380, 512, SUN, 12, 34); word(f, 540, 445, "fusion heat", 40, w=260)
    return f.svg()


FIGURES = {"hero": hero, "cross": lambda: cross(True), "parts": lambda: cross(False), "power": lambda: own("power")().replace(r"\text{n: }", r"\text{n}{:}\ "), "leak": leak, "loop": loop, "plant": plant,
           "coil": photo("iter-magnet-coil", "Photograph of a very large ring-shaped magnet coil in a factory hall.", 1600, 1067),
           "vessel": photo("iter-vacuum-vessel-hellsten", "Photograph of a vacuum-vessel sector in the ITER assembly hall.", 1200, 1600)}
