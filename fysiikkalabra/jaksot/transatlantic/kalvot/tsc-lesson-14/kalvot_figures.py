"""Pictures of the slide deck of TSC Lesson 14 (work queue 120.2): new drawings of what the lesson page says.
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


def earth(x, y, r):
    return circle(x, y, r, PALE, NAVY, 6) + path(f"M{x - r * 0.5},{y - r * 0.3} q{r * 0.4},-{r * 0.3} {r * 0.7},0 q-{r * 0.1},{r * 0.4} -{r * 0.4},{r * 0.4} z", MINT, GREEN, 4)


def moon(x, y, r):
    return circle(x, y, r, SAND, NAVY, 6) + circle(x - r * 0.3, y - r * 0.2, r * 0.18, "none", GREY, 5) + circle(x + r * 0.25, y + r * 0.3, r * 0.12, "none", GREY, 5)


def title_fig():
    return svg(900, 420, "The Earth, the Moon and an open book.", earth(250, 130, 100), moon(620, 90, 55),
               path("M450,240 C380,210 260,210 180,240 V390 C260,370 380,370 450,395 C520,370 640,370 720,390 V240 C640,210 520,210 450,240 Z", SAND, NAVY, 8), line(450, 240, 450, 395, NAVY, 8))


def base():
    out = [line(40, 270, 1060, 270, INK, 6), path("M200,270 a150,150 0 0 1 300,0 z", PALE, NAVY, 7), path("M520,270 a100,100 0 0 1 200,0 z", PALE, NAVY, 7),
           box(330, 190, 40, 80, MINT, NAVY, 8, 5), earth(890, 90, 60), t(150, 70, "2040", 72, 240, True, NAVY)]
    return svg(1100, 300, "A base of domes on the Moon with the Earth in the sky and the year 2040.", *out)


def planner():
    names = ("World", "Technology", "Problem", "Plot", "Consequences")
    out = []
    for i, n in enumerate(names):
        x, y = (40 + i * 380, 20) if i < 3 else (230 + (i - 3) * 380, 200)
        out += [box(x, y, 320, 140, (PALE, LEMON, PINK, MINT, SAND)[i], NAVY, 18, 6), t(x + 160, y + 45, str(i + 1), 48, 60, True, NAVY), t(x + 160, y + 103, n, 36, 310, True, NAVY)]
    out += [arrow(368, 90, 412, 90), arrow(748, 90, 792, 90), arrow(558, 270, 602, 270)]
    return svg(1160, 360, "Five numbered boxes in order: world, technology, problem, plot and consequences.", *out)


def labels():
    names = ("established knowledge", "model", "technological possibility", "speculation", "fiction")
    out = []
    for i, n in enumerate(names):
        w = 900 - i * 90
        out += [box(500 - w / 2, 10 + i * 82, w, 68, (MINT, PALE, LEMON, PINK, SAND)[i], NAVY, 14, 5), t(500, 44 + i * 82, n, 40, w - 10, True, NAVY)]
    return svg(1000, 420, "Five stacked labels from top to bottom: established knowledge, model, technological possibility, speculation and fiction.", *out)


def cards():
    out = []
    for i in range(3):
        y = 20 + i * 165
        out += [box(40, y, 460, 135, (PALE, LEMON, PINK)[i], NAVY, 18, 6), t(130, y + 68, str(i + 1), 60, 100, True, NAVY), t(340, y + 68, "?", 90, 120, True, NAVY)]
    return svg(540, 520, "Three numbered idea cards with a question mark on each.", *out)


def ship():
    out = [path("M420,100 C520,40 720,60 800,150 C720,240 520,260 420,200 Z", PALE, NAVY, 8), circle(660, 150, 36, LEMON, NAVY, 6),
           path("M420,100 L340,60 L380,150 L340,240 L420,200", PINK, NAVY, 7), line(80, 100, 280, 100, GREY, 10), line(120, 150, 300, 150, GREY, 10), line(80, 200, 280, 200, GREY, 10),
           t(940, 150, "?", 170, 140, True, NAVY)]
    return svg(1100, 300, "A fast spaceship with speed lines and a question mark.", *out)


def rover():
    out = [line(60, 270, 1040, 270, INK, 6), box(300, 110, 340, 100, PALE, NAVY, 24, 7), box(360, 40, 200, 60, LEMON, NAVY, 10, 6), line(610, 110, 660, 40, NAVY, 7), circle(668, 32, 18, PINK, NAVY, 5)]
    for x in (340, 470, 600):
        out.append(circle(x, 235, 36, GREY, NAVY, 7))
    out.append(t(850, 150, "plausible?", 60, 320, True, NAVY))
    return svg(1100, 300, "A rover with wheels and a battery on the ground, with the question whether it is plausible.", *out)


def earthmoon():
    return svg(1100, 300, "The Earth and the Moon with a dashed line between them and a question mark for the time.", earth(170, 150, 120), moon(950, 150, 60),
               line(310, 150, 870, 150, NAVY, 6, ' stroke-dasharray="18 18"'), t(590, 85, "t = ?", 70, 260, True, NAVY), t(590, 215, "384 400 km", 46, 380, False, NAVY))


def wave():
    d = "M80,150 " + " ".join("q30,-60 60,0 t60,0" for _ in range(3))
    return svg(600, 540, "A radio wave running from the Moon to the Earth, with the distance 384 400 km.", moon(300, 70, 55), path(d.replace("M80,150", "M300,140"), stroke="none"),
               path("M300,135 " + " ".join("q-45,25 0,50 q45,25 0,50" for _ in range(2)), stroke=PINK, width=10), earth(300, 430, 90), t(130, 250, "384 400", 44, 210, True, NAVY), t(130, 305, "km", 44, 100, True, NAVY))


def sunline():
    return svg(1100, 300, "The Sun and a base as far from the Earth as the Sun, with the question of the delay.", earth(150, 150, 80), circle(960, 150, 110, "#ffd43b", ORANGE, 8),
               line(250, 150, 830, 150, NAVY, 6, ' stroke-dasharray="18 18"'), t(540, 90, "150 million km", 52, 520, True, NAVY), t(540, 220, "t = ?", 70, 260, True, NAVY))


def arc():
    out = [path("M50,440 C200,430 220,120 300,120 S430,330 550,330", stroke=NAVY, width=12)]
    for x, y, n, ty in ((60, 438, "start", 350), (300, 120, "turn", 60), (545, 330, "end", 390)):
        out += [circle(x, y, 20, PINK, NAVY, 6), t(x if x < 500 else x - 20, ty, n, 54, 160, True, NAVY)]
    return svg(600, 480, "A story line that rises to a turn and comes down to an end.", *out)


def robot():
    out = [line(60, 280, 1040, 280, INK, 6), box(430, 90, 220, 130, PALE, NAVY, 24, 7), box(495, 30, 90, 60, LEMON, NAVY, 10, 6), circle(470, 250, 34, GREY, NAVY, 7), circle(610, 250, 34, GREY, NAVY, 7),
           path("M650,140 L760,160 L770,230", stroke=NAVY, width=12)]
    for x in (780, 860, 940):
        out.append(path(f"M{x},280 v-60 q-30,0 -34,-30 q34,0 34,30 q0,-30 34,-30 q-4,30 -34,30", MINT, GREEN, 6))
    out += [t(200, 150, "+ ?", 90, 220, True, GREEN), t(200, 240, "− ?", 90, 220, True, RED)]
    return svg(1100, 300, "A farm robot tending plants, with a plus question mark and a minus question mark.", *out)


def pages():
    out = [note(60, 20, 360, 470), lines(110, 370, (110, 160, 210, 260, 310)), box(90, 340, 300, 135, LEMON, NAVY, 14, 5), t(240, 372, "Today", 32, 270, True, NAVY), t(240, 408, "Forecast", 32, 270, True, NAVY), t(240, 444, "Imagination", 32, 270, True, NAVY)]
    return svg(480, 510, "A story page with three lines below it headed Today, Forecast and Imagination.", *out)


def swap():
    out = [note(150, 20, 230, 270), lines(190, 340, (90, 140, 190)), note(720, 20, 230, 270), box(750, 60, 170, 120, PALE, NAVY, 8, 5), path("M760,170 l45,-55 l35,35 l30,-30 l45,50", stroke=NAVY, width=7), lines(760, 910, (230,)),
           arrow(420, 110, 680, 110), arrow(680, 210, 420, 210)]
    return svg(1100, 310, "A story page and a sketch page swapping places.", *out)


def log():
    return svg(900, 300, "A notebook page with a pencil.", note(230, 20, 340, 260), lines(280, 520, (90, 140, 190, 230)),
               path("M640,230 L760,70 L800,100 L680,260 L630,275 Z", LEMON, NAVY, 7))


def qm():
    return svg(500, 500, "A question mark beside a small Earth and Moon.", earth(170, 340, 100), moon(330, 140, 60), t(400, 360, "?", 180, 160, True, NAVY))


FIGURES = {"title": title_fig, "base": base, "planner": planner, "labels": labels, "cards": cards, "ship": ship, "rover": rover, "earthmoon": earthmoon, "wave": wave,
           "sunline": sunline, "arc": arc, "robot": robot, "pages": pages, "swap": swap, "log": log, "qm": qm}
