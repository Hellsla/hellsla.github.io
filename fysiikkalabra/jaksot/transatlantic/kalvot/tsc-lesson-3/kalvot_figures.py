"""Pictures of the slide deck of TSC Lesson 3 (work queue 120.2): the lesson page's four drawings, read as they are, and new
drawings of what the page says in words."""
import html, json, math, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-03.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
INK, NAVY, PINK, BLUE, GREEN, GREY, PAPER, ORANGE = "#1f2933", "#012169", "#FCA5C7", "#2f74b5", "#5c9a5c", "#a7a9ad", "#fffdf6", "#c96a3a"


def page(block):
    """A drawing of the lesson page with the page's own alternative text."""
    def draw():
        svg_ = (UNIT / "kuvat" / LESSON[block]["file"]).read_text(encoding="utf-8")
        svg_ = re.sub(r"<title>.*?</title>", "", svg_, flags=re.S).strip().replace(' role="presentation"', "")
        return re.sub(r"<svg([^>]*?)>", lambda m: f'<svg role="img" aria-label="{html.escape(LESSON[block]["alt"])}"{m[1]}>', svg_, count=1)
    return draw


def moved(block, *swaps):
    """The page's drawing with a label moved off a line."""
    def draw():
        svg_ = page(block)()
        for old, new in swaps:
            assert old in svg_, old
            svg_ = svg_.replace(old, new)
        return svg_
    return draw


