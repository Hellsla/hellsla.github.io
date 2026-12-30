"""Pictures of the slide deck of TSC Lesson 9 (work queue 120.2): the lesson page's drawings, read as they are, and new
drawings of what the page says in words. No people are drawn."""
import html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-09.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
INK, NAVY, PINK, BLUE, GREEN, GREY, PAPER, ORANGE = "#1f2933", "#012169", "#FCA5C7", "#2f74b5", "#5c9a5c", "#a7a9ad", "#fffdf6", "#c96a3a"


def page(block):
    """A drawing of the lesson page with the page's own alternative text."""
    def draw():
        svg_ = (UNIT / "kuvat" / LESSON[block]["file"]).read_text(encoding="utf-8")
        svg_ = re.sub(r"<title>.*?</title>", "", svg_, flags=re.S).strip().replace(' role="presentation"', "")
        return re.sub(r"<svg([^>]*?)>", lambda m: f'<svg role="img" aria-label="{html.escape(LESSON[block]["alt"])}"{m[1]}>', svg_, count=1)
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




def cards(names, w=440, h=360, gap=40, label_y=None, size=38):
    """Framed panels side by side with a name of one or two lines under each."""
    out = []
    for i, lines in enumerate(names):
        x = 20 + i * (w + gap)
        out.append(box(x, 20, w, h))
        for k, s in enumerate(lines):
            out.append(t(x + w / 2, h - 30 - (len(lines) - 1 - k) * (size + 10), s, size, w - 10, True, NAVY))
    return out


def board(x, y, w=300, h=200):
    pins = "".join(box(x + 30 + 30 * k, y - 16, 16, 20, "#ffd43b", r=3, width=2) for k in range(int((w - 60) / 30)))
    return box(x, y, w, h, "#d8efd3", r=14) + pins + box(x + w / 2 - 50, y + h / 2 - 40, 100, 80, "#3b4652", r=6) + box(x - 20, y + h / 2 - 25, 45, 50, GREY, r=4)


def logbook():
    return svg(600, 520, "An open notebook with a small block diagram and a few lines of writing.", box(40, 30, 520, 460, "#f3e9c6", NAVY, 20, 8), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), "".join(box(x, 100, 90, 60, c, r=8) for x, c in ((150, "#cfe3f5"), (300, "#fff3bf"), (450, PINK))),
               path("M242,130 h55 M392,130 h55", width=6), "".join(line(160, y, 520, y, GREY, 8) for y in (230, 290, 350, 410)))


def spread():
    X = lambda v: 60 + (v - 21.0) * 340
    out = [line(30, 270, 620, 270, INK, 7)]
    seen = {}
    for v in (21.0, 21.5, 21.5, 22.0, 22.5):
        seen[v] = seen.get(v, 0) + 1
        out.append(circle(X(v), 270 - 62 * seen[v], 28, PINK, NAVY, 6))
    out += [line(X(21.7), 70, X(21.7), 270, NAVY, 6, ' stroke-dasharray="14 10"'), t(X(21.7), 40, "mean", 48, 200, True, NAVY),
            path(f"M{X(21.0)},305 v25 H{X(22.5)} v-25", stroke="#7a5200", width=8), t(X(21.75), 385, "range", 48, 240, True, "#7a5200")]
    return svg(650, 430, "Five readings as dots, the mean as a dashed line and the range as a bracket from the smallest to the largest.", *out)


def think():
    return svg(700, 360, "A prototype with a thought bubble holding a question mark.", board(60, 170, 260, 160), circle(540, 120, 100, "#cfe3f5", NAVY, 6), t(540, 120, "?", 120, 140, True, NAVY), circle(400, 190, 22, "#cfe3f5", NAVY, 5), circle(360, 230, 12, "#cfe3f5", NAVY, 4))


def swap():
    return svg(900, 300, "A page of documentation passed from one team member to the partner.", box(60, 40, 220, 220, "#f3e9c6"), "".join(line(90, y, 250, y, GREY, 9) for y in (90, 130, 170, 210)),
               path("M330,150 h230 m-40,-30 l42,30 l-42,30", stroke=NAVY, width=10), box(620, 40, 220, 220, "#cfe3f5"), t(730, 150, "?", 130, 140, True, NAVY))


def stopwatch():
    return svg(500, 500, "A stopwatch.", box(215, 20, 70, 60, GREY, r=8), circle(250, 280, 200, PAPER, NAVY, 12), "".join(line(250, 100, 250, 125, INK, 8) for _ in (0,)),
               line(250, 280, 340, 170, "#c92a2a", 12), circle(250, 280, 18, INK), t(250, 370, "t = ? s", 60, 300, True, NAVY))



