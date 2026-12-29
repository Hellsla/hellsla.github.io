"""Pictures of the slide deck of TSC Lesson 1 (work queue 120.2): the lesson page's two NASA photographs and its mission
pictograms, read as they are, and new drawings of what the page says in words."""
import base64, html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-01.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
INK, NAVY, PINK, BLUE, GREEN, GREY, PAPER, ORANGE = "#1f2933", "#012169", "#FCA5C7", "#2f74b5", "#5c9a5c", "#a7a9ad", "#fffdf6", "#c96a3a"


def photo(block):
    def draw():
        b = LESSON[block]
        data = base64.b64encode((UNIT / "kuvat" / b["file"]).read_bytes()).decode()
        return (f'<svg viewBox="0 0 {b["width"]} {b["height"]}" role="img" aria-label="{html.escape(b["alt"])}">'
                f'<image href="data:image/webp;base64,{data}" x="0" y="0" width="{b["width"]}" height="{b["height"]}"/></svg>')
    return draw


def missions():
    b = LESSON["missions-picture"]
    svg_ = (UNIT / "kuvat" / b["file"]).read_text(encoding="utf-8")
    svg_ = re.sub(r"<title>.*?</title>", "", svg_, flags=re.S).replace(' role="presentation"', "")
    svg_ = svg_.replace('y="378"', 'y="392"')
    return svg_.replace("<svg ", f'<svg role="img" aria-label="{html.escape(b["alt"])}" ', 1).replace(' width="640" height="400"', "")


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


def rover_icon(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + box(-60, -30, 120, 34, PAPER, r=8) + line(-20, -30, -20, -72, width=6) + box(-36, -92, 34, 22, GREY, r=4)
            + "".join(circle(cx, 24, 18, INK) for cx in (-50, 0, 50)) + line(-50, 4, -50, 24) + line(0, 4, 0, 24) + line(50, 4, 50, 24) + "</g>")


def telescope(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-20)">' + box(-60, -28, 120, 56, "#d6dbe0", r=8) + box(60, -34, 16, 68, INK, r=3)
            + box(-30, -78, 50, 40, BLUE, r=3) + box(-30, 38, 50, 40, BLUE, r=3) + line(-5, -38, -5, -28) + line(-5, 28, -5, 38) + "</g>")


def station(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + line(-130, 0, 130, 0, INK, 8) + box(-22, -44, 44, 88, "#d6dbe0", r=16)
            + "".join(box(cx, cy, 34, 62, "#8a6d4b", r=3) for cx in (-128, -84, 50, 94) for cy in (-74, 12)) + "</g>")


def decades():
    names = ("1950s", "1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s")
    out = [line(20, 300, 1300, 300, NAVY, 6)]
    for i, n in enumerate(names):
        x = 40 + i * 160
        out += [f'<rect x="{x}" y="60" width="120" height="236" rx="14" fill="none" stroke="{NAVY}" stroke-width="4" stroke-dasharray="14 10"/>',
                t(x + 60, 180, "?", 80, 100, True, NAVY), t(x + 60, 345, f"{n}", 34, 150)]
    return svg(1320, 380, "Eight empty boxes, one for each decade from the 1950s to the 2020s, each with a question mark.", *out)


def timeline():
    events = (("1969", "Apollo 11", "first people on the Moon"), ("1972", "Apollo 17", "last Apollo landing"), ("1990", "Hubble", "space telescope"),
              ("1998", "space station", "first piece launched"), ("2000", "space station", "people live there"),
              ("2021", "Ingenuity", "flight on Mars"), ("2022", "Artemis I", "uncrewed test flight"))
    out = [line(30, 215, 1530, 215, NAVY, 8)]
    for i, (year, name, what) in enumerate(events):
        x, up = 130 + i * 217, i % 2 == 0
        y = 105 if up else 355
        out += [line(x, 215, x, 160 if up else 260, NAVY, 4), circle(x, 215, 16, PINK, NAVY),
                t(x, y - 60, f"{year}", 46, 300, True, NAVY), t(x, y - 8, f"{name}", 34, 320, True), t(x, y + 34, f"{what}", 28, 420)]
    return svg(1560, 430, LESSON["fig-timeline"]["alt"] + " The spacing is equal, not to scale.", *out)


