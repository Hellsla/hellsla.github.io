"""Pictures of the slide deck of TSC Lesson 6 (work queue 120.2): the lesson page's drawings, read as they are, and new
drawings of what the page says in words. No people are drawn."""
import html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-06.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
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


def school(x, y, col):
    return (path(f"M{x - 130},{y} L{x},{y - 100} L{x + 130},{y} Z", col) + box(x - 110, y, 220, 150, PAPER, r=4)
            + box(x - 28, y + 70, 56, 80, "#8a6d4b", r=4) + box(x - 90, y + 25, 46, 40, "#cfe3f5", r=4) + box(x + 44, y + 25, 46, 40, "#cfe3f5", r=4))


def letters():
    out = []
    for i, (n, col) in enumerate((("A", PINK), ("B", "#cfe3f5"), ("C", "#d8efd3"))):
        x = 40 + i * 300
        out += [box(x, 20, 210, 180, col), t(x + 105, 110, n, 80, 100, True, NAVY)]
    return svg(900, 220, "Three research questions marked A, B and C.", *out)


def logbook():
    return svg(600, 520, "An open notebook with a small block diagram and a few lines of writing.", box(40, 30, 520, 460, "#f3e9c6", NAVY, 20, 8), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), "".join(box(x, 100, 90, 60, c, r=8) for x, c in ((150, "#cfe3f5"), (300, "#fff3bf"), (450, PINK))),
               path("M242,130 h55 M392,130 h55", width=6), "".join(line(160, y, 520, y, GREY, 8) for y in (230, 290, 350, 410)))



def flow():
    steps = (("problem", "who needs it"), ("question", "one measure"), ("hypothesis", "with a reason"), ("design", "a sketch"), ("test plan", "runs and time"))
    out = []
    for i, (name, what) in enumerate(steps):
        x = 10 + i * 290
        out += [box(x, 110, 240, 160, "#cfe3f5" if i < 2 else "#d8efd3" if i < 4 else PINK), t(x + 120, 165, name, 40, 236, True, NAVY), t(x + 120, 230, what, 23, 236)]
        if i < 4:
            out.append(path(f"M{x + 244},190 h40 m-14,-12 l14,12 l-14,12", stroke=NAVY, width=6))
    out += [path("M1290,105 C1290,0 130,0 130,100 m-18,-20 l18,20 l18,-20", stroke=ORANGE, width=7), t(710, 62, "too big? shrink it, check again", 36, 700)]
    return svg(1420, 290, "Five steps of a project plan: problem, question, hypothesis, design and test plan, with a loop back when the plan is too big.", *out)


def varfig():
    out = [box(20, 20, 540, 190, "#cfe3f5"), box(700, 20, 540, 190, PINK), path("M570,115 h115 m-26,-20 l26,20 l-26,20", stroke=NAVY, width=8), box(20, 240, 1220, 160, "#f3e9c6")]
    out += [t(290, 75, "you change: material", 40, 520), t(290, 150, "independent variable", 40, 520, True, NAVY), t(970, 75, "you measure: temperature drop", 34, 530),
            t(970, 150, "dependent variable", 40, 520, True, NAVY), t(630, 290, "keep the same: start temperature, water volume, lid, layer thickness", 36, 1200),
            t(630, 355, "controlled variables", 40, 600, True, NAVY)]
    return svg(1260, 420, "You change the material and measure the temperature drop; start temperature, water volume, lid and layer thickness stay the same.", *out)


def title_fig():
    return svg(900, 420, "A target with an arrow in the middle of it and a one-page plan beside it.",
               circle(260, 210, 170, PAPER, NAVY, 8), circle(260, 210, 110, PINK, NAVY, 8), circle(260, 210, 45, NAVY, NAVY), path("M430,40 L270,200 m0,-40 v40 h40", stroke=INK, width=9),
               box(540, 50, 300, 340, "#f3e9c6", NAVY, 14, 7), "".join(line(575, y, 805, y, GREY, 9) for y in (105, 150, 195, 240, 285, 330)))


def user():
    return svg(1200, 380, "A Moon habitat that loses heat into the cold outside.",
               path("M60,330 Q400,240 740,330 Z", "#cfd2d6"), path("M200,300 v-90 a170,130 0 0 1 340,0 v90 Z", "#cfe3f5"), box(330, 220, 80, 80, "#ffd43b", r=40),
               "".join(path(f"M{x},{y} q20,-22 40,0 q20,22 40,0 m-14,-12 l14,12 l-18,8", stroke="#c92a2a", width=6) for x, y in ((560, 190), (580, 250), (560, 310))),
               t(920, 150, "heat leaks out", 48, 480, True, NAVY), t(920, 220, "the rooms get cold", 40, 480), circle(1110, 70, 40, "#e8eef5"))


def cups():
    out = []
    for i, (name, col) in enumerate((("foam", "#cfe3f5"), ("wool", PINK), ("cardboard", "#d9b98a"))):
        x = 30 + i * 240
        out += [box(x, 120, 180, 230, col, r=14), box(x + 30, 145, 120, 180, "#e9f3fb", r=8), box(x + 20, 95, 140, 30, GREY, r=6), line(x + 90, 40, x + 90, 270, INK, 6), t(x + 90, 395, name, 40, 230, True, NAVY)]
    return svg(750, 430, "Three lidded cups of warm water with probes, wrapped in foam, wool and cardboard.", *out)


def clock():
    return svg(500, 500, "A clock face with a sector of forty minutes marked.", circle(250, 250, 220, PAPER, NAVY, 10),
               path("M250,250 L250,50 A200,200 0 1 1 76.8,350 Z", "#cfe3f5", BLUE, 6), line(250, 250, 250, 70, INK, 12), line(250, 250, 92, 341, INK, 12), circle(250, 250, 16, INK), t(330, 330, "40 min", 56, 220, True, NAVY))


