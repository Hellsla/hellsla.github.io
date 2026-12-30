"""Pictures of the slide deck of TSC Lesson 15 (work queue 120.2): new drawings of what the lesson page says.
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


def doc(x, y, w, h, fill=SAND):
    return note(x, y, w, h, fill) + lines(x + 40, x + w - 40, tuple(range(y + 90, y + h - 30, 55)))


def title_fig():
    return svg(900, 420, "A magazine page with a tick beside it.", doc(180, 30, 320, 360), box(220, 60, 240, 34, PINK, NAVY, 6, 4), path("M580,220 l60,70 l140,-170", stroke=GREEN, width=30))


def magazine():
    return svg(1100, 320, "An open magazine with a question mark.", note(200, 20, 320, 280), box(240, 50, 240, 36, PINK, NAVY, 6, 4), lines(240, 480, (130, 180, 230)),
               note(540, 20, 320, 280, PALE), box(580, 60, 240, 130, MINT, NAVY, 8, 5), lines(580, 820, (240,)), t(970, 160, "?", 170, 120, True, NAVY))


def path_():
    out = []
    for i, (n, fill) in enumerate((("true?", PALE), ("clear?", LEMON), ("allowed?", PINK))):
        x = 20 + i * 340
        out += [box(x, 40, 270, 150, fill, NAVY, 20, 6), t(x + 135, 115, n, 48, 260, True, NAVY), arrow(x + 278, 115, x + 332, 115)]
    out.append(box(1040, 40, 240, 150, MINT, NAVY, 20, 6)); out.append(t(1160, 115, "ready", 52, 260, True, NAVY))
    return svg(1300, 230, "Three checks in order, true, clear and allowed, then a ready draft.", *out)


def team():
    out = []
    for i, n in enumerate(("editor-in-chief", "section editor", "fact-checker", "illustrator", "copy editor")):
        y = 20 + i * 104
        out += [box(30, y, 540, 84, (PALE, LEMON, PINK, MINT, SAND)[i], NAVY, 18, 5), t(300, y + 42, n, 42, 520, True, NAVY)]
    return svg(600, 540, "Five roles: editor-in-chief, section editor, fact-checker, illustrator and copy editor.", *out)


def think():
    return svg(900, 340, "A page with a thought bubble holding a question mark.", doc(80, 30, 250, 280), circle(630, 140, 115, PALE, NAVY, 7), t(630, 140, "?", 140, 150, True, NAVY),
               circle(440, 210, 28, PALE, NAVY, 5), circle(360, 245, 16, PALE, NAVY, 5))


def trace():
    out = []
    for x, n, fill in ((20, "test record", PALE), (415, "calculate again", LEMON), (810, "source", PINK)):
        out += [box(x, 100, 370, 150, fill, NAVY, 20, 6), t(x + 185, 175, n, 42, 350, True, NAVY), arrow(600, 20, x + 185, 90)]
    return svg(1200, 270, "A statement traced in three ways: the test record, a new calculation or a source.", *out)


def check3():
    out = []
    for i in range(3):
        y = 30 + i * 165
        out += [box(60, y, 420, 130, (PALE, LEMON, PINK)[i], NAVY, 18, 6), t(150, y + 65, "abc"[i], 64, 100, True, NAVY), t(340, y + 65, "?", 90, 120, True, NAVY)]
    return svg(540, 520, "Three statements marked a, b and c, each with a question mark.", *out)


def cup(x, y, wrap):
    out = path(f"M{x},{y} L{x + 30},{y + 220} H{x + 130} L{x + 160},{y} Z", PALE, NAVY, 7)
    if wrap: out += path(f"M{x + 8},{y + 55} L{x + 22},{y + 165} H{x + 138} L{x + 152},{y + 55} Z", PINK, NAVY, 5)
    return out


def cups():
    return svg(1100, 340, "A bare cup and a wrapped cup.", cup(250, 20, False), t(330, 300, "bare", 56, 300, True, NAVY), cup(690, 20, True), t(770, 300, "wrapped", 56, 300, True, NAVY))


def headlines():
    out = []
    for i, (lab, s) in enumerate((("A", "Wrapping is the best idea ever"), ("B", "In our test, a wrapped cup cooled less"))):
        y = 20 + i * 140
        out += [box(60, y, 1080, 115, (LEMON, PALE)[i], NAVY, 18, 6), t(130, y + 58, lab, 60, 80, True, NAVY), t(650, y + 58, s, 44, 920, True, NAVY)]
    return svg(1200, 290, "Two headlines: A, Wrapping is the best idea ever; B, In our test, a wrapped cup cooled less.", *out)


def caption():
    out = [box(30, 20, 540, 300, "none", NAVY, 12, 6), line(80, 260, 540, 260, INK, 6), line(80, 260, 80, 50, INK, 6), box(160, 90, 110, 170, BLUE, NAVY, 4, 5), box(340, 160, 110, 100, PINK, NAVY, 4, 5)]
    for i in range(4):
        y = 370 + i * 55
        out += [circle(70, y, 24, LEMON, NAVY, 4), t(70, y, str(i + 1), 30, 50, True, NAVY), line(120, y, 540, y, GREY, 12)]
    return svg(600, 570, "A bar graph with four numbered caption lines below it.", *out)


def checklist():
    out = [note(40, 20, 520, 500)]
    for i in range(4):
        y = 110 + i * 110
        out += [box(100, y - 30, 60, 60, PAPER, NAVY, 10, 6), line(210, y, 500, y, GREY, 14)]
    return svg(600, 540, "A checklist with four empty boxes.", *out)


def photo():
    out = [note(150, 20, 420, 270, PALE), path("M190,250 l110,-120 l80,80 l60,-60 l90,100", stroke=NAVY, width=9), circle(490, 90, 36, "#ffd43b", ORANGE, 6), t(760, 150, "?", 170, 140, True, NAVY)]
    return svg(900, 310, "A photograph frame with a question mark.", *out)


def bubbles():
    return svg(1100, 320, "Two speech bubbles, one with a plus and one with an arrow.", path("M100,30 h380 a30,30 0 0 1 30,30 v150 a30,30 0 0 1 -30,30 h-260 l-70,60 v-60 h-50 a30,30 0 0 1 -30,-30 v-150 a30,30 0 0 1 30,-30 z", MINT, NAVY, 8),
               t(290, 135, "+", 150, 200, True, GREEN), path("M1000,30 h-380 a30,30 0 0 0 -30,30 v150 a30,30 0 0 0 30,30 h260 l70,60 v-60 h50 a30,30 0 0 0 30,-30 v-150 a30,30 0 0 0 -30,-30 z", LEMON, NAVY, 8), arrow(810, 210, 810, 80, ORANGE, 18))


def eight():
    out = []
    for i in range(8):
        x, y = 30 + (i % 4) * 290, 20 + (i // 4) * 150
        out += [box(x, y, 260, 120, (PALE, LEMON, PINK, MINT)[(i + i // 4) % 4], NAVY, 18, 5), t(x + 130, y + 60, str(i + 1), 60, 100, True, NAVY)]
    return svg(1180, 300, "Eight numbered boxes for the eight parts of the pitch.", *out)


def words():
    return svg(1100, 320, "A long page of words and a clock with three minutes.", doc(150, 10, 300, 300), circle(720, 160, 120, PALE, NAVY, 8), line(720, 160, 720, 80, NAVY, 10), line(720, 160, 790, 200, NAVY, 10),
               t(960, 160, "3 min", 60, 200, True, NAVY))


def bars2():
    Y = lambda v: 440 - v * 36
    out = [line(80, 440, 520, 440, INK, 6), line(80, 440, 80, 40, INK, 6), box(130, Y(7.5), 140, 440 - Y(7.5), PINK, NAVY, 6, 5), box(340, Y(10), 140, 440 - Y(10), BLUE, NAVY, 6, 5),
           t(200, Y(7.5) - 40, "7.5 K", 46, 200, True, NAVY), t(410, Y(10) - 40, "10 K", 46, 200, True, NAVY)]
    return svg(600, 480, "Two bars of 7.5 kelvin and 10 kelvin.", *out)


FIGURES = {"title": title_fig, "magazine": magazine, "path": path_, "team": team, "think": think, "trace": trace, "check3": check3, "cups": cups, "headlines": headlines,
           "caption": caption, "checklist": checklist, "photo": photo, "bubbles": bubbles, "eight": eight, "words": words, "bars2": bars2}
