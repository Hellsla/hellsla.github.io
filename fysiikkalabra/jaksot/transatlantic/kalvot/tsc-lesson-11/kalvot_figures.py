"""Pictures of the slide deck of TSC Lesson 11 (work queue 120.2): new drawings of what the lesson page says.
No people are drawn."""
import html


INK, NAVY, PINK, BLUE, GREEN, GREY, PAPER, ORANGE, RED = "#1f2933", "#012169", "#FCA5C7", "#2f74b5", "#5c9a5c", "#a7a9ad", "#fffdf6", "#c96a3a", "#c92a2a"
PALE, LEMON, MINT, SAND = "#cfe3f5", "#fff3bf", "#d8efd3", "#f3e9c6"


def svg(w, h, label, *body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">{"".join(body)}</svg>'


def t(x, y, s, size=40, w=360, bold=False, colour=INK):
    """A centred line of text."""
    return (f'<foreignObject x="{x - w / 2}" y="{y - size}" width="{w}" height="{2 * size}" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
            f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;font-weight:{700 if bold else 400};color:{colour};white-space:nowrap">{html.escape(s, quote=False)}</div></foreignObject>')


def line(x0, y0, x1, y1, colour=INK, width=5, extra=""):
    return f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{extra}/>'


def box(x, y, w, h, fill=PAPER, stroke=INK, r=16, width=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def circle(x, y, r, fill, stroke=INK, width=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def path(d, fill="none", stroke=INK, width=5):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def arrow(x0, y0, x1, y1, colour=NAVY, width=8):
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    h = "".join(f" M{x1},{y1} L{x1 - 26 * math.cos(a + d):.0f},{y1 - 26 * math.sin(a + d):.0f}" for d in (0.5, -0.5))
    return path(f"M{x0},{y0} L{x1},{y1}{h}", stroke=colour, width=width)


def lines(x0, x1, ys, colour=GREY):
    return "".join(line(x0, y, x1, y, colour, 9) for y in ys)


def note(x, y, w, h, fill=SAND):
    """A page with a navy frame."""
    return box(x, y, w, h, fill, NAVY, 20, 8)


def device(x, y):
    return box(x, y, 180, 130, PALE, NAVY, 20, 6) + circle(x + 55, y + 65, 30, PINK, NAVY, 5) + lines(x + 100, x + 155, (y + 45, y + 85))


def title_fig():
    return svg(900, 420, "A device in the middle and seven small boxes around it.", device(360, 145),
               "".join(box(x, y, 130, 90, c, NAVY, 14, 6) for x, y, c in ((60, 40, LEMON), (385, 20, PINK), (710, 40, MINT), (60, 290, MINT), (385, 310, LEMON), (710, 290, PINK))))


def who():
    return svg(1100, 340, "A device with question marks around it.", device(460, 105), t(240, 170, "who?", 80, 320, True, NAVY), t(880, 170, "why?", 80, 320, True, NAVY))


def spin():
    out = [path("M120,330 V150 Q120,80 180,40 Q240,80 240,150 V330 Z", PALE, NAVY, 7), path("M120,260 L70,340 h50 z M240,260 l50,80 h-50 z", PINK, NAVY, 6),
           t(180, 390, "space", 52, 300, True, NAVY), arrow(360, 200, 700, 200, NAVY, 14), path("M780,330 V180 L920,70 L1060,180 V330 Z", MINT, NAVY, 7),
           box(885, 240, 70, 90, LEMON, NAVY, 4, 5), t(920, 390, "Earth", 52, 300, True, NAVY)]
    return svg(1150, 430, "A rocket and an arrow to a house: technology from space used on Earth.", *out)


def two():
    out = []
    for x, a, b, fill in ((20, "Mars technology", "water and fuel", PINK), (620, "picture method", "satellite images", PALE)):
        out += [box(x, 20, 560, 250, fill, NAVY, 20, 6), t(x + 280, 100, a, 54, 540, True, NAVY), t(x + 280, 190, b, 46, 540)]
    return svg(1200, 290, "Two cards: Mars technology for water and fuel, and a picture method for satellite images.", *out)


def pay():
    out = [box(150, 20, 300, 130, PALE, NAVY, 24, 7), t(300, 85, "user", 64, 280, True, NAVY),
           box(100, 280, 400, 130, MINT, NAVY, 24, 7), t(300, 345, "solution", 64, 340, True, NAVY),
           box(100, 540, 400, 130, LEMON, NAVY, 24, 7), t(300, 605, "customer", 64, 340, True, NAVY),
           arrow(220, 160, 220, 270, NAVY, 10), t(360, 215, "uses", 54, 200),
           arrow(220, 530, 220, 420, NAVY, 10), t(385, 475, "pays for", 54, 250)]
    return svg(600, 690, "Three boxes: the user uses the solution and the customer pays for it.", *out)


def greenhouse():
    out = [path("M80,330 V160 L300,50 L520,160 V330 Z", "none", NAVY, 8), line(300, 50, 300, 330, GREY, 6), line(80, 330, 520, 330, NAVY, 8)]
    for x in (170, 240, 380, 450):
        out += [line(x, 330, x, 270, GREEN, 9), circle(x - 18, 265, 18, MINT, GREEN, 5), circle(x + 18, 250, 18, MINT, GREEN, 5)]
    out += [box(740, 40, 70, 250, PAPER, NAVY, 35, 6), circle(775, 310, 52, PALE, NAVY, 6), line(775, 280, 775, 200, BLUE, 30), t(990, 170, "cold night", 54, 340, True, NAVY)]
    return svg(1200, 380, "A greenhouse with plants and a thermometer showing a cold night.", *out)


def kinds():
    out = []
    for i, (a, b, fill) in enumerate((("company says", "only the company", LEMON), ("confirmed", "outside source", MINT), ("measured", "a method to repeat", PALE))):
        x = 20 + i * 400
        out += [box(x, 20, 360, 230, fill, NAVY, 20, 6), t(x + 180, 90, a, 46, 350, True, NAVY), t(x + 180, 180, b, 36, 350)]
    return svg(1220, 270, "Three kinds of statement: company says, confirmed by an independent source, and measured with a repeatable method.", *out)


def canvas():
    names = ("problem", "user", "solution", "evidence", "costs", "limits", "next step")
    out = []
    for i, n in enumerate(names):
        x, y = (20 + i * 300, 20) if i < 4 else (170 + (i - 4) * 300, 200)
        out += [box(x, y, 270, 150, (PALE, LEMON, PINK, MINT)[i % 4], NAVY, 18, 5), t(x + 135, y + 45, str(i + 1), 40, 100, True, NAVY), t(x + 135, y + 107, n, 44, 260)]
    return svg(1210, 370, "The seven boxes of the Innovation Canvas: problem, user, solution, scientific evidence, costs, limitations and next step.", *out)


def think():
    return svg(900, 340, "A device with a thought bubble holding a question mark.", device(100, 150), circle(630, 140, 115, PALE, NAVY, 7), t(630, 140, "?", 140, 150, True, NAVY),
               circle(440, 210, 28, PALE, NAVY, 5), circle(360, 245, 16, PALE, NAVY, 5))


def bubbles():
    out = [path("M40,40 H480 a40,40 0 0 1 40,40 V200 a40,40 0 0 1 -40,40 H200 l-60,60 v-60 H40 a40,40 0 0 1 -30,-40 V80 a40,40 0 0 1 30,-40 z", PALE, NAVY, 7),
           t(270, 140, "Would you use it?", 46, 480, True, NAVY), path("M110,330 H540 a40,40 0 0 1 40,40 V490 a40,40 0 0 1 -40,40 H500 v60 l-60,-60 H110 a40,40 0 0 1 -40,-40 V370 a40,40 0 0 1 40,-40 z", LEMON, NAVY, 7),
           t(325, 430, "What would stop you?", 44, 500, True, NAVY)]
    return svg(600, 610, "Two speech bubbles with the questions: would you use it, and what would stop you.", *out)


def impact():
    out = []
    for i, (n, fill) in enumerate((("user", PALE), ("others", LEMON), ("materials", PINK), ("end of life", MINT))):
        x = 20 + i * 300
        out += [box(x, 20, 270, 200, fill, NAVY, 20, 6), t(x + 135, 90, "?", 90, 120, True, NAVY), t(x + 135, 175, n, 36, 270)]
    return svg(1220, 240, "Four cards: the user, others affected, material and energy, and the end of life of the device.", *out)


def parts():
    rows = (("board", "12.00"), ("temperature sensor", "3.50"), ("wires", "2.00"), ("USB cable", "2.50"), ("box", "1.00"))
    out = [box(10, 20, 640, 500, "none", NAVY, 14, 6), line(10, 100, 650, 100, NAVY, 5), t(235, 62, "part", 44, 300, True, NAVY), t(565, 62, "EUR", 44, 140, True, NAVY)]
    for i, (a, b) in enumerate(rows):
        y = 150 + i * 80
        out += [t(235, y, a, 40, 420), t(565, y, b, 40, 140)]
    return svg(660, 540, "A table of five parts and their made-up prices in euros: board 12.00, temperature sensor 3.50, wires 2.00, USB cable 2.50 and box 1.00.", *out)


def five():
    out = []
    for i, n in enumerate(("problem", "solution", "evidence", "cost", "benefit")):
        x = 20 + i * 248
        out += [box(x, 40, 200, 150, (PALE, LEMON, PINK, MINT, PALE)[i], NAVY, 18, 5), t(x + 100, 115, n, 40, 190, True, NAVY)]
        if i < 4: out.append(arrow(x + 204, 115, x + 244, 115, NAVY, 6))
    out.append(t(610, 250, "about 60 s", 48, 500, True, NAVY))
    return svg(1220, 290, "Five parts of a pitch in order: problem, solution, evidence, cost and benefit, about 60 seconds.", *out)


def three():
    out = []
    for i, (n, fill) in enumerate((("who?", PALE), ("it works?", LEMON), ("what cost?", PINK))):
        x = 20 + i * 400
        out += [box(x, 30, 360, 190, fill, NAVY, 40, 7), t(x + 180, 125, n, 44, 350, True, NAVY)]
    return svg(1220, 250, "Three questions: who needs this, how do you know it works and what does it cost.", *out)


def receipt():
    out = [note(60, 20, 400, 540), lines(110, 410, (110, 190, 270)), line(100, 340, 420, 340, NAVY, 6), t(260, 440, "C = ?", 90, 360, True, NAVY)]
    return svg(520, 580, "A bill with an unknown total.", *out)


def logbook():
    return svg(600, 520, "An open notebook with a user, a problem and lines of writing.", note(40, 30, 520, 460), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), box(170, 90, 90, 90, PALE, NAVY, 6, 5), arrow(280, 135, 370, 135),
               circle(440, 135, 50, PINK, NAVY, 5), lines(160, 520, (260, 320, 380, 440)))


FIGURES = {"title": title_fig, "who": who, "spin": spin, "two": two, "pay": pay, "greenhouse": greenhouse, "kinds": kinds, "canvas": canvas, "think": think,
           "bubbles": bubbles, "impact": impact, "parts": parts, "five": five, "three": three, "receipt": receipt, "logbook": logbook}