def grid():
    out = []
    for i in range(6):
        for j in range(4):
            x, y = 40 + i * 130, 20 + j * 75
            out.append(box(x, y, 110, 60, "#cfe3f5", r=8) + t(x + 55, y + 30, "× 5", 34, 100, True, NAVY))
    out += [t(430, 345, "6 materials, 4 thicknesses", 38, 700, True, NAVY), box(880, 100, 300, 120, "#fff3bf"), t(1030, 160, "= 120 runs?", 50, 280, True, NAVY)]
    return svg(1200, 380, "A grid of six materials and four thicknesses, each run five times.", *out)


def mars():
    out = [path("M20,330 Q600,270 1180,330 Z", "#d9a07a")]
    for x, name, col in ((60, "heating", "#ffd8c9"), (340, "power", "#fff3bf"), (620, "air", "#cfe3f5"), (900, "plants", "#d8efd3")):
        out += [path(f"M{x},300 v-70 a120,110 0 0 1 240,0 v70 Z", col), t(x + 120, 250, name, 44, 230, True, NAVY)]
    out.append(t(600, 60, "four systems at once", 52, 700, True, "#7a5200"))
    return svg(1200, 340, "A model Mars base of four domes: heating, power, air recycling and plants.", *out)


def funnel():
    return svg(600, 500, "A funnel: a big idea goes in at the top, one testable question comes out at the bottom.",
               path("M40,60 H560 L350,300 V390 H250 V300 Z", "#cfe3f5", NAVY, 8), t(300, 120, "big idea", 52, 400, True, NAVY), t(300, 190, "1 user · 1 need", 40, 400),
               t(300, 460, "one question", 52, 500, True, NAVY), path("M300,400 v25 m-14,-10 l14,14 l14,-14", stroke=NAVY, width=7))


def projects():
    cells = (("A", ("habitat", "greenhouse", "Mars power"), "#cfe3f5"), ("B", ("hill sensor", "space data", "frame"), "#d8efd3"),
             ("C", ("rover", "disaster map", "delivery cart"), "#fff3bf"), ("D", ("faulty sensor", "control screen", "rules or AI"), PINK))
    out = []
    for i, (n, rows, col) in enumerate(cells):
        x = 20 + i * 390
        out += [box(x, 10, 370, 320, col), t(x + 185, 80, n, 80, 200, True, NAVY)]
        out += [t(x + 185, 160 + 58 * k, row, 30, 360) for k, row in enumerate(rows)]
    return svg(1580, 340, "The twelve Mission Projects in four groups: A, habitat, greenhouse and Mars power; B, a sensor up a hill, data from space and a satellite frame; "
               "C, a rover, a disaster map and a delivery cart; D, a faulty sensor, a control screen and rules or AI.", *out)


def safety():
    return svg(600, 520, "A thermometer showing at most 50 degrees and a battery.", box(110, 40, 80, 340, PAPER, INK, 40, 7), circle(150, 400, 70, PINK), line(150, 390, 150, 190, "#c92a2a", 34),
               line(190, 190, 250, 190, INK, 6), t(400, 190, "max 50 °C", 52, 260, True, NAVY), box(300, 330, 200, 100, "#cfe3f5", r=12), box(500, 360, 24, 40, GREY, r=4), t(400, 380, "≤ 5 V", 48, 200, True, NAVY))


def parts():
    names = ("problem", "question", "background", "solution", "sketch", "materials", "test plan", "team roles")
    out = []
    for i, n in enumerate(names):
        x, y = 20 + (i % 4) * 370, 20 + (i // 4) * 170
        out += [box(x, y, 350, 150, ("#cfe3f5", PINK, "#d8efd3", "#fff3bf")[i % 4]), t(x + 175, y + 45, str(i + 1), 40, 100, True, NAVY), t(x + 175, y + 105, n, 44, 340, True)]
    return svg(1500, 350, "The eight parts: problem, question, background and hypothesis, solution, sketch, materials, test plan and team roles.", *out)


def review():
    out = [box(30, 40, 260, 340, "#f3e9c6", NAVY, 14, 7), "".join(line(65, y, 255, y, GREY, 9) for y in (95, 145, 195, 245, 295)), box(350, 40, 260, 340, "#f3e9c6", NAVY, 14, 7),
           "".join(path(f"M385,{y} l18,18 l36,-40", stroke=GREEN, width=10) + line(470, y + 5, 575, y + 5, GREY, 9) for y in (95, 175, 255)),
           path("M230,420 h170 m-30,-24 l32,24 l-32,24", stroke=NAVY, width=8)]
    return svg(640, 470, "A proposal handed to another team, which checks it point by point.", *out)


def pendulum():
    return svg(900, 280, "A pendulum at two ends of its swing.", line(300, 20, 600, 20, INK, 10), line(450, 20, 330, 220), circle(330, 230, 32, "#cfe3f5", NAVY),
               line(450, 20, 570, 220, GREY, 4, ' stroke-dasharray="12 10"'), circle(570, 230, 32, "none", GREY), path("M350,265 Q450,285 550,265", stroke=NAVY, width=5), t(250, 130, "length?", 40, 200, True, NAVY))


FIGURES = {"title": title_fig, "flow": flow, "user": user, "letters": letters, "vars": varfig, "cups": cups, "clock": clock, "grid": grid, "base": mars, "funnel": funnel, "projects": projects, "safety": safety, "parts": parts, "review": review, "pendulum": pendulum, "logbook": logbook}
