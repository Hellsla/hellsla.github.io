"""Pictures of the slide deck of TSC Lesson 7 (work queue 120.2): the lesson page's drawings, read as they are, and new
drawings of what the page says in words. No people are drawn."""
import html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-07.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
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


def led(x, y, on=True):
    rays = "".join(line(x + a, y + b, x + c, y + d, "#e0a500", 6) for a, b, c, d in ((-55, -30, -80, -45), (0, -65, 0, -92), (55, -30, 80, -45))) if on else ""
    return path(f"M{x - 34},{y + 30} v-30 a34,34 0 0 1 68,0 v30 Z", "#ffd43b" if on else PAPER) + line(x - 16, y + 30, x - 16, y + 80) + line(x + 16, y + 30, x + 16, y + 80) + rays


def sensor(x, y, col="#cfe3f5"):
    return box(x, y, 90, 70, col, r=12) + line(x + 25, y + 70, x + 25, y + 105) + line(x + 65, y + 70, x + 65, y + 105)


def logbook():
    return svg(600, 520, "An open notebook with a small block diagram and a few lines of writing.", box(40, 30, 520, 460, "#f3e9c6", NAVY, 20, 8), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), "".join(box(x, 100, 90, 60, c, r=8) for x, c in ((150, "#cfe3f5"), (300, "#fff3bf"), (450, PINK))),
               path("M242,130 h55 M392,130 h55", width=6), "".join(line(160, y, 520, y, GREY, 8) for y in (230, 290, 350, 410)))


def safety():
    return svg(700, 560, "A USB plug and a battery, at most 5 volts, and a crossed-out wall socket.",
               box(60, 60, 140, 90, GREY, r=8), box(200, 80, 80, 50, PAPER, r=4), path("M60,105 C20,105 20,180 90,200", stroke=INK, width=8),
               box(400, 70, 230, 100, "#cfe3f5", r=12), box(630, 100, 24, 40, GREY, r=4), t(515, 120, "batteries", 40, 220, True, NAVY),
               t(350, 250, "at most 5 V", 60, 500, True, NAVY), box(240, 310, 220, 220, PAPER, r=24), circle(305, 420, 18, INK), circle(395, 420, 18, INK),
               line(200, 300, 500, 540, "#c92a2a", 18), line(500, 300, 200, 540, "#c92a2a", 18))



def title_fig():
    return svg(900, 420, "A small prototype board on a table with a question mark turning into a tick.", board(80, 130), sensor(500, 130), path("M380,200 C440,200 440,165 500,165", stroke=BLUE, width=6),
               circle(750, 190, 110, "#d8efd3", NAVY, 8), path("M700,190 L740,235 L815,140", stroke=GREEN, width=24))


def loop():
    out = []
    for i, (a, b, col) in enumerate((("smallest version", "one job", "#cfe3f5"), ("test it", "once", "#fff3bf"), ("add one", "feature", PINK))):
        x = 40 + i * 420
        out += [box(x, 60, 340, 170, col), t(x + 170, 120, a, 40, 336, True, NAVY), t(x + 170, 180, b, 36, 336)]
        if i < 2:
            out.append(path(f"M{x + 345},145 h68 m-20,-16 l20,16 l-20,16", stroke=NAVY, width=7))
    out += [path("M1050,235 C1050,330 630,330 630,242 m-20,22 l20,-22 l20,22", stroke=NAVY, width=7), t(840, 345, "repeat", 36, 200, False, NAVY)]
    return svg(1260, 390, "The smallest version that does one job, then a test, then one more feature, and test again.", *out)


def seed():
    return svg(900, 380, "A small working piece, and two more pieces waiting for later.", box(80, 90, 250, 200, "#cfe3f5"), t(205, 190, "one job", 48, 240, True, NAVY),
               box(420, 110, 190, 160, PAPER, GREY), t(515, 190, "later", 44, 180, False, GREY), box(660, 110, 190, 160, PAPER, GREY), t(755, 190, "later", 44, 180, False, GREY))


def three():
    out = []
    for i, (n, a) in enumerate((("1", "one job?"), ("2", "leave out?"), ("3", "how to know?"))):
        x = 30 + i * 420
        out += [box(x, 20, 380, 240, ("#cfe3f5", PINK, "#d8efd3")[i]), t(x + 190, 100, n, 80, 100, True, NAVY), t(x + 190, 200, a, 46, 370, True)]
    return svg(1280, 280, "Three questions: what is the one job, what can be left out, how will you know it works.", *out)


def examples():
    out = cards((("A1 · warm habitat",), ("C1 · rover",), ("D1 · faulty sensor",)), w=440, h=360, size=38)
    for x in (110, 260):
        out += [box(x, 100, 110, 140, "#cfe3f5"), box(x - 6, 110, 122, 120, PINK, r=8)]
    out += [line(315, 60, 315, 190, "#c92a2a", 10), box(590, 190, 200, 80, "#d8efd3"), circle(630, 280, 26, INK), circle(750, 280, 26, INK), box(850, 90, 40, 170, "#8a6d4b"),
            path("M800,230 h35 m-12,-12 l12,12 l-12,12", stroke=NAVY, width=5), line(1060, 260, 1320, 260), line(1060, 90, 1060, 260), path("M1060,200 L1110,190 L1150,210 L1200,110 L1240,205 L1320,195", stroke=BLUE, width=6),
            line(1060, 150, 1320, 150, "#7a5200", 5, ' stroke-dasharray="14 10"')]
    return svg(1440, 400, "Three first versions: two wrapped containers with a thermometer, a small rover in front of an obstacle, and readings with one threshold line.", *out)


