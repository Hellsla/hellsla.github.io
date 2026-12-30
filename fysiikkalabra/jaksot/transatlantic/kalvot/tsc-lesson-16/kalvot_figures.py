"""Pictures of the slide deck of TSC Lesson 16 (work queue 120.2): new drawings of what the lesson page says.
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


def rocket(x, y, s=1):
    return (path(f"M{x},{y} c{40 * s},{40 * s} {50 * s},{100 * s} {40 * s},{170 * s} h{-80 * s} c{-10 * s},{-70 * s} 0,{-130 * s} {40 * s},{-170 * s} z", PALE, NAVY, 7)
            + circle(x, y + 85 * s, 22 * s, LEMON, NAVY, 5) + path(f"M{x - 40 * s},{y + 130 * s} l{-35 * s},{60 * s} h{35 * s} M{x + 40 * s},{y + 130 * s} l{35 * s},{60 * s} h{-35 * s}", PINK, NAVY, 6))


def title_fig():
    return svg(900, 420, "A rocket and two speech bubbles.", rocket(450, 60, 1.4),
               box(90, 120, 220, 120, MINT, NAVY, 30, 7), lines(130, 270, (165, 200)), box(590, 190, 220, 120, LEMON, NAVY, 30, 7), lines(630, 770, (235, 270)))


def stage():
    return svg(1100, 320, "A screen with a rocket and rows of empty seats.", box(360, 10, 380, 210, PAPER, NAVY, 14, 7), rocket(550, 30, 0.95),
               *[box(x, 250, 80, 60, SAND, NAVY, 14, 6) for x in range(200, 900, 110)])


def parts():
    names = ("problem", "science", "prototype", "measured", "improved", "who", "costs", "next")
    out = []
    for i, n in enumerate(names):
        x, y = 20 + (i % 4) * 300, 20 + (i // 4) * 165
        out += [box(x, y, 270, 135, (PALE, LEMON, PINK, MINT)[(i + i // 4) % 4], NAVY, 18, 5), t(x + 135, y + 40, str(i + 1), 40, 100, True, NAVY), t(x + 135, y + 95, n, 40, 260, True, NAVY)]
    return svg(1210, 340, "Eight numbered tiles: problem, science, prototype, measured, improved, who, costs and next.", *out)


def time():
    out = []
    for i in range(8):
        x = 40 + i * 140
        out += [box(x, 90, 136, 120, (PALE, LEMON)[i % 2], NAVY, 8, 5), t(x + 68, 150, str(i + 1), 52, 100, True, NAVY), t(x + 68, 260, "30 s", 40, 136)]
    return svg(1200, 300, "A bar of eight equal parts, each 30 seconds.", *out)


def demo():
    return svg(1100, 320, "A laptop showing a graph, with a camera beside it.", box(230, 20, 380, 240, PAPER, NAVY, 16, 8), path("M270,220 l90,-70 l80,30 l120,-120", stroke=BLUE, width=10), box(180, 262, 480, 34, GREY, NAVY, 14, 6),
               box(760, 90, 220, 150, PALE, NAVY, 20, 8), circle(870, 165, 48, PAPER, NAVY, 8), box(800, 65, 60, 30, PALE, NAVY, 8, 6))


def dots():
    X = lambda v: 70 + (v - 8.4) * 290
    out = [line(50, 420, 560, 420, INK, 6)]
    for v in (8.5, 9.0, 9.5, 10.0):
        out += [line(X(v), 420, X(v), 434, INK, 5), t(X(v), 468, f"{v:.1f}", 34, 90)]
    out.append(t(305, 515, "time (s)", 36, 250, True))
    for row, (vals, col, name) in enumerate((((9.6, 9.9, 9.4, 9.8, 9.7), BLUE, "1"), ((8.8, 8.6, 9.0, 8.7, 8.9), ORANGE, "2"))):
        y = 160 + row * 140
        out += [circle(X(v), y, 17, col, NAVY, 3) for v in vals]
        out.append(t(X(sum(vals) / 5), y - 55, "version " + name, 38, 240, True, col))
    return svg(600, 540, "A dot plot of five times for version 1, between 9.4 and 9.9 seconds, and version 2, between 8.6 and 9.0 seconds.", *out)


def ranges():
    out = []
    for y, x0, x1, col, n in ((150, 260, 500, BLUE, "version 1"), (320, 100, 290, ORANGE, "version 2")):
        out += [line(x0, y, x1, y, col, 14), line(x0, y - 30, x0, y + 30, col, 10), line(x1, y - 30, x1, y + 30, col, 10), t((x0 + x1) / 2, y - 70, n, 44, 260, True, col)]
    out.append(t(300, 450, "overlap?", 56, 300, True, NAVY))
    return svg(600, 500, "Two ranges on the same axis, one for each version, that do not overlap much.", *out)


def ramp():
    out = [path("M150,60 L850,250 H150 Z", SAND, NAVY, 8), box(225, 38, 120, 60, PINK, NAVY, 12, 6).replace("<rect ", '<rect transform="rotate(15 285 68)" '), t(560, 110, "2.00 m", 54, 260, True, NAVY),
           circle(980, 150, 80, PALE, NAVY, 8), line(980, 150, 980, 90, NAVY, 9), line(980, 150, 1025, 175, NAVY, 9)]
    return svg(1100, 290, "A ramp 2.00 metres long with a cart and a stopwatch.", *out)


def ask():
    return svg(1100, 320, "A speech bubble with a question mark and an empty reply bubble.", path("M150,30 h330 a30,30 0 0 1 30,30 v140 a30,30 0 0 1 -30,30 h-210 l-70,60 v-60 h-50 a30,30 0 0 1 -30,-30 v-140 a30,30 0 0 1 30,-30 z", LEMON, NAVY, 8),
               t(330, 130, "?", 160, 150, True, NAVY), path("M950,30 h-330 a30,30 0 0 0 -30,30 v140 a30,30 0 0 0 30,30 h210 l70,60 v-60 h50 a30,30 0 0 0 30,-30 v-140 a30,30 0 0 0 -30,-30 z", PALE, NAVY, 8), t(785, 125, "…", 130, 200, True, NAVY))


def card():
    out = [note(40, 30, 520, 440)]
    for i, n in enumerate(("clear", "evidence?", "question")):
        y = 130 + i * 120
        out += [t(300, y, n, 44, 400, True, NAVY), line(100, y + 45, 500, y + 45, GREY, 12)]
    return svg(600, 500, "A listener card with three rows: clear, evidence and question.", *out)


def speech():
    out = []
    for i, n in enumerate("ABCD"):
        x, y = 40 + (i % 2) * 280, 60 + (i // 2) * 240
        out += [box(x, y, 240, 180, (PALE, LEMON, PINK, MINT)[i], NAVY, 30, 7), t(x + 120, y + 90, n, 100, 180, True, NAVY)]
    return svg(600, 520, "Four speech cards A, B, C and D.", *out)


def warn():
    return svg(540, 500, "A warning triangle.", path("M270,40 L500,450 H40 Z", LEMON, NAVY, 14), line(270, 190, 270, 330, NAVY, 30), circle(270, 390, 22, NAVY, NAVY, 4))


def clocks():
    out = [circle(300, 150, 120, PAPER, NAVY, 9), line(300, 150, 362, 191, NAVY, 12), line(300, 150, 300, 245, NAVY, 7), t(480, 150, "A", 90, 90, True, NAVY),
           circle(800, 150, 120, PAPER, NAVY, 9), t(800, 150, "?", 140, 140, True, NAVY), t(980, 150, "B", 90, 90, True, NAVY)]
    return svg(1100, 300, "The clock of school A shows 14:30 and the clock of school B has a question mark.", *out)


def signpost():
    out = [line(300, 80, 300, 480, NAVY, 20)]
    for y, d, fill, n in ((90, 1, PALE, "study"), (210, -1, LEMON, "job"), (330, 1, PINK, "?")):
        x = 300 if d > 0 else 80
        pts = f"M{x},{y} h220 l40,45 l-40,45 h-220 z" if d > 0 else f"M520,{y} h-400 l-40,45 l40,45 h400 z"
        out += [path(pts if d > 0 else f"M300,{y} h-220 l-40,45 l40,45 h220 z", fill, NAVY, 7), t(x + 110 if d > 0 else 180, y + 45, n, 52, 200, True, NAVY)]
    return svg(600, 500, "A signpost pointing to study, job and an open question.", *out)


def watch():
    return svg(900, 320, "A stopwatch set to 30 seconds.", circle(330, 170, 130, PALE, NAVY, 9), box(305, 10, 50, 30, GREY, NAVY, 6, 6), line(330, 170, 330, 75, NAVY, 10), line(330, 170, 330, 265, PINK, 10),
               t(650, 170, "30 s", 90, 300, True, NAVY))


def qm():
    return svg(500, 500, "A rocket and a question mark.", rocket(170, 80, 1.5), t(390, 250, "?", 200, 180, True, NAVY))


FIGURES = {"title": title_fig, "stage": stage, "parts": parts, "time": time, "demo": demo, "dots": dots, "ranges": ranges, "ramp": ramp, "ask": ask, "card": card,
           "speech": speech, "warn": warn, "clocks": clocks, "signpost": signpost, "watch": watch, "qm": qm}