def title_fig():
    return svg(900, 420, "Six readings as dots that fall along a smooth curve on two axes.", line(80, 360, 860, 360, INK, 8), line(80, 360, 80, 40, INK, 8), path("M130,90 C300,250 520,300 800,320", stroke=BLUE, width=9),
               "".join(circle(x, y, 22, PINK, NAVY, 6) for x, y in ((130, 90), (260, 205), (390, 262), (520, 288), (660, 310), (800, 320))))


def cooling():
    data = (50.0, 46.0, 43.0, 40.0, 37.0, 34.5)
    X, Y = (lambda m: 130 + m * 100), (lambda v: 420 - (v - 30) * 14)
    out = [line(130, 420, 1180, 420, INK, 6), line(130, 420, 130, 50, INK, 6)]
    for m in (0, 2, 4, 6, 8, 10):
        out += [line(X(m), 420, X(m), 434, INK, 5), t(X(m), 465, str(m), 34, 90)]
    for v in (30, 35, 40, 45, 50, 55):
        out += [line(116, Y(v), 130, Y(v), INK, 5), t(70, Y(v), str(v), 34, 90)]
    pts = [(X(2 * i), Y(v)) for i, v in enumerate(data)]
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(len(pts) - 1):
        a, b, c, e = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        d += f" C{b[0] + (c[0] - a[0]) / 6:.1f},{b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f},{c[1] - (e[1] - b[1]) / 6:.1f} {c[0]},{c[1]}"
    out.append(path(d, stroke=BLUE, width=6))
    out += [circle(X(2 * i), Y(v), 14, PINK, NAVY, 4) for i, v in enumerate(data)]
    out += [t(650, 515, "time (min)", 36, 300, True), t(200, 25, "temperature (°C)", 36, 340, True)]
    return svg(1220, 545, "Temperature of a cooling cup from 50.0 degrees Celsius at 0 minutes to 34.5 degrees at 10 minutes, six readings.", *out)


def table():
    out = [box(20, 20, 640, 420, PAPER, NAVY, 14, 6), line(20, 100, 660, 100, NAVY, 5), line(150, 20, 150, 440, GREY, 3), line(405, 20, 405, 440, GREY, 3),
           t(85, 60, "try", 36, 120, True, NAVY), t(278, 60, "foil (K)", 36, 250, True, NAVY), t(532, 60, "wool (K)", 36, 250, True, NAVY)]
    for i, (a, b) in enumerate((("9.5", "7.0"), ("10.0", "7.5"), ("9.0", "6.5"), ("10.5", "8.0"), ("9.5", "7.0"))):
        y = 140 + i * 66
        out += [t(85, y, str(i + 1), 36, 100), t(278, y, a, 36, 200), t(532, y, b, 36, 200)]
    return svg(680, 460, "Table of the drop in temperature of two cups, five tries each: foil 9.5, 10.0, 9.0, 10.5 and 9.5 kelvins; wool 7.0, 7.5, 6.5, 8.0 and 7.0 kelvins.", *out)


def intervals():
    X = lambda v: 150 + (v - 6) * 200
    out = [line(X(6), 270, X(11), 270, INK, 7)]
    for v in range(6, 12):
        out += [line(X(v), 256, X(v), 284, INK, 5), t(X(v), 320, str(v), 40, 90)]
    for y, name, lo, hi, col in ((90, "foil", 8.9, 10.5, BLUE), (180, "wool", 6.4, 8.0, ORANGE)):
        out += [path(f"M{X(lo)},{y - 24} v48 M{X(lo)},{y} H{X(hi)} M{X(hi)},{y - 24} v48", stroke=col, width=10), t(70, y, name, 44, 130, True, NAVY)]
    out.append(t(X(11) + 60, 320, "K", 40, 60))
    return svg(1240, 360, "Two intervals on a kelvin scale: wool from 6.4 to 8.0 and foil from 8.9 to 10.5 kelvins, with a gap between them.", *out)