def eras():
    panels = (("People on the Moon", "1969–1972", "6 of 7 Apollo missions landed"), ("Stations and telescopes", "1990–today", "a station orbit: about 90 min"),
              ("The Moon and Mars again", "2021–2026", "Artemis II: four people, 2026"))
    out = []
    for i, (name, years, number) in enumerate(panels):
        x = 10 + i * 520
        out += [box(x, 10, 500, 500), t(x + 250, 60, f"{name}", 36, 500, True, NAVY), t(x + 250, 115, f"{years}", 40, 480, True),
                t(x + 250, 465, f"{number}", 30, 500)]
    # the Moon with a lander
    out += [path("M40,400 Q260,330 480,400 L480,400 L40,400 Z", GREY),
            box(225, 270, 70, 55, "#e8c14a", r=6), path("M235,270 L248,236 L272,236 L285,270", "#d6dbe0"),
            line(230, 325, 200, 375), line(290, 325, 320, 375), line(185, 376, 215, 376), line(305, 376, 335, 376)]
    out += [station(780, 240, 0.95), telescope(900, 370, 0.75), path("M540,440 Q780,370 1020,440", "#cfe3f5")]
    out += [circle(1150, 215, 50, GREY), circle(1135, 200, 10, "#7b8087", width=2), path("M1060,410 Q1300,350 1500,410 Z", ORANGE),
            rover_icon(1230, 345, 0.8), line(1400, 190, 1400, 240, width=6), path("M1340,186 L1460,194", width=8),
            box(1375, 240, 50, 40, PAPER, r=6), line(1385, 280, 1372, 300), line(1415, 280, 1428, 300)]
    return svg(1560, 520, "Three panels. People on the Moon 1969 to 1972: a lander on the Moon; six of seven Apollo missions landed. Stations and "
               "telescopes 1990 to today: a space station and a space telescope above Earth; the station orbits about every 90 minutes. The Moon and Mars "
               "again 2021 to 2026: the Moon, a rover and a helicopter on Mars; Artemis II carried four people in 2026.", *out)


def earthwatch():
    out = []
    for i, name in enumerate(("Weather", "Climate and Earth")):
        x = 20 + i * 720
        out += [box(x, 20, 680, 420), t(x + 340, 70, f"{name}", 42, 600, True, NAVY), satellite(x + 340, 155),
                line(x + 310, 195, x + 150, 290, INK, 3, ' stroke-dasharray="10 8"'), line(x + 370, 195, x + 530, 290, INK, 3, ' stroke-dasharray="10 8"')]
    out += [path("M40,430 Q360,270 680,430 Z", BLUE),
            "".join(f'<g fill="#f1f3f5" stroke="{INK}" stroke-width="3"><path d="M{cx},{cy} q10,-34 44,-22 q22,-30 52,-4 q38,-4 36,30 q-4,22 -30,20 l-80,0 q-30,0 -22,-24 Z"/></g>' for cx, cy in ((180, 330), (370, 355))),
            path("M760,430 Q1080,270 1400,430 Z", BLUE), path("M860,400 q60,-60 130,-44 q10,30 -30,42 q-50,4 -100,2 Z", GREEN),
            path("M1100,343 q60,-4 110,22 l-30,26 l-40,-18 l-36,6 Z", "#f1f3f5"), path("M1215,385 q50,0 80,28 q-50,20 -90,2 Z", GREEN)]
    return svg(1440, 460, "Two satellites above the Earth. Left, weather: the satellite looks down at clouds. Right, climate and Earth: the satellite looks down at land, ice and sea.", *out)


def extras():
    out = []
    for i, name in enumerate(("Book Club", "science magazine", "pitch")):
        x = 20 + i * 480
        out += [box(x, 20, 440, 380), t(x + 220, 345, f"{name}", 40, 420, True, NAVY)]
    out += [path("M110,100 Q180,80 240,115 Q300,80 370,100 L370,260 Q300,240 240,275 Q180,240 110,260 Z", PAPER), line(240, 115, 240, 275),
            "".join(line(x, y, x + 80, y, GREY, 5) for x in (135, 265) for y in (150, 180, 210)),
            box(620, 80, 200, 220, PAPER, r=6), box(640, 100, 160, 50, PINK, r=4), "".join(line(640, y, 800, y, GREY, 5) for y in (180, 205, 230, 255)),
            box(1060, 80, 250, 150, PAPER, r=6), path("M1090,195 L1140,160 L1185,180 L1275,110", stroke=BLUE, width=7),
            box(1325, 110, 50, 100, GREY, r=25), path("M1305,185 Q1310,235 1350,235 Q1390,235 1395,185", width=6), line(1350, 235, 1350, 270, width=8), line(1320, 270, 1380, 270, width=8)]
    return svg(1440, 420, "Three more parts of the course: an open book for the Book Club, a magazine page, and a screen with a graph and a microphone for the pitch.", *out)


