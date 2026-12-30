"""Pictures of the slide deck of TSC Lesson 10 (work queue 120.2): new drawings of what the lesson page says.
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
    return svg(900, 420, "A square part, an adapter and a round part side by side.", box(60, 100, 220, 220, PALE, NAVY, 8, 8),
               path("M300,100 L560,150 L560,270 L300,320 Z", PINK, NAVY, 8), circle(700, 210, 110, MINT, NAVY, 8), circle(700, 210, 55, PAPER, NAVY, 8))


def spacecraft(x, y):
    return (path(f"M{x},{y} l110,-60 h150 v180 h-150 l-110,-60 z", "#dfe3e8", NAVY, 6) + box(x + 260, y - 30, 150, 120, PALE, NAVY, 14, 6) +
            path(f"M{x + 410},{y - 10} l70,-30 v170 l-70,-30 z", GREY, NAVY, 6))


def apollo():
    return svg(1100, 360, "A spacecraft with a burst on one side and a question mark.", spacecraft(150, 150),
               path("M395,180 l30,-70 l12,55 l55,-28 l-32,52 l60,14 l-60,16 l30,48 l-53,-22 l-8,56 l-34,-60 z", "#ffd43b", RED, 6), t(880, 180, "?", 190, 180, True, NAVY))


def timeline():
    out = [line(80, 40, 80, 560, NAVY, 8)]
    for y, date, what, col in ((90, "11 April 1970", "launch", PALE), (300, "13 April", "explosion", PINK), (510, "17 April", "splashdown", MINT)):
        out += [circle(80, y, 28, col, NAVY, 6), t(330, y - 26, date, 46, 400, True, NAVY), t(330, y + 34, what, 42, 400)]
    return svg(580, 600, "A timeline: launch on 11 April 1970, explosion on 13 April and splashdown on 17 April.", *out)


def story():
    out = []
    for x, head, fill in ((20, "film or book", SAND), (600, "NASA’s record", PALE)):
        out += [note(x, 20, 520, 330, fill), t(x + 260, 90, head, 48, 500, True, NAVY), lines(x + 60, x + 460, (170, 225, 280))]
    return svg(1140, 370, "Two pages side by side: a film or book and NASA's record.", *out)


def tank():
    return svg(900, 340, "An oxygen tank with a question mark.", box(250, 40, 200, 260, PALE, NAVY, 100, 8), line(350, 40, 350, 10, NAVY, 12),
               t(350, 170, "O₂", 70, 180, True, NAVY), t(640, 170, "?", 190, 160, True, NAVY))


def chain():
    out = []
    steps = (("28 V → 65 V", "heaters, 1965", PALE), ("switches", "not changed", LEMON), ("long test", "tank overheated", PINK), ("warnings", "not followed up", MINT))
    for (a, b, c), (x, y) in zip(steps, ((40, 20), (640, 20), (640, 250), (40, 250))):
        out += [box(x, y, 440, 180, c, NAVY, 18, 5), t(x + 220, y + 62, a, 50, 420, True, NAVY), t(x + 220, y + 128, b, 46, 420)]
    out += [arrow(490, 110, 630, 110), arrow(860, 205, 860, 245), arrow(630, 340, 490, 340)]
    return svg(1120, 450, "A chain of four steps: heater voltage raised from 28 to 65 volts in 1965, switches not changed, a long test that overheated the tank, and warnings not followed up.", *out)


def cabin():
    out = [box(360, 30, 480, 300, PAPER, NAVY, 40, 8), t(600, 100, "cabin", 46, 300, True, NAVY), t(600, 190, "oxygen used", 40, 420),
           t(600, 250, "carbon dioxide out", 40, 440)]
    out += [arrow(40, 130, 340, 130, BLUE, 12), t(190, 80, "oxygen in", 42, 320, True, NAVY), arrow(860, 250, 1160, 250, ORANGE, 12),
            t(1010, 200, "remove CO₂", 42, 330, True, NAVY)]
    return svg(1220, 360, "A closed cabin with oxygen going in and carbon dioxide being removed.", *out)


def fan():
    out = [box(20, 180, 170, 140, LEMON, NAVY, 16, 6), box(190, 225, 24, 50, GREY, NAVY, 4, 4), t(105, 250, "battery", 38, 170, True, NAVY),
           line(214, 250, 330, 250, NAVY, 8), circle(450, 250, 120, PALE, NAVY, 8), circle(450, 250, 18, INK)]
    for a in (0, 120, 240):
        out.append(f'<path transform="rotate({a} 450 250)" d="M450,232 C400,170 410,140 450,145 C490,140 500,170 450,232 Z" fill="{PINK}" stroke="{NAVY}" stroke-width="5"/>')
    out.append(t(450, 420, "150 W", 48, 250, True, NAVY))
    return svg(600, 470, "A battery connected to a fan of 150 watts.", *out)


def eight():
    names = (("air fan", "navigation", "radio", "cooling"), ("heater", "lights", "science", "food"))
    out = []
    for r, row in enumerate(names):
        for i, n in enumerate(row):
            x, y = 20 + i * 300, 30 + r * 170
            out += [box(x, y, 270, 140, (PALE, LEMON, PINK, MINT)[(i + r) % 4], NAVY, 18, 5), t(x + 135, y + 70, n, 44, 260, True, NAVY)]
    return svg(1210, 370, "Eight tiles with the names of the systems: air fan, navigation, radio, cooling, heater, lights, science and food.", *out)


def budget():
    out = [box(60, 40, 180, 500, PAPER, NAVY, 16, 8), box(68, 90, 164, 442, MINT, "none", 0, 0), line(60, 90, 240, 90, ORANGE, 8),
           t(150, 320, "budget", 46, 180, True, NAVY), t(150, 67, "reserve", 36, 180, True, NAVY), arrow(300, 310, 460, 310), box(480, 230, 120, 170, PALE, NAVY, 14, 6)]
    out.append(t(540, 315, "?", 90, 110, True, NAVY))
    return svg(640, 580, "A battery bar split into a budget part and a reserve, and an unknown box for the spare power.", *out)


def systems():
    rows = (("air fan and CO₂ removal", "150", "150"), ("navigation computer", "120", "60"), ("radio", "90", "30"), ("cooling pump", "130", "80"),
            ("cabin heater", "400", "100"), ("lights", "60", "10"), ("science instruments", "200", "0"), ("food and water heater", "250", "50"))
    out = [box(20, 10, 1180, 500, "none", NAVY, 14, 5), line(20, 72, 1200, 72, NAVY, 4), line(640, 10, 640, 510, GREY, 3), line(920, 10, 920, 510, GREY, 3),
           t(330, 42, "system", 36, 500, True, NAVY), t(780, 42, "full (W)", 36, 270, True, NAVY), t(1060, 42, "minimum (W)", 36, 270, True, NAVY)]
    for i, (a, b, c) in enumerate(rows):
        y = 102 + i * 54
        out += [t(330, y, a, 34, 600), t(780, y, b, 34, 200), t(1060, y, c, 34, 200)]
    return svg(1220, 520, "A table of eight systems with their full and minimum power in watts, from the lesson's made-up example spacecraft.", *out)


def adapter():
    return svg(1000, 320, "A square part, an unknown adapter and a round part.", box(60, 60, 200, 200, PALE, NAVY, 8, 8), t(160, 160, "square", 42, 190, True, NAVY),
               box(380, 80, 240, 160, PAPER, NAVY, 20, 6).replace('stroke-width="6"', 'stroke-width="6" stroke-dasharray="18 14"'), t(500, 160, "?", 120, 140, True, NAVY),
               circle(840, 160, 100, MINT, NAVY, 8), t(840, 160, "round", 42, 190, True, NAVY))


def safety():
    out = [path("M250,40 L440,370 H60 Z", LEMON, NAVY, 14), line(250, 150, 250, 270, NAVY, 26), circle(250, 320, 16, NAVY, NAVY),
           circle(140, 440, 40, "none", NAVY, 12), circle(140, 550, 40, "none", NAVY, 12), line(175, 460, 400, 535, GREY, 22), line(175, 530, 400, 455, GREY, 22)]
    return svg(500, 620, "A warning triangle and a pair of scissors.", *out)


def frame():
    out = [note(40, 20, 520, 560)]
    for i, q in enumerate(("what failed?", "why?", "what changed?", "what was done?", "next time?")):
        y = 90 + i * 105
        out += [circle(100, y, 30, (PINK, LEMON, PALE, MINT, PINK)[i], NAVY, 5), t(100, y, str(i + 1), 36, 60, True, NAVY), t(340, y, q, 44, 420, False)]
    return svg(600, 600, "A card with the five questions of a failure analysis: what failed, why, what changed, what was done and what next time.", *out)


def battery():
    return svg(500, 500, "A battery with a part of it kept in reserve.", box(100, 70, 300, 400, PAPER, NAVY, 30, 12), box(200, 30, 100, 40, GREY, NAVY, 8, 6),
               box(115, 190, 270, 265, MINT, "none", 16, 0), box(115, 90, 270, 85, LEMON, "none", 16, 0), t(250, 130, "reserve", 44, 260, True, NAVY), t(250, 320, "E = ?", 72, 260, True, NAVY))


def logbook():
    return svg(600, 520, "An open notebook with a square, an adapter and a circle and a few lines of writing.", note(40, 30, 520, 460), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), box(170, 90, 90, 90, PALE, NAVY, 6, 5), path("M262,90 L360,110 L360,160 L262,180 Z", PINK, NAVY, 5),
               circle(430, 135, 45, MINT, NAVY, 5), lines(160, 520, (260, 320, 380, 440)))


FIGURES = {"title": title_fig, "apollo": apollo, "timeline": timeline, "story": story, "tank": tank, "chain": chain, "cabin": cabin, "fan": fan, "eight": eight,
           "budget": budget, "systems": systems, "adapter": adapter, "safety": safety, "frame": frame, "battery": battery, "logbook": logbook}
