"""Pictures of the slide deck of TSC Lesson 4 (work queue 120.2): the lesson page's two drawings, read as they are, and new
drawings of what the page says in words. No people are drawn."""
import html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-04.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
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


def puzzle():
    return svg(900, 380, "Two puzzle pieces that fit together.",
               path("M60,60 L420,60 L420,150 C480,130 510,160 510,190 C510,220 480,250 420,230 L420,320 L60,320 Z", PINK, NAVY, 8),
               path("M440,60 L840,60 L840,320 L440,320 L440,250 C500,270 532,230 532,190 C532,150 500,110 440,130 Z", "#cfe3f5", NAVY, 8))


def schools():
    return svg(1200, 380, "Two school buildings, ours and the partner school, with a question mark over the partner school.",
               school(230, 150, PINK), t(230, 345, "your school", 40, 340, True, NAVY), school(970, 150, "#cfe3f5"), t(970, 345, "partner school", 40, 360, True, NAVY),
               t(600, 170, "?", 150, 160, True, NAVY), line(390, 260, 810, 260, NAVY, 5, ' stroke-dasharray="14 10"'))


def workshops():
    out = cards((("Ahjo (Finland)",), ("The Garage (US idea)",)), w=690, h=420, gap=60)
    for x, words in ((20, ("measure, build, test,", "find what fails, improve")), (770, ("invent, build, test, present;", "the teacher asks questions"))):
        out += [t(x + 345, 250, words[0], 36, 670), t(x + 345, 300, words[1], 36, 670)]
    out += [box(150, 90, 240, 50, "#ffd43b", r=6), "".join(line(170 + 25 * k, 90, 170 + 25 * k, 115, width=3) for k in range(9)),
            box(450, 60, 90, 110, "#cfe8f7", r=8), path("M620,70 L690,150", width=22, stroke="#8a6d4b"), path("M590,95 L645,45 L680,80", GREY, width=6)]
    out += [circle(1000, 105, 55, "#ffd43b"), box(975, 160, 50, 28, GREY, r=4), path("M1190,90 L1260,60 L1330,90 L1330,160 L1260,190 L1190,160 Z", "#d8efd3"),
            line(1260, 120, 1260, 190), path("M1190,90 L1260,120 L1330,90")]
    return svg(1470, 460, "Two workshops. Ahjo in Finland: students measure, build, test, find what fails and improve it. The Garage, an idea from the United States: "
               "students invent, build, test and present, and the teacher guides by asking questions.", *out)


def tips():
    out = cards((("ask, then check",), ("say it plainly",), ("write both times",), ("ask how it works",)), w=340, h=340, gap=30, size=34)
    out += [path("M90,70 h200 a20,20 0 0 1 20,20 v80 a20,20 0 0 1 -20,20 h-130 l-40,35 v-35 h-30 a20,20 0 0 1 -20,-20 v-80 a20,20 0 0 1 20,-20 Z", PAPER), t(190, 130, "?", 80, 80, True, NAVY),
            box(440, 80, 220, 130, PAPER), "".join(line(465, y, 635, y, GREY, 8) for y in (115, 145, 175)),
            circle(880, 140, 70, PAPER), line(880, 140, 880, 90, width=7), line(880, 140, 915, 155, width=7), circle(1020, 140, 45, PINK), line(1020, 140, 1020, 112), line(1020, 140, 1040, 140)]
    out += [f'<g transform="translate(1290,140) scale(.6) translate(-1290,-150)">{school(1290, 150, "#d8efd3")}</g>']
    return svg(1510, 380, "Four tips: ask and then check what was meant; say it plainly, without idioms; write both clock times; ask how the other school works.", *out)