def groups():
    Y = lambda v: 420 - (v - 6) * 70
    out = [line(130, 40, 130, 420, INK, 5), line(130, 420, 960, 420, INK, 5), t(330, 30, "temperature drop (K)", 34, 420)]
    for v in range(6, 12):
        out += [line(118, Y(v), 130, Y(v), INK, 4), t(70, Y(v), str(v), 34, 80)]
    for x, name, mean, vals, col in ((300, "foil cup", "9.7", (9.5, 10.0, 9.0, 10.5, 9.5), PINK), (620, "wool cup", "7.2", (7.0, 7.5, 6.5, 8.0, 7.0), BLUE)):
        seen = []
        for v in vals:
            out.append(circle(x + (26 if v in seen else 0), Y(v), 14, col, NAVY, 4))
            seen.append(v)
        lo, hi = min(vals), max(vals)
        out += [line(x - 60, Y(float(mean)), x + 80, Y(float(mean)), NAVY, 4, ' stroke-dasharray="14 10"'),
                path(f"M{x + 92},{Y(hi)} h16 V{Y(lo)} h-16", stroke=NAVY, width=4), t(x, 462, name, 34, 240), t(x, 506, "mean " + mean + " K", 34, 280)]
    out += [line(410, Y(9), 850, Y(9), GREY, 3, ' stroke-dasharray="4 8"'), line(728, Y(8), 850, Y(8), GREY, 3, ' stroke-dasharray="4 8"'),
            path(f"M836,{Y(9)} h28 M850,{Y(9)} V{Y(8)} M836,{Y(8)} h28", stroke=NAVY, width=4), t(940, (Y(9) + Y(8)) / 2, "gap 1.0 K", 34, 170),
            t(530, 558, "dashed line: mean · bracket: range", 34, 800)]
    return svg(1040, 590, "A dot plot of temperature drop in kelvin from 6 to 11. Five foil cup readings lie between 9.0 and 10.5 with mean 9.7, five wool cup readings between 6.5 and 8.0 with mean 7.2, and there is a gap of 1.0 kelvins between them.", *out)


def errors():
    out = []
    for x, name, dots in ((20, "random", ((-60, -40), (50, -55), (-30, 45), (65, 35), (22, -20))), (620, "systematic", ((60, -60), (85, -45), (70, -30), (95, -68), (78, -52)))):
        out += [box(x, 20, 560, 380, PAPER), circle(x + 280, 200, 140, "none", GREY), circle(x + 280, 200, 70, "none", GREY), circle(x + 280, 200, 10, INK),
                "".join(circle(x + 280 + a, 200 + b, 14, PINK, NAVY, 4) for a, b in dots), t(x + 280, 375, name, 40, 400, True, NAVY)]
    return svg(1200, 420, "Two targets: random error scatters the dots around the centre, systematic error moves all dots away from the centre in the same direction.", *out)


def expect():
    X = lambda v: 140 + v
    out = [line(140, 40, 140, 340, INK, 7), line(140, 340, 660, 340, INK, 7)]
    for x, lo, hi, col in ((X(130), 90, 210, BLUE), (X(300), 160, 280, ORANGE)):
        out.append(path(f"M{x - 30},{lo} h60 M{x},{lo} V{hi} M{x - 30},{hi} h60", stroke=col, width=10))
    out.append(t(X(440), 130, "?", 110, 140, True, NAVY))
    return svg(720, 360, "An empty graph with two ranges and a question mark.", *out)


def offset():
    out = []
    for i, (name, a) in enumerate((("start", "true + 1.5 K"), ("end", "true + 1.5 K"))):
        x = 40 + i * 520
        out += [box(x, 40, 90, 260, PAPER, INK, 40), circle(x + 45, 320, 60, PINK), line(x + 45, 300, x + 45, 110 + i * 100, "#c92a2a", 30), t(x + 250, 130, name, 46, 200, True, NAVY), t(x + 260, 200, a, 38, 300)]
    return svg(1060, 400, "Two thermometers, at the start and at the end, each showing the true value plus 1.5 kelvins.", *out)


def claimfig():
    return svg(900, 260, "The word suggests marked with a tick and the word proves crossed out.", box(40, 60, 380, 140, "#d8efd3"), t(230, 130, "suggests", 70, 370, True, NAVY), path("M370,40 l25,25 l50,-55", stroke=GREEN, width=14),
               box(500, 60, 340, 140, "#fff3bf"), t(670, 130, "proves", 70, 330, True, NAVY), line(520, 70, 820, 190, "#c92a2a", 12))


def para():
    return svg(600, 520, "A page with a small graph above lines of writing.", box(40, 20, 520, 480, "#f3e9c6", NAVY, 20, 8), path("M100,70 v150 h220", stroke=INK, width=6), path("M110,100 C160,180 230,200 310,205", stroke=BLUE, width=7),
               "".join(line(100, y, 500, y, GREY, 9) for y in (270, 315, 360, 405, 450)))


FIGURES = {"title": title_fig, "cooling": cooling, "table": table, "groups": groups, "spread": spread, "intervals": intervals, "errors": errors, "offset": offset, "expect": expect, "claim": claimfig, "paragraph": para, "swap": swap, "stopwatch": stopwatch, "logbook": logbook}
