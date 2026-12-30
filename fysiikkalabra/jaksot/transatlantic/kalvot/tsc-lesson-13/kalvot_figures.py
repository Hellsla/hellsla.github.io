"""Pictures of the slide deck of TSC Lesson 13 (work queue 120.2): new drawings of what the lesson page says.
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
    return note(x, y, w, h, fill) + lines(x + 50, x + w - 50, tuple(range(y + 90, y + h - 30, 55)))


def title_fig():
    return svg(900, 420, "A page of writing and a page with a small graph.", doc(100, 30, 300, 360), note(520, 30, 300, 360, PALE), path("M570,100 v200 h200", stroke=INK, width=8),
               box(600, 160, 60, 140, PINK, NAVY, 4, 5), box(690, 220, 60, 80, MINT, NAVY, 4, 5))


def page():
    return svg(1100, 340, "A page of writing with a question mark.", doc(280, 10, 320, 320), t(820, 170, "?", 190, 180, True, NAVY))


def cel():
    out = []
    for i, (n, fill) in enumerate((("claim", PALE), ("evidence", LEMON), ("limit", PINK))):
        x = 60 + i * 390
        out += [box(x, 30, 290, 150, fill, NAVY, 20, 6), t(x + 145, 105, n, 56, 280, True, NAVY)]
        if i < 2: out.append(arrow(x + 298, 105, x + 382, 105))
    return svg(1200, 220, "Three boxes in a row: claim, evidence and limit.", *out)


def clever():
    return svg(1100, 320, "A thermometer and a question whether it can check an opinion.", box(160, 30, 90, 220, PAPER, INK, 40, 6), circle(205, 260, 55, PINK, INK, 6),
               line(205, 235, 205, 110, RED, 30), t(500, 160, "?", 180, 180, True, NAVY), box(700, 80, 300, 160, LEMON, NAVY, 40, 7), t(850, 160, "clever?", 70, 290, True, NAVY))


def careful():
    out = []
    for x, word, ok_ in ((30, "suggests", True), (340, "shows", True), (680, "proves", False), (990, "always", False)):
        out.append(box(x, 90, 280, 140, MINT if ok_ else LEMON))
        out.append(t(x + 140, 160, word, 54, 260, True, NAVY))
        out.append(path(f"M{x + 115},45 l18,20 l38,-42", stroke=GREEN, width=14) if ok_ else path(f"M{x + 120},22 l42,42 M{x + 162},22 l-42,42", stroke=RED, width=14))
    return svg(1300, 250, "The words suggests and shows marked with a tick, proves and always marked with a cross.", *out)


def kinds():
    out = []
    for x, head, fill in ((20, "report", PALE), (620, "article", LEMON)):
        out += [note(x, 20, 520, 330, fill), t(x + 260, 90, head, 54, 500, True, NAVY)]
    out += [lines(70, 500, (160, 200, 240, 280, 320)), lines(680, 1080, (180, 270))]
    return svg(1180, 370, "A report with many lines and an article with a few.", *out)


def scaffold():
    names = ("title", "introduction", "question", "methods", "results", "discussion", "conclusion", "references")
    out = []
    for i, n in enumerate(names):
        x, y = 20 + (i % 4) * 300, 20 + (i // 4) * 165
        out += [box(x, y, 270, 135, (PALE, LEMON, PINK, MINT)[(i + i // 4) % 4], NAVY, 18, 5), t(x + 135, y + 68, n, 39, 260, True, NAVY)]
    return svg(1210, 340, "Eight tiles: title, introduction, research question, methods, results, discussion, conclusion and references.", *out)


def cup(x, y, wrap):
    out = path(f"M{x},{y} L{x + 30},{y + 240} H{x + 130} L{x + 160},{y} Z", PALE, NAVY, 7)
    if wrap: out += path(f"M{x + 8},{y + 60} L{x + 22},{y + 180} H{x + 138} L{x + 152},{y + 60} Z", PINK, NAVY, 5)
    return out


def cups():
    return svg(1100, 370, "A bare cup and a wrapped cup.", cup(250, 30, False), t(330, 330, "bare", 56, 300, True, NAVY), cup(690, 30, True), t(770, 330, "wrapped", 56, 300, True, NAVY))


def bars():
    Y = lambda v: 440 - v * 22
    out = [line(170, 440, 900, 440, INK, 6), line(170, 440, 170, 50, INK, 6)]
    for v in (0, 5, 10, 15):
        out += [line(156, Y(v), 170, Y(v), INK, 5), t(110, Y(v), str(v), 36, 80)]
    for x, v, n, c in ((300, 13.5, "bare cup", BLUE), (600, 7.8, "wrapped cup", PINK)):
        out += [box(x, Y(v), 160, 440 - Y(v), c, NAVY, 6, 5), t(x + 80, Y(v) - 30, str(v), 40, 180, True, NAVY), t(x + 80, 485, n, 38, 270)]
    out.append(t(360, 0, "temperature drop (K)", 38, 460, True))
    return svg(1000, 520, "A bar graph of the temperature drop in 20 minutes, from 0 to 15 kelvin: the bare cup 13.5 and the wrapped cup 7.8. Example values.", *out)


def window():
    out = [box(640, 20, 420, 290, PALE, NAVY, 10, 8), line(850, 20, 850, 310, NAVY, 8), line(640, 165, 1060, 165, NAVY, 8), circle(720, 80, 40, "#ffd43b", ORANGE, 7)]
    return svg(1100, 340, "A cup beside a window with the sun.", cup(330, 70, False), *out)


def card():
    out = [note(30, 20, 540, 470)]
    for i, n in enumerate(("organisation", "title", "year", "link", "date read")):
        y = 100 + i * 80
        out += [circle(100, y, 16, PINK, NAVY, 4), t(330, y, n, 46, 380)]
    return svg(600, 510, "A reference card with organisation, title, year, link and date read.", *out)


def parts():
    out = []
    for i, n in enumerate(("title, intro", "question, methods", "results", "discussion, limit", "conclusion, sources")):
        y = 20 + i * 108
        out += [box(30, y, 540, 90, (PALE, LEMON, PINK, MINT, PALE)[i], NAVY, 18, 5), t(80, y + 45, "ABCDE"[i], 46, 60, True, NAVY), t(340, y + 45, n, 42, 440)]
    return svg(600, 560, "Five parts A to E of the team article: title and introduction, research question and methods, results, discussion and limit, conclusion and references.", *out)


def think():
    return svg(900, 340, "A page with a thought bubble holding a question mark.", doc(80, 30, 250, 280), circle(630, 140, 115, PALE, NAVY, 7), t(630, 140, "?", 140, 150, True, NAVY),
               circle(440, 210, 28, PALE, NAVY, 5), circle(360, 245, 16, PALE, NAVY, 5))


def checklist():
    out = [note(40, 20, 520, 500)]
    for i in range(4):
        y = 110 + i * 110
        out += [box(100, y - 30, 60, 60, PAPER, NAVY, 10, 6), path(f"M112,{y} l14,16 l26,-32", stroke=GREEN, width=10) if i < 2 else "", line(210, y, 500, y, GREY, 14)]
    return svg(600, 540, "A checklist with two boxes ticked and two empty.", *out)


def book():
    return svg(1100, 340, "An open book with a question mark.", path("M550,60 C450,20 300,20 200,60 V300 C300,260 450,260 550,300 C650,260 800,260 900,300 V60 C800,20 650,20 550,60 Z", SAND, NAVY, 8),
               line(550, 60, 550, 300, NAVY, 8), t(380, 170, "?", 130, 150, True, NAVY), t(730, 170, "2040", 70, 260, True, NAVY))


def two_bars():
    Y = lambda v: 440 - v * 30
    out = [line(80, 440, 520, 440, INK, 6), line(80, 440, 80, 40, INK, 6), box(130, Y(12), 140, 440 - Y(12), BLUE, NAVY, 6, 5), box(340, Y(9), 140, 440 - Y(9), PINK, NAVY, 6, 5),
           t(200, Y(12) - 40, "12 K", 46, 200, True, NAVY), t(410, Y(9) - 40, "9 K", 46, 200, True, NAVY)]
    return svg(600, 480, "Two bars of 12 kelvin and 9 kelvin.", *out)


FIGURES = {"title": title_fig, "page": page, "cel": cel, "clever": clever, "careful": careful, "kinds": kinds, "scaffold": scaffold, "cups": cups, "bars": bars,
           "window": window, "card": card, "parts": parts, "think": think, "checklist": checklist, "book": book, "two_bars": two_bars}
