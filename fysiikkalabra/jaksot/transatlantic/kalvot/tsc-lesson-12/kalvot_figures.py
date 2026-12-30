"""Pictures of the slide deck of TSC Lesson 12 (work queue 120.2): new drawings of what the lesson page says.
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


def title_fig():
    return svg(900, 420, "Two versions of a cup, one with a wrap and lid, and an arrow between them.", cup(130, 90, None), arrow(360, 230, 540, 230), cup(620, 90, MINT))


def cup(x, y, wrap):
    out = path(f"M{x},{y} L{x + 30},{y + 260} H{x + 130} L{x + 160},{y} Z", PALE, NAVY, 7)
    if wrap: out += path(f"M{x + 8},{y + 70} L{x + 22},{y + 200} H{x + 138} L{x + 152},{y + 70} Z", wrap, NAVY, 5) + box(x - 8, y - 30, 176, 40, LEMON, NAVY, 8, 5)
    return out


def versions():
    return svg(1100, 370, "A prototype marked version 1 and an unknown version 2.", cup(180, 30, None), t(260, 330, "version 1", 54, 340, True, NAVY), arrow(440, 160, 640, 160),
               box(720, 30, 220, 260, PAPER, NAVY, 30, 6), t(830, 160, "?", 150, 160, True, NAVY), t(830, 330, "version 2", 54, 340, True, NAVY))


def loop():
    out = []
    for i, (n, fill) in enumerate((("test", PALE), ("evidence", LEMON), ("change one", PINK), ("test again", MINT))):
        x = 20 + i * 300
        out += [box(x, 30, 260, 150, fill, NAVY, 20, 6), t(x + 130, 105, n, 40, 255, True, NAVY)]
        if i < 3: out.append(arrow(x + 264, 105, x + 296, 105, NAVY, 7))
    out += [path("M1050,190 C1050,330 150,330 150,200", stroke=NAVY, width=8), path("M126,232 L150,198 L174,232", stroke=NAVY, width=8), t(600, 320, "repeat", 48, 300)]
    return svg(1220, 370, "A loop: test, read the evidence, change one thing, test again, and repeat.", *out)


def bubbles():
    out = []
    for i, (n, fill) in enumerate((("“Same amount of water?”", PALE), ("“The lid came off.”", LEMON), ("“It looks bad.”", PINK), ("“Use a bigger battery.”", MINT))):
        x, y = 20 + (i % 2) * 600, 20 + (i // 2) * 165
        out += [box(x, y, 560, 130, fill, NAVY, 40, 6), t(x + 280, y + 65, n, 44, 540)]
    return svg(1200, 340, "Four comments: same amount of water, the lid came off, it looks bad and use a bigger battery.", *out)


def weak():
    out = [note(30, 20, 540, 560, SAND), t(190, 80, "weakness", 40, 280, True, NAVY), t(440, 80, "evidence", 40, 230, True, NAVY), line(50, 130, 550, 130, NAVY, 6)]
    for i in range(4):
        y = 200 + i * 100
        out += [line(60, y, 290, y, GREY, 10), line(340, y, 540, y, GREY, 10), line(50, y + 50, 550, y + 50, GREY, 3)]
    out.append(line(315, 40, 315, 560, GREY, 3))
    return svg(600, 600, "An empty table with the columns weakness and evidence.", *out)


def cups():
    return svg(1220, 370, "A plain cup and a cup with a wrap and a lid.", cup(200, 50, None), arrow(470, 180, 650, 180), cup(760, 50, PINK), t(1070, 130, "new lid", 46, 200),
               t(1070, 230, "+ wrap", 46, 200), t(560, 130, "?", 100, 100, True, NAVY))


def think():
    return svg(900, 340, "A prototype cup with a thought bubble holding a question mark.", cup(100, 40, None), circle(630, 140, 115, PALE, NAVY, 7), t(630, 140, "?", 140, 150, True, NAVY),
               circle(440, 210, 28, PALE, NAVY, 5), circle(360, 245, 16, PALE, NAVY, 5))


def safety():
    face = path("M250,40 L440,370 H60 Z", LEMON, NAVY, 14) + line(250, 150, 250, 270, NAVY, 26) + circle(250, 320, 16, NAVY, NAVY)
    return svg(500, 560, "A warning triangle and the text at most 5 volts.", face, t(250, 450, "at most 5 V", 66, 460, True, NAVY))


def same():
    out = []
    for x, name in ((60, "version 1"), (640, "version 2")):
        out += [box(x, 20, 500, 340, "none", NAVY, 20, 6), cup(x + 60, 70, None if name == "version 1" else MINT), box(x + 290, 70, 46, 170, PAPER, INK, 23, 5),
                circle(x + 313, 250, 34, PINK, INK, 5), line(x + 313, 225, x + 313, 130, RED, 20), t(x + 420, 140, "5 ×", 54, 130, True, NAVY), t(x + 250, 420, name, 46, 300, True, NAVY)]
    return svg(1200, 460, "Two identical test set-ups with a thermometer and five tries, for version 1 and version 2.", *out)


def stopwatch():
    return svg(500, 500, "A stopwatch.", box(215, 20, 70, 60, GREY, r=8), circle(250, 280, 200, PAPER, NAVY, 12), line(250, 100, 250, 125, INK, 8),
               line(250, 280, 340, 170, RED, 12), circle(250, 280, 18, INK), t(250, 380, "Δx = ?", 62, 300, True, NAVY))


def stopwatch2():
    return svg(500, 500, "A stopwatch.", box(215, 20, 70, 60, GREY, r=8), circle(250, 280, 200, PAPER, NAVY, 12), line(250, 100, 250, 125, INK, 8),
               line(250, 280, 330, 380, RED, 12), circle(250, 280, 18, INK), t(250, 200, "?", 110, 140, True, NAVY))


def ba():
    X = lambda v: 260 + (v - 12.5) * 300
    out = []
    for p, (name, before, after) in enumerate((("A", (14.6, 14.8, 15.0, 15.2, 15.4), (12.7, 12.9, 13.0, 13.1, 13.3)), ("B", (14.6, 14.8, 15.0, 15.2, 15.4), (14.3, 14.5, 14.7, 14.9, 15.1)))):
        y = p * 230
        out += [t(60, y + 100, name, 60, 80, True, NAVY)]
        for k, (row, vals, col) in enumerate((("before", before, BLUE), ("after", after, ORANGE))):
            yy = y + 60 + k * 80
            out.append(t(170, yy, row, 40, 140))
            for v in vals:
                out.append(circle(X(v), yy, 18, col, NAVY, 4) if k == 0 else box(X(v) - 17, yy - 17, 34, 34, col, NAVY, 4, 4))
            mean = sum(vals) / 5
            out.append(line(X(mean), yy - 38, X(mean), yy + 38, NAVY, 5, ' stroke-dasharray="10 8"'))
    out.append(line(X(12.5), 440, X(15.5), 440, INK, 6))
    for v in (13, 14, 15):
        out += [line(X(v), 432, X(v), 452, INK, 5), t(X(v), 490, str(v), 42, 100)]
    out.append(t(X(15.5) + 140, 440, "time (s)", 40, 170))
    return svg(1400, 525, "Two panels on a time axis. In panel A the five readings before lie from 14.6 to 15.4 seconds and after from 12.7 to 13.3, so they do not overlap. In panel B the after readings lie from 14.3 to 15.1 and overlap the before readings. Dashed lines mark the means.", *out)


def ranges():
    out = [t(100, 60, "before", 46, 180, True, NAVY), t(100, 180, "after", 46, 180, True, NAVY)]
    for y, lo, col in ((60, 230, BLUE), (180, 360, ORANGE)):
        out.append(path(f"M{lo},{y - 30} v60 M{lo},{y} h200 M{lo + 200},{y - 30} v60", stroke=col, width=12))
    out.append(t(300, 330, "overlap?", 70, 400, True, NAVY))
    return svg(600, 400, "Two ranges, before and after, that overlap, with a question.", *out)


def table():
    rows = ("what is different", "readings", "mean and range", "change in the mean", "pass criterion", "failures, trade-off")
    out = [box(20, 20, 1180, 400, "none", NAVY, 14, 5), line(20, 80, 1200, 80, NAVY, 4), line(480, 20, 480, 420, GREY, 3), line(840, 20, 840, 420, GREY, 3),
           t(660, 50, "version 1", 40, 340, True, NAVY), t(1020, 50, "version 2", 40, 340, True, NAVY)]
    for i, name in enumerate(rows):
        y = 110 + i * 56
        out.append(t(250, y, name, 36, 450))
        if i: out.append(line(30, y - 28, 1190, y - 28, GREY, 2))
    return svg(1220, 440, "An empty before and after table with the rows: what is different, readings, mean and range, change in the mean, pass criterion, failures and trade-off.", *out)


def camera():
    out = [box(80, 90, 300, 220, GREY, NAVY, 24, 7), box(150, 60, 110, 40, GREY, NAVY, 8, 6), circle(230, 200, 75, PALE, NAVY, 8), arrow(440, 200, 620, 200), cup(720, 80, MINT),
           box(690, 50, 220, 320, "none", NAVY, 18, 6)]
    return svg(1000, 400, "A camera taking a picture of an object only.", *out)


def logbook():
    return svg(600, 520, "An open notebook with two cups and lines of writing.", note(40, 30, 520, 460), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), box(170, 80, 80, 100, PALE, NAVY, 6, 5), arrow(285, 130, 385, 130), box(410, 80, 80, 100, MINT, NAVY, 6, 5),
               lines(160, 520, (260, 320, 380, 440)))


FIGURES = {"title": title_fig, "versions": versions, "loop": loop, "bubbles": bubbles, "weak": weak, "cups": cups, "think": think, "safety": safety, "same": same,
           "stopwatch": stopwatch, "stopwatch2": stopwatch2, "ba": ba, "ranges": ranges, "table": table, "camera": camera, "logbook": logbook}
