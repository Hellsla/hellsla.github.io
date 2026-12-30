"""Pictures of the slide deck of fy14-tokamak-stellarator (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14ts_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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

FIELD, PLASMA = "#2b8a3e", "#e64980"


def torus(f, cx, cy, rx, ry, tube=66):
    ring(f, cx, cy, rx, ry, "#fcc2d7", tube)


def ringfield():
    f = Fig("fy14ts-kv-rf", 420, "A ring of plasma with a toroidal field line that runs the long way round it. Can this field alone hold the plasma away from the walls?", width=900)
    torus(f, 450, 210, 300, 130, 90)
    ring(f, 450, 210, 300, 130, FIELD, 8, 'stroke-dasharray="26 14"')
    arrow(f, 430, 340, 500, 340, FIELD, 8, 30)
    tex(f, 450, 210, "?", 90, w=100, h=110)
    word(f, 450, 395, "toroidal field: the long way round", 36, FIELD, w=800)
    return f.svg()


def helix():
    f = Fig("fy14ts-kv-hx", 640, "A ring of plasma with a smooth helical field line that winds around it like the stripes on a candy cane. The parts behind the ring are dashed.", width=900)
    cx, cy, R, r, turns = 450, 295, 290, 55, 4
    sa, ca = math.sin(math.radians(52)), math.cos(math.radians(52))
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{R}" ry="{R * sa:.1f}" fill="none" stroke="#fcc2d7" stroke-width="{2 * r * .82:.0f}"/>')
    runs, last = [], None
    for i in range(2401):
        u = 2 * math.pi * i / 2400
        v = turns * u + 1.2
        x = cx + (R + r * math.cos(v)) * math.cos(u)
        y = cy + (R + r * math.cos(v)) * math.sin(u) * sa - r * math.sin(v) * ca
        front = math.cos(v) * math.sin(u) * ca + math.sin(v) * sa > 0
        if front != last:
            runs.append((front, runs[-1][1][-1:] if runs else []))
            last = front
        runs[-1][1].append(f"{x:.1f},{y:.1f}")
    for front, pts in sorted(runs, key=lambda t: t[0]):
        style = 'stroke-width="5"' if front else 'stroke-width="3" stroke-dasharray="7 7" stroke-opacity="0.55"'
        f.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{FIELD}" stroke-linejoin="round" {style}/>')
    word(f, 450, 605, "helical field line", 40, FIELD, w=600)
    return f.svg()
def toroidal_part(keep, label):
    """The page's top view with only some of its field values, so that the picture does not give the answer away."""
    def draw():
        s = own("toroidal")()
        def pick(m):
            return m.group(0) if "B = " not in m.group(0) or any(f"B = {k}" in m.group(0) for k in keep) else ""
        s, count = re.subn(r"<foreignObject\b.*?</foreignObject>", pick, s, flags=re.S)
        assert count >= 6
        return re.sub(r'aria-label="[^"]*"', f'aria-label="{label}"', s, count=1)
    return draw
def transformer():
    f = Fig("fy14ts-kv-tr", 430, "The central solenoid in the middle of the ring is the primary coil of a transformer; the plasma ring is its one-turn secondary, in which a current is induced.", width=900)
    ring(f, 450, 220, 290, 130, "#fcc2d7", 60)
    for k in range(8):
        ring(f, 450, 90 + k * 36, 70, 20, "#e8590c", 9)
    arrow(f, 600, 345, 500, 352, PLASMA, 12, 36)
    tex(f, 450, 45, r"\text{central solenoid}", 40, "#e8590c", w=500)
    tex(f, 640, 300, r"I_\text{p}", 52, PLASMA, w=120)
    word(f, 450, 405, "plasma: one-turn secondary", 36, w=600)
    return f.svg()


def drive():
    f = Fig("fy14ts-kv-dr", 420, "Three ways to drive the plasma current without induction: neutral beams, radio-frequency waves and the bootstrap current from the pressure gradient.", width=1000)
    ring(f, 500, 210, 220, 110, "#fcc2d7", 74)
    arrow(f, 90, 90, 300, 170, BLUE, 12, 34)
    pts = " ".join(f"{910 - i * 6},{80 + i * 2.4 + 16 * math.sin(i * .7):.1f}" for i in range(36))
    f.add(f'<polyline points="{pts}" fill="none" stroke="{VIOLET}" stroke-width="7"/>')
    arrow(f, 700, 164, 660, 180, VIOLET, 8, 28)
    arrow(f, 430, 322, 590, 318, PLASMA, 12, 34)
    word(f, 150, 45, "neutral beams", 40, BLUE, w=340)
    word(f, 850, 45, "radio-frequency waves", 40, VIOLET, w=440)
    word(f, 500, 395, "bootstrap current", 40, PLASMA, w=440)
    return f.svg()


def durations():
    f = Fig("fy14ts-kv-du", 470, "Bar chart of long plasmas, seconds: Tore Supra 2003 about 390, EAST 2021 1056, Wendelstein 7-X 2023 about 480, EAST 2025 1066, WEST 2025 1337.", width=1100)
    for k, (name, t, label, col) in enumerate((("2003 Tore Supra", 390, "390", BLUE), ("2021 EAST", 1056, "1056", BLUE), ("2023 W7-X", 480, "480", "#f08c00"),
                                               ("2025 EAST", 1066, "1066", BLUE), ("2025 WEST", 1337, "1337", BLUE))):
        y = 20 + k * 84
        word(f, 160, y + 32, name, 40, w=320)
        f.rect(330, y, t * .5, 62, col)
        tex(f, 330 + t * .5 + 70, y + 32, label + r"\,\text{s}", 40, w=170)
    word(f, 550, 450, "blue: tokamak, orange: stellarator", 36, MUTED, w=800)
    return f.svg()


def statement():
    f = Fig("fy14ts-kv-st", 300, "A student's statement on a card: the toroidal field coils make field lines that close on themselves, so the plasma is confined; the plasma current is only needed for heating.", width=1100)
    f.rect(40, 20, 1020, 260, WHITE, MUTED, 5, 16)
    for k, s in enumerate(("The toroidal field coils make field lines that close", "on themselves, so the plasma is confined. The plasma", "current is only needed to heat the plasma.")):
        word(f, 550, 90 + k * 68, s, 40, w=1000)
    return f.svg()


FIGURES = {"hero": hero, "toroidal": own("toroidal"),
           "toroidal-r": toroidal_part((), "Top view of a tokamak drawn to scale with ITER's dimensions: eighteen toroidal field coils and the plasma between 4.2 m and 8.2 m from the central axis, with the radii marked."),
           "toroidal-ref": toroidal_part(("5.3",), "Top view of a tokamak with ITER's dimensions. At the centre line of the plasma, R = 6.2 m, the field is 5.3 T; the radii 4.2 m and 8.2 m are marked."), "ring": ringfield, "helix": helix, "transformer": transformer, "drive": drive,
           "durations": durations, "statement": statement,
           "w7x": photo("wendelstein-7x-2", "Photograph of a large twisted superconducting magnet coil.", 1490, 1600),
           "west": photo("west", "Photograph of the inside of the WEST tokamak, lined with metal tiles.", 1600, 1199)}