def bubbles():
    frames = (("Ask", "Could you tell me more about …?"), ("Suggest", "What about …? We could …"), ("Disagree politely", "I see your point, but …"), ("Decide", "So we decide to …"))
    out = []
    for i, (name, s) in enumerate(frames):
        x, y = 20 + (i % 2) * 750, 20 + (i // 2) * 220
        fill = ("#cfe3f5", PINK, "#d8efd3", "#fff3bf")[i]
        out += [path(f"M{x},{y} h700 v150 h-600 l-60,40 v-40 h-40 Z", fill, NAVY, 5), t(x + 350, y + 45, name, 34, 660, True, NAVY), t(x + 350, y + 105, f"“{s}”", 38, 690)]
    return svg(1500, 450, "Four speech bubbles with sentence frames: ask, suggest, disagree politely, decide.", *out)


def message():
    return svg(1100, 300, "A message from a partner team: Hi! Let's touch base soon and get the ball rolling. It will be a piece of cake. Cheers!",
               path("M40,30 h1020 v210 h-920 l-70,45 v-45 h-30 Z", PAPER, NAVY, 6), t(550, 80, "“Hi! Let’s touch base soon", 40, 1000), t(550, 140, "and get the ball rolling.", 40, 1000),
               t(550, 200, "It will be a piece of cake. Cheers!”", 40, 1000))


def card():
    rows = ("first name or nickname, town", "what you like and do well", "the topic you want to work on", "two questions for your partners")
    out = [box(10, 10, 880, 520, PAPER, NAVY, 26, 8)]
    for i, s in enumerate(rows):
        y = 90 + i * 118
        out += [circle(75, y, 34, PINK, NAVY), t(75, y, str(i + 1), 38, 60, True, NAVY), t(495, y, s, 34, 760), line(135, y + 45, 850, y + 45, GREY, 3)]
    return svg(900, 540, "An introduction card with four lines: first name or nickname and town; one thing you like and one you are good at; the topic you want to work on; two questions.", *out)


def ways():
    out = cards((("A · live", "a video call"), ("B · asynchronous", "a shared document"), ("C · local", "a team in your class")), w=440, h=360, size=36)
    out += [box(120, 60, 240, 150, "#cfe3f5"), box(135, 75, 100, 120, PINK, r=6), box(245, 75, 100, 120, "#d8efd3", r=6), line(240, 210, 240, 235, width=8), line(200, 238, 280, 238, width=8)]
    out += [box(640, 55, 160, 190, PAPER, r=8), "".join(line(665, y, 775, y, GREY, 7) for y in (95, 125, 155)),
            path("M760,180 h110 v55 h-75 l-25,22 v-22 h-10 Z", PINK)]
    out += [box(1070, 130, 270, 30, "#8a6d4b", r=4), line(1090, 160, 1090, 225, width=10), line(1320, 160, 1320, 225, width=10), box(1100, 80, 80, 50, PINK), box(1230, 80, 80, 50, "#cfe3f5")]
    return svg(1440, 400, "Three ways to meet: live in a video call; asynchronous, with a shared document; local, with a team in your own class.", *out)


def letters():
    out = []
    for i, (n, col) in enumerate((("A", PINK), ("B", "#cfe3f5"), ("C", "#d8efd3"))):
        x = 40 + i * 300
        out += [box(x, 20, 210, 180, col), t(x + 105, 110, n, 80, 100, True, NAVY)]
    return svg(900, 220, "Three research questions marked A, B and C.", *out)


def checks():
    out = cards((("Can we", "measure it?"), ("Same method in", "both places?"), ("Do we have", "the items?")), w=440, h=340, size=40)
    out += [box(90, 90, 300, 70, "#ffd43b", r=6), "".join(line(110 + 30 * k, 90, 110 + 30 * k, 125, width=4) for k in range(10)),
            f'<g transform="translate(720,120) scale(.55)">{school(-150, 0, PINK)}{school(150, 0, "#cfe3f5")}</g>',
            box(1070, 80, 240, 140, PAPER, r=10), path("M1100,150 L1140,190 L1280,100", stroke=GREEN, width=18)]
    return svg(1440, 380, "Three checks for each idea: can we measure it, can both schools use the same method, do we have the items?", *out)


def roles():
    names = (("editor-in-chief", "plan, deadlines"), ("section editor", "one category"), ("fact-checker", "checks sources"),
             ("illustrator", "figures, credits"), ("copy editor", "clear English"), ("peer reviewer", "gives feedback"))
    out = []
    for i, (n, what) in enumerate(names):
        x, y = 20 + (i % 3) * 480, 20 + (i // 3) * 230
        out += [box(x, y, 440, 210), t(x + 220, y + 120, n, 40, 420, True, NAVY), t(x + 220, y + 172, what, 36, 420)]
    out += [box(210, 40, 60, 50, PINK, r=6), path("M690,75 L720,45 L750,75 Z", "#cfe3f5"), circle(1180, 62, 24, PAPER), line(1198, 80, 1222, 100, width=8),
            path("M210,305 L260,255 L275,270 L225,320 L205,325 Z", "#ffd43b"), path("M680,290 l25,25 l50,-55", stroke=GREEN, width=12),
            path("M1145,265 h90 v40 h-55 l-20,20 v-20 h-15 Z", PINK)]
    return svg(1440, 480, "Six editorial roles: editor-in-chief keeps the plan and deadlines; section editor looks after one category; fact-checker checks sources; "
               "illustrator makes figures with credits; copy editor keeps the English clear; peer reviewer gives feedback.", *out)


def books():
    names = (("A · Verne", "From the Earth to the Moon"), ("B · Lovell and Kluger", "Apollo 13"), ("C · Weir", "The Martian"))
    out = []
    for i, ((a, b), col) in enumerate(zip(names, ("#8a6d4b", BLUE, ORANGE))):
        x = 20 + i * 480
        out += [box(x + 100, 20, 240, 250, col, r=10), line(x + 130, 20, x + 130, 270, PAPER, 6), t(x + 220, 315, a, 38, 460, True, NAVY), t(x + 220, 365, b, 34, 470)]
    return svg(1460, 390, "Three books: A, Verne, From the Earth to the Moon; B, Lovell and Kluger, Apollo 13; C, Weir, The Martian.", *out)


def plan():
    out = cards((("a testable", "question"), ("a method", "in three steps"), ("who needs", "the answer"), ("who does", "what")), w=340, h=340, gap=30, size=36)
    out += [t(190, 130, "?", 130, 120, True, NAVY), "".join(circle(470, y, 16, PINK) + line(505, y, 640, y, width=8) for y in (90, 140, 190)),
            circle(930, 135, 75, PAPER, NAVY, 6), circle(930, 135, 45, PINK, NAVY, 6), circle(930, 135, 14, NAVY, NAVY),
            box(1200, 70, 180, 150, PAPER, r=8), "".join(box(1220, y, 40, 30, c, r=4) + line(1280, y + 15, 1360, y + 15, GREY, 7) for y, c in ((85, PINK), (130, "#cfe3f5"), (175, "#d8efd3")))]
    return svg(1500, 380, "A first plan has four parts: a testable question, a method in three steps, who needs the answer, and who does what.", *out)


def letter():
    return svg(600, 420, "An envelope from one side of the Atlantic to the other.", box(60, 100, 480, 270, PAPER, NAVY, 12, 8),
               path("M60,110 L300,260 L540,110", stroke=NAVY, width=8), path("M120,70 Q300,0 480,70", stroke=NAVY, width=6), path("M480,70 L440,68 M480,70 L462,36", stroke=NAVY, width=6))


FIGURES = {"team": page("fig-team"), "time": page("fig-time"), "puzzle": puzzle, "schools": schools, "workshops": workshops, "tips": tips,
           "bubbles": bubbles, "message": message, "card": card, "ways": ways, "letters": letters, "checks": checks, "roles": roles,
           "books": books, "plan": plan, "letter": letter}
