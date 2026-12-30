"""Pictures of the slide deck of TSC Lesson 8 (work queue 120.2): the lesson page's drawings, read as they are, and new
drawings of what the page says in words. No people are drawn."""
import html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-08.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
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


def safety():
    return svg(700, 560, "A USB plug and a battery, at most 5 volts, and a crossed-out wall socket.",
               box(60, 60, 140, 90, GREY, r=8), box(200, 80, 80, 50, PAPER, r=4), path("M60,105 C20,105 20,180 90,200", stroke=INK, width=8),
               box(400, 70, 230, 100, "#cfe3f5", r=12), box(630, 100, 24, 40, GREY, r=4), t(515, 120, "batteries", 40, 220, True, NAVY),
               t(350, 250, "at most 5 V", 60, 500, True, NAVY), box(240, 310, 220, 220, PAPER, r=24), circle(305, 420, 18, INK), circle(395, 420, 18, INK),
               line(200, 300, 500, 540, "#c92a2a", 18), line(500, 300, 200, 540, "#c92a2a", 18))


def logbook():
    return svg(600, 520, "An open notebook with a small block diagram and a few lines of writing.", box(40, 30, 520, 460, "#f3e9c6", NAVY, 20, 8), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), "".join(box(x, 100, 90, 60, c, r=8) for x, c in ((150, "#cfe3f5"), (300, "#fff3bf"), (450, PINK))),
               path("M242,130 h55 M392,130 h55", width=6), "".join(line(160, y, 520, y, GREY, 8) for y in (230, 290, 350, 410)))


def letter():
    return svg(600, 420, "An envelope from one side of the Atlantic to the other.", box(60, 100, 480, 270, PAPER, NAVY, 12, 8),
               path("M60,110 L300,260 L540,110", stroke=NAVY, width=8), path("M120,70 Q300,0 480,70", stroke=NAVY, width=6), path("M480,70 L440,68 M480,70 L462,36", stroke=NAVY, width=6))


def think():
    return svg(700, 360, "A prototype with a thought bubble holding a question mark.", board(60, 170, 260, 160), circle(540, 120, 100, "#cfe3f5", NAVY, 6), t(540, 120, "?", 120, 140, True, NAVY), circle(400, 190, 22, "#cfe3f5", NAVY, 5), circle(360, 230, 12, "#cfe3f5", NAVY, 4))


def swap():
    return svg(900, 300, "A page of documentation passed from one team member to the partner.", box(60, 40, 220, 220, "#f3e9c6"), "".join(line(90, y, 250, y, GREY, 9) for y in (90, 130, 170, 210)),
               path("M330,150 h230 m-40,-30 l42,30 l-42,30", stroke=NAVY, width=10), box(620, 40, 220, 220, "#cfe3f5"), t(730, 150, "?", 130, 140, True, NAVY))



def title_fig():
    return svg(900, 420, "Five readings as dots over a scale, with the mean marked.", line(60, 320, 840, 320, INK, 8), "".join(line(x, 305, x, 335, INK, 6) for x in (60, 255, 450, 645, 840)),
               "".join(circle(x, y, 34, PINK, NAVY, 6) for x, y in ((230, 270), (370, 270), (370, 196), (510, 270), (650, 270))),
               line(426, 80, 426, 320, NAVY, 7, ' stroke-dasharray="16 12"'), t(426, 50, "mean", 50, 240, True, NAVY))


def readings():
    data = (21.0, 21.5, 21.5, 22.0, 22.5)
    X = lambda v: 80 + (v - 20.5) * 440
    out = [line(60, 250, 1200, 250, INK, 7)]
    for v in (20.5, 21.0, 21.5, 22.0, 22.5, 23.0):
        out += [line(X(v), 236, X(v), 264, INK, 5), t(X(v), 300, f"{v:g}" if v % 1 else f"{v:.0f}", 40, 150)]
    seen = {}
    for v in data:
        seen[v] = seen.get(v, 0) + 1
        out.append(circle(X(v), 250 - 40 * seen[v], 20, PINK, NAVY, 5))
    m = sum(data) / len(data)
    out += [line(X(m), 80, X(m), 250, NAVY, 5, ' stroke-dasharray="14 10"'), t(X(m), 55, "mean 21.7 °C", 40, 380, True, NAVY),
            path(f"M{X(21.0)},340 v20 H{X(22.5)} v-20", stroke="#7a5200", width=6), t((X(21.0) + X(22.5)) / 2, 400, "range 1.5 K", 40, 320, True, "#7a5200"), t(1250, 300, "°C", 40, 80)]
    return svg(1300, 440, "Five temperature readings, 21.0, 21.5, 21.5, 22.0 and 22.5 degrees Celsius, with the mean 21.7 degrees Celsius and the range 1.5 kelvins.", *out)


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


def cart(x, y, col):
    return box(x - 45, y - 45, 90, 40, col, r=6) + circle(x - 25, y, 14, INK) + circle(x + 25, y, 14, INK)