def limits():
    out = []
    for i, (n, col) in enumerate((("resources", "#cfe3f5"), ("time", "#fff3bf"), ("energy", PINK), ("knowledge", "#d8efd3"))):
        x = 20 + i * 330
        out += [box(x, 20, 300, 160, col), t(x + 150, 100, n, 46, 290, True, NAVY)]
    return svg(1340, 200, "The four limits: resources, time, energy and knowledge.", *out)


def budget():
    out, x = [], 20
    for name, n, col in (("plan", 5, "#fff3bf"), ("build", 30, "#cfe3f5"), ("first check", 8, PINK), ("document", 12, "#d8efd3")):
        w = n * 21
        out += [box(x, 100, w, 140, col, r=6), t(x + w / 2, 170, f"{n} min", 40 if n > 6 else 30, max(w, 110), True, NAVY), t(x + w / 2, 285 if n != 8 else 62, name, 40, 260)]
        x += w
    return svg(1200, 320, "A time budget of 55 minutes: plan 5, build 30, first check 8, document 12 minutes.", *out)


def think():
    return svg(700, 360, "A prototype with a thought bubble holding a question mark.", board(60, 170, 260, 160), circle(540, 120, 100, "#cfe3f5", NAVY, 6), t(540, 120, "?", 120, 140, True, NAVY), circle(400, 190, 22, "#cfe3f5", NAVY, 5), circle(360, 230, 12, "#cfe3f5", NAVY, 4))


def blocks():
    out = []
    for i, col in enumerate(("#cfe3f5", PINK, "#d8efd3")):
        x = 40 + i * 320
        out += [box(x, 150 - i * 40, 220, 120 + i * 40, col), path(f"M{x + 160},{130 - i * 40} l20,20 l40,-44", stroke=GREEN, width=12)]
    return svg(1020, 300, "Pieces built one after another, each ticked when it works.", *out)


def trouble():
    out = []
    for i, n in enumerate(("nothing happens", "works, then stops", "numbers are wrong")):
        x = 20 + i * 420
        out += [box(x, 20, 390, 220, ("#c9d1e4", "#fff3bf", PINK)[i]), t(x + 195, 190, n, 38, 385, True, NAVY), t(x + 195, 85, ("—", "~ ✕", "12 ≠ 8")[i], 70, 300, True, INK)]
    return svg(1280, 260, "Three symptoms: nothing happens, it works and then stops, the numbers are wrong.", *out)


def docs():
    return svg(600, 520, "A camera, a sketch and a page of code and notes.", box(40, 60, 240, 160, GREY, r=20), circle(160, 140, 55, "#cfe3f5"), box(90, 40, 80, 30, GREY, r=6),
               box(330, 40, 230, 200, "#f3e9c6"), path("M360,200 L420,90 L480,200 Z M490,120 h40", stroke=NAVY, width=6), box(60, 270, 480, 220, "#f3e9c6"),
               "".join(line(95, y, 500 if y < 420 else 360, y, GREY, 10) for y in (320, 360, 400, 440)))


def swap():
    return svg(900, 300, "A page of documentation passed from one team member to the partner.", box(60, 40, 220, 220, "#f3e9c6"), "".join(line(90, y, 250, y, GREY, 9) for y in (90, 130, 170, 210)),
               path("M330,150 h230 m-40,-30 l42,30 l-42,30", stroke=NAVY, width=10), box(620, 40, 220, 220, "#cfe3f5"), t(730, 150, "?", 130, 140, True, NAVY))


def card1():
    return svg(600, 520, "A card titled Prototype 1 with four empty lines.", box(30, 30, 540, 460, "#f3e9c6", NAVY, 20, 8), t(300, 100, "Prototype 1", 56, 500, True, NAVY),
               "".join(circle(90, y, 20, PINK) + line(135, y + 10, 520, y + 10, GREY, 8) for y in (190, 265, 340, 415)))


def battery():
    return svg(700, 260, "A battery pack and a data logger.", box(40, 60, 260, 140, "#cfe3f5", r=16), box(300, 105, 24, 50, GREY, r=4), t(170, 130, "1.5 Ah", 60, 250, True, NAVY),
               path("M324,130 C390,130 390,130 440,130", stroke=INK, width=7), box(440, 60, 220, 140, "#d8efd3"), t(550, 130, "30 mA", 54, 210, True, NAVY))


FIGURES = {"title": title_fig, "loop": loop, "seed": seed, "three": three, "examples": examples, "limits": limits, "budget": budget, "think": think, "safety": safety, "blocks": blocks, "trouble": trouble, "docs": docs, "swap": swap, "card": card1, "battery": battery, "logbook": logbook}