def zoom():
    out = [circle(300, 260, 240, "#cfe3f5", NAVY), t(300, 110, "challenge", 40, 340, True, NAVY), t(300, 165, "a big problem", 32, 340)]
    out += [circle(390, 340, 62, PINK, NAVY), path("M432,294 L1000,80", stroke=NAVY, width=3), path("M434,384 L1000,440", stroke=NAVY, width=3),
            circle(1180, 260, 220, PAPER, NAVY), t(1180, 130, "research question", 36, 440, True, NAVY), t(1180, 185, "small and testable", 32, 420)]
    # a ruler and a thermometer: something to measure with
    out += ['<g transform="translate(0,40)">', box(1070, 300, 230, 60, "#ffd43b", r=6), "".join(line(1088 + 20 * k, 300, 1088 + 20 * k, 320 + 10 * (k % 2 == 0), width=3) for k in range(10)),
            box(1205, 205, 14, 80, "#ffffff", r=7, width=3), circle(1212, 282, 12, "#e03131"), line(1212, 235, 1212, 278, "#e03131", 6), "</g>"]
    return svg(1420, 510, "A large circle, a challenge: a big problem. A small part of it is magnified into a second circle, a research question, small and testable, "
               "with a ruler and a thermometer.", *out)


def challenges():
    names = ("weather warnings", "clean water", "energy", "health care", "disasters", "remote places")
    out = []
    for i, n in enumerate(names):
        x, y = 20 + (i % 3) * 480, 20 + (i // 3) * 250
        out += [box(x, y, 440, 230), t(x + 220, y + 190, f"{n}", 38, 430, True, NAVY)]
    # weather
    out += [path("M150,120 q10,-50 66,-32 q30,-44 74,-8 q52,-4 46,40 l-160,0 q-34,0 -26,0 Z", "#d6dbe0"), path("M240,125 L220,160 L245,160 L230,180", stroke=ORANGE, width=7)]
    out += [path("M720,40 C770,100 790,120 790,140 A70,45 0 0 1 650,140 C650,120 670,100 720,40 Z", "#74b9e8")]
    out += [path("M1210,40 L1160,120 L1200,120 L1180,170 L1250,85 L1205,85 L1235,40 Z", "#ffd43b")]
    out += [box(190, 290, 100, 120, PAPER), path("M240,315 L240,385 M205,350 L275,350", stroke="#e03131", width=22)]
    out += [path("M620,400 L680,300 L720,340 L770,290 L820,400 Z", "#d6b08a"), path("M735,305 L700,350 L735,365 L715,400", stroke=INK, width=6)]
    out += ['<g transform="translate(0,34)">', path("M1170,400 L1200,290 L1230,400 M1183,355 L1217,355", width=6), circle(1200, 285, 9, INK),
            "".join(path(f"M{1200 - d},{285 - d * .7} Q{1200 - d * 1.5},285 {1200 - d},{285 + d * .7}", stroke=BLUE) + path(f"M{1200 + d},{285 - d * .7} Q{1200 + d * 1.5},285 {1200 + d},{285 + d * .7}", stroke=BLUE) for d in (25, 45)), "</g>"]
    return svg(1440, 520, "Six example challenges, each with a small picture: weather warnings, clean water, energy, health care, disasters, communication in remote places.", *out)


def criteria():
    names = (("one thing changes,", "one is measured"), ("school equipment", "is enough"), ("answered in", "a few weeks"), ("fits one of the", "four missions"))
    out = []
    for i, (a, b) in enumerate(names):
        x = 15 + i * 380
        out += [box(x, 20, 355, 420), t(x + 178, 350, f"{a}", 34, 350, True, NAVY), t(x + 178, 397, f"{b}", 34, 350, True, NAVY)]
    out += [path("M80,240 L150,100", stroke=ORANGE, width=10), path("M100,100 Q150,70 190,115", stroke=ORANGE, width=5),
            box(225, 80, 90, 180, PAPER), "".join(line(238, y, 262, y) for y in (110, 140, 170, 200, 230)), line(285, 150, 285, 245, "#e03131", 14)]
    # a measuring cylinder and a stopwatch
    out += [box(475, 80, 70, 190, "#cfe8f7", r=8), "".join(line(475, y, 500, y, width=3) for y in range(110, 260, 28)),
            circle(630, 190, 68, PAPER), line(630, 190, 630, 140, width=6), line(630, 190, 665, 205, width=6), box(618, 100, 24, 22, GREY, r=4)]
    out += [box(855, 90, 210, 180, PAPER), box(855, 90, 210, 46, PINK), "".join(box(880 + c * 45, 155 + r * 35, 28, 22, "#cfe3f5", r=3, width=2) for c in range(4) for r in range(3))]
    out += [circle(1348, 170, 95, PAPER), "".join(t(1348 + dx, 170 + dy, f"{n}", 40, 60, True, NAVY) for n, dx, dy in (("A", -40, -40), ("B", 40, -40), ("C", -40, 42), ("D", 40, 42))),
            line(1253, 170, 1443, 170), line(1348, 75, 1348, 265)]
    return svg(1540, 460, "Four criteria of a good research question: one thing changes and one is measured; school equipment is enough; it can be answered in a few weeks; it fits one of the four missions.", *out)


def students():
    out = []
    for i, (n, col) in enumerate((("A", PINK), ("B", "#cfe3f5"), ("C", "#d8efd3"))):
        x = 30 + i * 300
        out += [box(x + 20, 20, 210, 180, col), t(x + 125, 95, f"{n}", 70, 100, True, NAVY), t(x + 125, 160, "?", 44, 80, True, NAVY),
                line(x + 55, 225, x + 195, 225, NAVY, 8)]
    return svg(900, 250, "Three research questions written by three students, marked A, B and C.", *out)


def foam():
    out = []
    for i, (w, name) in enumerate(((14, "thin foam"), (40, "thick foam"))):
        x = 180 + i * 360
        out += [path(f"M{x - 70},60 L{x + 70},60 L{x + 55},230 L{x - 55},230 Z", "#cfe8f7"), box(x - 66 - w, 90, w, 120, "#e8d8bd", r=4, width=3),
                box(x + 66, 90, w, 120, "#e8d8bd", r=4, width=3), box(x - 8, 15, 16, 150, "#ffffff", r=8, width=3), circle(x, 168, 13, "#e03131"),
                line(x, 80, x, 165, "#e03131", 6), t(x, 265, f"{name}", 34, 300)]
    return svg(900, 295, "Two cups of warm water with thermometers, one with a thin foam layer and one with a thick foam layer.", *out)


def postcard():
    out = [circle(190, 230, 150, BLUE), path("M110,180 q50,-60 110,-30 q0,50 -50,50 q-40,30 -60,-20 Z", GREEN), path("M210,290 q50,-20 80,10 q-30,50 -70,30 Z", GREEN),
           circle(1230, 230, 150, BLUE), path("M1140,160 q60,-40 130,0 q-10,50 -60,50 q-20,50 -50,10 Z", GREEN), path("M1240,280 q40,-10 50,20 q-20,50 -40,30 Z", GREEN),
           t(190, 430, "you", 38, 200, True, NAVY), t(1230, 430, "your partners", 38, 320, True, NAVY),
           path("M300,110 Q710,-40 1120,110", stroke=NAVY, width=5), path("M1120,110 L1080,106 M1120,110 L1102,74", stroke=NAVY, width=5),
           box(540, 130, 340, 230, PAPER), "".join(line(575, y, 845, y, GREY, 6) for y in (185, 225, 265, 305))]
    return svg(1420, 470, "A letter with a few lines of text travels from you to your partners on the other side of the Earth.", *out)


def safe():
    out = [path("M250,20 L470,100 Q470,400 250,500 Q30,400 30,100 Z", "#d8efd3", NAVY, 10), path("M140,250 L220,335 L370,170", stroke=NAVY, width=34)]
    return svg(500, 520, "A shield with a tick: keep yourself safe.", *out)


def launch():
    """Two recognisably different rockets: Saturn V (stepped white stages, black bands, small fins) and SLS (orange core, two white boosters)."""
    def part(x, top, bottom, half, fill="#f4f5f6", width=3):
        return box(x - half, top, 2 * half, bottom - top, fill, r=3, width=width)

    def nozzles(x, y, xs, w=11):
        return "".join(path(f"M{x + d - w * .6},{y} L{x + d + w * .6},{y} L{x + d + w},{y + 22} L{x + d - w},{y + 22} Z", "#6b7076", width=3) for d in xs)

    def tower(x, top):
        return (line(x, top, x, top + 30, width=4) + path(f"M{x - 7},{top + 30} L{x + 7},{top + 30} L{x + 6},{top + 44} L{x - 6},{top + 44} Z", "#f4f5f6", width=2)
                + line(x - 5, top + 44, x - 10, top + 58, width=2) + line(x + 5, top + 44, x + 10, top + 58, width=2))

    x = 250
    out = [tower(x, 6), path(f"M{x - 13},64 L{x + 13},64 L{x + 20},104 L{x - 20},104 Z", "#d6dbe0", width=3),
           part(x, 104, 128, 20), part(x, 128, 180, 24), path(f"M{x - 24},180 L{x + 24},180 L{x + 34},198 L{x - 34},198 Z", "#f4f5f6", width=3),
           part(x, 198, 262, 34), part(x, 262, 362, 40)]
    out += [part(x, y, y + 12, h, INK, 2) for y, h in ((128, 24), (198, 34), (262, 40))]
    out += [box(x - 40 + 20 * k, 330, 20, 30, INK, r=0, width=2) for k in (0, 2)]
    out += [path(f"M{x - 40},336 L{x - 56},368 L{x - 40},362 Z", "#d6dbe0", width=3), path(f"M{x + 40},336 L{x + 56},368 L{x + 40},362 Z", "#d6dbe0", width=3),
            nozzles(x, 362, (-26, 0, 26)), t(x + 205, 200, "Apollo 11", 40, 260, True, NAVY)]
    x = 780
    out += [tower(x, 14), path(f"M{x - 12},72 L{x + 12},72 L{x + 20},106 L{x - 20},106 Z", "#f4f5f6", width=3),
            part(x, 106, 126, 20, "#d6dbe0"), path(f"M{x - 20},126 L{x + 20},126 L{x + 32},150 L{x - 32},150 Z", "#f4f5f6", width=3),
            part(x, 150, 362, 32, "#e07b2a"), line(x - 32, 214, x + 32, 214, "#8a4020", 3), line(x - 32, 240, x + 32, 240, "#8a4020", 3),
            line(x - 18, 156, x - 18, 356, "#f0a35e", 6)]
    for d in (-50, 50):
        cx = x + d
        out += [path(f"M{cx},146 Q{cx + 16},166 {cx + 16},190 L{cx - 16},190 Q{cx - 16},166 {cx},146 Z", "#f4f5f6", width=3),
                part(cx, 190, 362, 16), *(line(cx - 16, y, cx + 16, y, GREY, 3) for y in (226, 270, 314)), nozzles(cx, 362, (0,), 12)]
    out += [nozzles(x, 362, (-16, 16), 10), t(x + 210, 200, "Artemis I", 40, 260, True, NAVY)]
    return svg(1180, 390, "Two rockets. Apollo 11 rode a Saturn V: a tall white rocket in stepped stages with black bands. Artemis I rode an SLS: "
               "an orange core stage with two white boosters at its sides.", *out)


def logbook():
    out = [box(90, 20, 440, 500, "#8a6d4b"), box(120, 40, 390, 460, PAPER), t(315, 100, "Mission Log", 46, 380, True, NAVY),
           "".join(line(160, y, 470, y, GREY, 4) for y in range(160, 470, 52)),
           "".join(circle(105, y, 13, "#d6dbe0", width=3) for y in range(90, 500, 80)),
           path("M560,120 L440,330 L430,375 L470,350 L590,140 Z", "#ffd43b")]
    return svg(640, 540, "A notebook titled Mission Log with empty lines and a pencil.", *out)


FIGURES = {"iss": photo("iss"), "rover": photo("rover"), "missions": missions, "decades": decades, "timeline": timeline, "eras": eras,
           "earthwatch": earthwatch, "extras": extras, "zoom": zoom, "challenges": challenges, "criteria": criteria, "students": students,
           "foam": foam, "postcard": postcard, "safe": safe, "launch": launch, "logbook": logbook}