def svg(w, h, label, *body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">{"".join(body)}</svg>'


def t(x, y, s, size=30, w=360, bold=False, colour=INK, attrs=""):
    """A centred line of text."""
    return (f'<foreignObject x="{x - w / 2}" y="{y - size}" width="{w}" height="{2 * size}" overflow="visible"{attrs}><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
            f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;font-weight:{700 if bold else 400};color:{colour};white-space:nowrap">{html.escape(s, quote=False)}</div></foreignObject>')


def line(x0, y0, x1, y1, colour=INK, width=4, extra=""):
    return f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{extra}/>'


def box(x, y, w, h, fill=PAPER, stroke=INK, r=14, width=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def circle(x, y, r, fill, stroke=INK, width=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def path(d, fill="none", stroke=INK, width=4):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def satellite(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + box(-22, -26, 44, 52, "#ffd43b", r=6)
            + box(-110, -16, 74, 32, BLUE, r=3) + box(36, -16, 74, 32, BLUE, r=3) + line(-36, 0, -22, 0) + line(22, 0, 36, 0)
            + path("M-14,26 Q0,52 14,26", PAPER) + "</g>")




def earth(x, y, r):
    return (circle(x, y, r, BLUE) + f'<g transform="translate({x},{y}) scale({r / 100})"><path d="M-55,-35 q35,-35 70,-8 q0,40 -40,38 q-30,28 -40,-6 Z M5,35 q40,-12 50,18 q-22,35 -48,14 Z" fill="{GREEN}"/></g>')


def arrow(x0, y0, x1, y1, colour, width=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0)
    p = lambda d, s: f"{x1 - d * math.cos(a) - s * math.sin(a):.1f},{y1 - d * math.sin(a) + s * math.cos(a):.1f}"
    return (f'<line x1="{x0}" y1="{y0}" x2="{p(head - 2, 0).split(",")[0]}" y2="{p(head - 2, 0).split(",")[1]}" stroke="{colour}" stroke-width="{width}"/>'
            f'<path d="M{x1},{y1} L{p(head, head * .55)} L{p(head, -head * .55)} Z" fill="{colour}"/>')


def orbit_ring(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{NAVY}" stroke-width="4" stroke-dasharray="14 10"/>'


def earthsat():
    return svg(900, 480, "The Earth with a satellite on a dashed orbit above it, looking down.", earth(450, 290, 170), orbit_ring(450, 290, 225),
               satellite(450, 65, 1.2), line(420, 100, 370, 165, INK, 3, ' stroke-dasharray="10 8"'), line(480, 100, 530, 165, INK, 3, ' stroke-dasharray="10 8"'), t(780, 450, "not to scale", 30, 220))


def falling():
    return svg(1300, 520, "Above the Earth, three paths start sideways from the same point. A slow one hits the ground soon, a faster one hits farther away, "
               "and a fast enough one goes all the way round: an orbit.",
               earth(650, 330, 150), f'<circle cx="650" cy="330" r="180" fill="none" stroke="{NAVY}" stroke-width="6"/>',
               path("M650,150 Q730,150 748,218", stroke=ORANGE, width=6), path("M650,150 Q840,150 812,358", stroke=GREEN, width=6),
               satellite(650, 122, 0.8), arrow(720, 110, 860, 110, BLUE), t(1000, 110, "moves sideways", 34, 340),
               t(1040, 240, "slow: hits the ground", 34, 420, colour=ORANGE), t(1050, 390, "faster: hits farther", 34, 400, colour="#2f6b2f"),
               t(230, 300, "fast enough:", 34, 320, True, NAVY), t(230, 350, "keeps missing: orbit", 34, 420, True, NAVY),
               t(150, 490, "not to scale", 30, 220))


def twoorbits():
    return svg(900, 460, "The Earth with a low orbit and a much higher orbit, a satellite on each. Not to scale.",
               earth(450, 230, 64), orbit_ring(450, 230, 142), orbit_ring(450, 230, 215), satellite(308, 230, 0.55), satellite(665, 230, 0.55),
               t(150, 230, "400 km", 40, 220, True, NAVY), line(215, 230, 246, 230, NAVY, 3), t(790, 110, "much higher", 40, 280, True, NAVY),
               t(790, 160, "?", 56, 80, True, NAVY), t(120, 430, "not to scale", 30, 220))


def station_icon():
    return svg(600, 430, "A space station on an orbit 400 kilometres above the Earth.", path("M20,430 Q300,230 580,430 Z", BLUE),
               station(300, 100, 1.7), line(300, 190, 300, 325, NAVY, 4, ' stroke-dasharray="10 8"'), t(390, 260, "400 km", 40, 160, True, NAVY))


def results():
    rows = (("400 km", 7.67, "1.54 h"), ("1000 km", 7.35, "1.75 h"), ("2000 km", 6.90, "2.12 h"), ("20 200 km", 3.87, "12.0 h"), ("35 786 km", 3.07, "23.9 h"))
    out = [t(125, 30, "height", 34, 220, True, NAVY), t(640, 30, "speed (km/s)", 34, 340, True, NAVY), t(1340, 30, "period", 34, 240, True, NAVY)]
    for i, (h, v, period) in enumerate(rows):
        y = 100 + i * 80
        w = v * 110
        out += [t(125, y, h, 38, 240), line(260, y - 30, 260, y + 30)]
        shown = f'<rect x="262" y="{y - 24}" width="{w:.0f}" height="48" rx="6" fill="{BLUE}"/>' + t(262 + w + 75, y, f"{v:.2f}", 38, 140) + t(1340, y, period, 38, 220)
        out.append(shown if i == 0 else f'<g class="kv-gone">{t(360, y, "?", 44, 80, True, NAVY)}{t(1340, y, "?", 44, 80, True, NAVY)}</g><g class="f" data-f="v">{shown}</g>')
    return svg(1480, 480, "Orbit heights 400, 1000, 2000, 20 200 and 35 786 kilometres with a bar for the speed and the period. The first row is given: "
               "7.67 kilometres per second, 1.54 hours. The other results are shown later.", *out)


def station(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + line(-130, 0, 130, 0, INK, 8) + box(-22, -44, 44, 88, "#d6dbe0", r=16)
            + "".join(box(cx, cy, 34, 62, "#8a6d4b", r=3) for cx in (-128, -84, 50, 94) for cy in (-74, 12)) + "</g>")


def jobs():
    """The page's Figure 1 again with larger labels: three orbits to scale (Earth's radius 6371 km = 44 px)."""
    k = 44 / 6371
    cx, cy = 650, 310
    low, mid, geo = ((6371 + h) * k for h in (400, 20200, 35786))
    out = [circle(cx, cy, mid, "none", ORANGE, 5), circle(cx, cy, geo, "none", NAVY, 5), earth(cx, cy, 44), circle(cx, cy, low, "none", GREEN, 5),
           satellite(cx, cy - low, 0.3), satellite(cx - mid, cy, 0.55), satellite(cx + geo, cy, 0.55)]
    for x, y, name, h, x1, y1 in ((150, 90, "Low orbit", "400 km", cx - 34, cy - 34), (150, 420, "Medium orbit", "20 200 km", cx - mid * .87, cy + mid * .5),
                                  (1160, 180, "Geostationary", "35 786 km", cx + geo, cy - 20)):
        out += [t(x, y, name, 44, 320, True, NAVY), t(x, y + 58, h, 44, 320), line(x + (135 if x < cx else -155), y + 25, x1, y1, INK, 3)]
    return svg(1320, 620, LESSON["fig-orbits"]["alt"], *out)


def parts():
    names = ("power", "communication", "instruments", "computer", "temperature")
    out = []
    for i, n in enumerate(names):
        x = 15 + i * 300
        out += [box(x, 20, 280, 350), t(x + 140, 325, n, 32, 270, True, NAVY)]
    out += [box(60, 90, 190, 120, BLUE, r=4), "".join(line(60 + k * 47, 90, 60 + k * 47, 210, "#ffffff", 3) for k in range(1, 4)), line(60, 150, 250, 150, "#ffffff", 3),
            box(120, 230, 70, 40, "#ffd43b", r=4)]
    out += ['<g transform="translate(-40,0)">', path("M400,110 Q455,230 560,210 Z", PAPER), line(470, 175, 530, 105), circle(535, 100, 9, INK), path("M555,70 q30,30 0,60 M580,52 q48,48 0,96", stroke=BLUE), line(460, 215, 460, 270), line(420, 270, 500, 270), "</g>"]
    out += [box(675, 120, 160, 110, "#d6dbe0"), circle(755, 175, 40, "#1f2933"), circle(755, 175, 18, "#74b9e8"), box(700, 95, 50, 28, "#d6dbe0", r=6)]
    out += [box(995, 100, 140, 140, "#d8efd3"), box(1030, 135, 70, 70, PAPER, r=6), "".join(line(1010 + k * 36, 80, 1010 + k * 36, 100) + line(1010 + k * 36, 240, 1010 + k * 36, 260) for k in range(4))]
    out += [box(1340, 70, 40, 180, "#ffffff", r=20), circle(1360, 252, 34, "#e03131"), line(1360, 140, 1360, 245, "#e03131", 14)]
    return svg(1515, 390, "Five systems of a satellite: power with a solar panel and a battery, communication with an antenna, instruments, a computer, and temperature control.", *out)


def asks():
    names = (("What does the image", "really show?"), ("How sure", "can I be?"), ("Who needs", "this information?"))
    out = []
    for i, (a, b) in enumerate(names):
        x = 20 + i * 480
        out += [box(x, 20, 440, 360), t(x + 220, 290, a, 36, 430, True, NAVY), t(x + 220, 340, b, 36, 430, True, NAVY)]
    out += [box(140, 60, 200, 170, PAPER, r=6), "".join(box(150 + c * 46, 70 + r * 38, 46, 38, BLUE if (c + r) % 3 == 0 or (c in (1, 2) and r in (1, 2)) else "#d6b08a", r=0, width=2) for c in range(4) for r in range(4))]
    out += [circle(700, 130, 70, "#cfe3f5"), line(750, 182, 800, 232, INK, 18), t(700, 132, "?", 70, 80, True, NAVY)]
    out += [box(1110, 70, 140, 170, PAPER, r=8), box(1150, 55, 60, 28, GREY, r=6), "".join(line(1130, y, 1230, y, GREY, 6) for y in (120, 150, 180, 210))]
    return svg(1460, 400, "Three questions to ask of any satellite image: what does it really show, how sure can I be, who needs this information?", *out)


def mission():
    steps = (("problem", "and user"), ("one measured", "quantity"), ("orbit with", "numbers"), ("one", "limit"))
    out = []
    for i, (a, b) in enumerate(steps):
        x = 10 + i * 380
        out += [box(x, 20, 330, 350), t(x + 165, 280, a, 38, 320, True, NAVY), t(x + 165, 330, b, 38, 320, True, NAVY)]
        if i < 3: out.append(arrow(x + 332, 195, x + 378, 195, NAVY, 6, 20))
    out += [circle(175, 140, 80, PAPER, NAVY, 6), circle(175, 140, 48, PINK, NAVY, 6), circle(175, 140, 16, NAVY, NAVY), line(175, 140, 245, 70, width=8)]
    out += [box(455, 80, 180, 130, PAPER, r=6), "".join(box(470 + c * 40, 95 + r * 34, 30, 26, GREEN if (c + r) % 2 == 0 else "#d8efd3", r=2, width=2) for c in range(4) for r in range(3))]
    out += [earth(935, 145, 45), orbit_ring(935, 145, 90), satellite(935, 55, 0.5)]
    out += [path("M1224,190 q10,-55 74,-35 q30,-48 74,-8 q60,-6 52,44 l-180,0 q-34,0 -20,-1 Z", "#d6dbe0")]
    return svg(1500, 390, "A mission plan in four parts: the problem and who needs the answer, one measured quantity, the orbit with numbers, and one limit.", *out)


FIGURES = {"orbits": page("fig-orbits"), "circular": moved("fig-circular", ('x="219.24355652982143" y="28.717967697244916"', 'x="280" y="20"')), "sensors": moved("fig-sensors", ('x="250" y="196"', 'x="186" y="240"')), "lake": page("fig-lake"),
           "earthsat": earthsat, "falling": falling, "twoorbits": twoorbits, "station": station_icon, "results": results, "parts": parts,
           "asks": asks, "mission": mission, "jobs": jobs}