def ramps():
    out = [path("M40,330 L40,160 L520,330 Z", "#d9b98a"), path("M660,330 L660,60 L1140,330 Z", "#d9b98a"), cart(150, 182, "#cfe3f5"), cart(770, 100, PINK)]
    out += [box(330, 80, 120, 60, "#d8efd3"), box(450, 98, 16, 24, GREY, r=3), box(930, 60, 120, 60, "#fff3bf"), box(1050, 78, 16, 24, GREY, r=3)]
    return svg(1180, 360, "Two tests that differ in two ways: the ramps have different slopes and the batteries are different.", *out)


def scale():
    out = [box(60, 90, 1000, 140, PAPER, INK, 16, 6)]
    for k, v in enumerate((20, 21, 22, 23)):
        x = 140 + k * 280
        out += [line(x, 90, x, 160, INK, 8), t(x, 190, str(v), 48, 120, True)]
    out += [path("M420,60 v-30 m56,30 v-30 m-56,15 h56", stroke="#7a5200", width=7), t(580, 35, "0.2 K", 48, 200, True, "#7a5200"), t(1020, 280, "°C", 40, 80)]
    return svg(1120, 310, "A thermometer scale with marks every 1 kelvin and a difference of 0.2 kelvin that is much smaller than one division.", *out)


def chute():
    return svg(760, 460, "A parachute opening above the Earth with a capsule under it.", path("M20,460 Q380,340 740,460 Z", "#cfe3f5"),
               path("M180,180 C200,20 560,20 580,180 Q530,140 480,180 Q430,140 380,180 Q330,140 280,180 Q230,140 180,180 Z", "#c96a3a"),
               "".join(line(x, 180, 380, 320, INK, 3) for x in (180, 280, 380, 480, 580)), path("M345,320 h70 l25,55 h-120 Z", GREY))


def planfig():
    out = [box(40, 30, 520, 460, "#f3e9c6", NAVY, 20, 8)]
    for i in range(5):
        y = 90 + i * 85
        out += [circle(95, y, 24, PINK, NAVY), t(95, y, str(i + 1), 30, 50, True, NAVY), line(140, y + 8, 520, y + 8, GREY, 8)]
    return svg(600, 520, "A test plan with five rows.", *out)


def trouble():
    out = []
    for i, n in enumerate(("readings jump", "nothing changes", "first try differs")):
        x = 20 + i * 420
        out += [box(x, 20, 390, 220, ("#c9d1e4", "#fff3bf", PINK)[i]), t(x + 195, 190, n, 40, 385, True, NAVY)]
    out += [path("M80,120 L130,60 L180,140 L230,50 L280,130 L340,90", stroke=INK, width=6), line(480, 100, 760, 100, INK, 7),
            circle(920, 60, 13, "#c92a2a"), "".join(circle(x, 120, 13, INK) for x in (990, 1060, 1130))]
    return svg(1280, 260, "Three symptoms: the readings jump about, nothing changes in any try, the first try is different.", *out)


def ranges():
    out = []
    for y, name, col in ((90, "design 1", BLUE), (210, "design 2", ORANGE)):
        out += [t(120, y, name, 44, 200, True, NAVY), path(f"M420,{y - 22} v44 M420,{y} H780 M780,{y - 22} v44", stroke=col, width=9), circle(600, y, 20, col, INK)]
    out += [line(600, 40, 600, 270, NAVY, 5, ' stroke-dasharray="14 10"'), t(600, 310, "8.30 s", 44, 220, True, NAVY)]
    return svg(900, 340, "Two designs with the same mean, 8.30 seconds, and ranges that overlap.", *out)


def felt():
    out = []
    for x, team, room, bare, wrapped in ((20, "Team T3", "20.5", "33.0", "38.5"), (640, "Team T7", "25.0", "36.5", "40.0")):
        out += [box(x, 20, 580, 330, PAPER), t(x + 290, 70, f"{team} · room {room} °C", 38, 570, True, NAVY)]
        for k, (name, v, col) in enumerate((("bare", bare, "#cfe3f5"), ("felt", wrapped, PINK))):
            cx = x + 150 + k * 280
            out += [box(cx - 85, 130, 170, 140, col, r=12), box(cx - 95, 115, 190, 24, GREY, r=5), t(cx, 205, f"{v} °C", 34, 170, True), t(cx, 310, name, 36, 160)]
    return svg(1240, 370, "Temperatures after 20 minutes from a start of 45.0 degrees. Team T3 in a room of 20.5 degrees: bare cup 33.0, felt 38.5. Team T7 in a room of 25.0 degrees: bare cup 36.5, felt 40.0.", *out)


def stopwatch():
    return svg(500, 500, "A stopwatch.", box(215, 20, 70, 60, GREY, r=8), circle(250, 280, 200, PAPER, NAVY, 12), "".join(line(250, 100, 250, 125, INK, 8) for _ in (0,)),
               line(250, 280, 340, 170, "#c92a2a", 12), circle(250, 280, 18, INK), t(250, 370, "t = ?", 60, 300, True, NAVY))


FIGURES = {"title": title_fig, "readings": readings, "spread": spread, "ramps": ramps, "scale": scale, "chute": chute, "think": think, "safety": safety, "plan": planfig, "trouble": trouble, "ranges": ranges, "letter": letter, "felt": felt, "swap": swap, "stopwatch": stopwatch, "logbook": logbook}
