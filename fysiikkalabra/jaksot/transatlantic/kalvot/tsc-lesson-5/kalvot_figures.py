"""Pictures of the slide deck of TSC Lesson 5 (work queue 120.2): the lesson page's drawings, read as they are, and new
drawings of what the page says in words. No people are drawn."""
import html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-05.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}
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


def sensor(x, y, col="#cfe3f5"):
    return box(x, y, 90, 70, col, r=12) + line(x + 25, y + 70, x + 25, y + 105) + line(x + 65, y + 70, x + 65, y + 105)


def led(x, y, on=True):
    rays = "".join(line(x + a, y + b, x + c, y + d, "#e0a500", 6) for a, b, c, d in ((-55, -30, -80, -45), (0, -65, 0, -92), (55, -30, 80, -45))) if on else ""
    return path(f"M{x - 34},{y + 30} v-30 a34,34 0 0 1 68,0 v30 Z", "#ffd43b" if on else PAPER) + line(x - 16, y + 30, x - 16, y + 80) + line(x + 16, y + 30, x + 16, y + 80) + rays


def board(x, y, w=300, h=200):
    pins = "".join(box(x + 30 + 30 * k, y - 16, 16, 20, "#ffd43b", r=3, width=2) for k in range(int((w - 60) / 30)))
    return box(x, y, w, h, "#d8efd3", r=14) + pins + box(x + w / 2 - 50, y + h / 2 - 40, 100, 80, "#3b4652", r=6) + box(x - 20, y + h / 2 - 25, 45, 50, GREY, r=4)


def title_fig():
    return svg(900, 420, "A board with a sensor on one side and a lamp on the other.", board(300, 130), sensor(40, 160), path("M130,195 C200,195 230,230 300,230", stroke=BLUE, width=6),
               led(770, 190), path("M600,230 C680,230 754,300 754,270", stroke=INK, width=6))


def builds():
    out = cards((("A · temperature", "logger"), ("B · light-activated", "switch"), ("C · paper logging", "sheet")), w=440, h=390, size=40)
    out += [box(180, 60, 40, 170, PAPER, r=20), circle(200, 235, 36, PINK), line(200, 225, 200, 130, "#c92a2a", 14), t(330, 110, "22 °C", 46, 160, True, NAVY), t(330, 170, "24 °C", 46, 160, True, NAVY)]
    out += [led(720, 150), circle(860, 105, 34, "#ffd43b"), line(790, 220, 890, 220, INK, 5)]
    out += [box(1090, 50, 220, 230, PAPER, r=8), "".join(line(1090, y, 1310, y, GREY, 3) for y in (100, 145, 190, 235)), line(1200, 50, 1200, 280, GREY, 3),
            path("M1225,205 l18,18 l34,-40", stroke=GREEN, width=9)]
    return svg(1440, 420, "Three builds: A, a temperature logger with numbers; B, a light-activated switch with a lamp; C, a paper logging sheet.", *out)


def hand(x, y):
    return path(f"M{x},{y} c-40,0 -55,-30 -55,-55 l0,-55 q15,-18 28,0 v-35 q16,-20 30,0 v-12 q16,-20 30,0 v18 q15,-18 28,0 v85 c0,30 -20,54 -61,54 Z", "#f6d7bb")


def predict():
    out = cards((("A", "a warm fingertip"), ("B", "a hand over it"), ("C", "a cloud")), w=440, h=360, size=38)
    out += [sensor(180, 110), path("M230,30 q-30,10 -26,40 q4,26 26,28 q26,-2 26,-28 q0,-32 -26,-40 Z", "#f6d7bb"), path("M300,40 q18,20 0,40 q-18,20 0,40", stroke="#c92a2a", width=6)]
    out += [sensor(675, 130), f'<g transform="translate(720,140) scale(.62) translate(-720,-150)">{hand(720, 150)}</g>']
    out += [circle(1150, 100, 45, "#ffd43b"), path("M1150,210 q-60,0 -50,-45 q8,-35 50,-25 q12,-48 65,-38 q45,10 38,50 q45,0 40,32 q-5,28 -40,26 Z", "#e8eef5")]
    return svg(1440, 400, "Three inputs: A, a warm fingertip on the sensor; B, a hand over the light sensor; C, a cloud in the example data.", *out)


def safety():
    return svg(700, 560, "A USB plug and a battery, at most 5 volts, and a crossed-out wall socket.",
               box(60, 60, 140, 90, GREY, r=8), box(200, 80, 80, 50, PAPER, r=4), path("M60,105 C20,105 20,180 90,200", stroke=INK, width=8),
               box(400, 70, 230, 100, "#cfe3f5", r=12), box(630, 100, 24, 40, GREY, r=4), t(515, 120, "batteries", 40, 220, True, NAVY),
               t(350, 250, "at most 5 V", 60, 500, True, NAVY), box(240, 310, 220, 220, PAPER, r=24), circle(305, 420, 18, INK), circle(395, 420, 18, INK),
               line(200, 300, 500, 540, "#c92a2a", 18), line(500, 300, 200, 540, "#c92a2a", 18))


def wiring():
    out = [box(20, 20, 230, 300, "#d8efd3", r=14), t(135, 345, "board", 34, 200, True, NAVY)]
    out += [box(520, 100, 140, 190, "#cfe3f5", r=20), t(590, 320, "sensor", 34, 200, True, NAVY)]
    for y, pin, name, col in ((70, "5 V", "power", "#c92a2a"), (170, "A0", "signal", ORANGE), (270, "GND", "ground", INK)):
        y2 = 195 + (y - 170) * 0.6
        out += [circle(250, y, 10, col, col), path(f"M250,{y} L380,{y2} L520,{y2}", stroke=col, width=7), t(180, y, pin, 36, 120, True), t(400, y2 - 30, name, 30, 160)]
    return svg(720, 370, "A board with the pins 5 V, A0 and GND, joined by the power, signal and ground wires to the three legs of a temperature sensor.", *out)


def divider():
    return svg(640, 540, "A voltage divider: supply, resistor R1, a point read by pin A0, resistor R2 and ground in one line.",
               line(250, 50, 250, 110), t(250, 30, "$U$", 40, 100), box(215, 110, 70, 140, PAPER, r=8), t(160, 180, "$R_1$", 46, 120), line(250, 250, 250, 300), circle(250, 300, 10, INK),
               line(250, 300, 420, 300), t(490, 300, "A0", 46, 120, True, NAVY), line(250, 300, 250, 350), box(215, 350, 70, 130, PAPER, r=8), t(160, 415, "$R_2$", 46, 120),
               line(250, 480, 250, 505), line(200, 505, 300, 505), line(218, 520, 282, 520), line(238, 535, 262, 535), path("M520,330 v150 m-14,-22 l14,22 l14,-22", stroke=BLUE, width=6), t(590, 405, "$U_\\text{out}$", 46, 120, True, BLUE))


def adc():
    out = [line(80, 150, 1120, 150, INK, 8)]
    for x, v, n in ((80, "0 V", "0"), (600, "2.5 V", "512"), (1120, "5 V", "1023")):
        out += [line(x, 125, x, 175, INK, 8), t(x, 75, v, 56, 200, True, NAVY), t(x, 235, n, 56, 200, True, BLUE)]
    return svg(1200, 290, "A scale from 0 volts, reading 0, through 2.5 volts, reading about 512, to 5 volts, reading 1023.", *out)


def light():
    out = []
    for x, name, sun in ((20, "light: 2.0 kΩ", True), (400, "dark: 100 kΩ", False)):
        out += [box(x, 20, 360, 320, "#fff3bf" if sun else "#c9d1e4"), sensor(x + 135, 180, PAPER), t(x + 180, 385, name, 38, 360, True, NAVY)]
        out.append(circle(x + 180, 95, 45, "#ffd43b") if sun else path(f"M{x + 205},50 a52,52 0 1 0 20,92 a62,62 0 0 1 -20,-92 Z", "#e8eef5"))
    return svg(780, 420, "The light sensor in bright light, 2.0 kilo-ohms, and in the dark, 100 kilo-ohms.", *out)


def log():
    rows = next(b for b in json.loads((UNIT / "lessons/lesson-05.json").read_text(encoding="utf-8"))["blocks"] if b.get("id") == "c-data")["rows"]
    x0, y0, k = 110, 480, 0.5
    out = [line(x0, y0, 1100, y0), line(x0, y0, x0, 30), t(x0 + 230, 24, "reading", 32, 200, True, NAVY)]
    for v in (0, 300, 400, 800):
        out.append(t(x0 - 45, y0 - v * k, str(v), 28, 80))
    for i, (hour, value, *_) in enumerate(rows):
        time, n = hour.strip("$").replace("{:}", ":"), int(value.strip("$"))
        x = x0 + 30 + i * 82
        out += [box(x, y0 - n * k, 56, n * k, "#8fbbe0", r=4, width=2), t(x + 28, y0 - n * k - 22, str(n), 27, 80), t(x + 28, y0 + 32, time[:2], 28, 80)]
    for v, col, dash in ((400, "#7a5200", "18 10"), (300, "#5c9a5c", "6 8")):
        out += [line(x0, y0 - v * k, 1100, y0 - v * k, col, 5, f' stroke-dasharray="{dash}"'), t(1150, y0 - v * k, str(v), 34, 90, True, col)]
    for i, (hour, value, *_) in enumerate(rows):
        n = int(value.strip("$"))
        if 300 < n < 420:   # these numbers lie on the limit lines: their own paper behind them
            x = x0 + 30 + i * 82
            out += [f'<rect x="{x}" y="{y0 - n * k - 38}" width="56" height="32" rx="4" fill="{PAPER}"/>', t(x + 28, y0 - n * k - 22, str(n), 27, 80)]
    out.append(t(600, y0 + 80, "time of day (h)", 30, 320))
    return svg(1200, 580, "Bar chart of twelve light readings from 14:00 to 01:00: 820, 390, 760, 520, 410, 350, 120, 80, 70, 75, 70, 65, with the two limits 400 and 300.", *out)


def fault():
    return svg(900, 360, "A circuit with one loose wire marked with a magnifying glass.", board(60, 110, 260, 180), sensor(650, 110), path("M320,160 C450,160 520,130 650,140", stroke=BLUE, width=7),
               path("M320,240 C420,250 440,250 470,230", stroke=INK, width=7), path("M560,215 C620,200 660,230 675,215", stroke=INK, width=7), circle(515, 225, 75, "none", NAVY, 9), line(568, 278, 640, 340, NAVY, 20))


def stuck():
    out = []
    for x, name in ((20, "light"), (450, "dark")):
        out += [box(x, 20, 410, 250, "#fff3bf" if name == "light" else "#c9d1e4"), t(x + 205, 70, name, 44, 300, True, NAVY), box(x + 80, 120, 250, 110, "#3b4652"), t(x + 205, 175, "1023", 70, 250, True, PAPER)]
    out += [led(440, 380, False)]
    return svg(880, 470, "The reading is 1023 both in light and in the dark, and the lamp stays off.", *out)


def passing():
    out = [box(20, 20, 420, 360, PAPER, r=12)]
    for i in range(5):
        y = 70 + i * 66
        out += [t(90, y, str(i + 1), 40, 60, True, NAVY), line(140, y + 10, 300, y + 10, GREY, 8), path(f"M330,{y} l18,18 l40,-40", stroke=GREEN, width=9)]
    out += [board(560, 130, 260, 180), sensor(960, 140), path("M820,200 C880,200 900,150 960,170", stroke=BLUE, width=7), path("M820,260 C870,270 900,260 920,290", stroke=INK, width=7), t(940, 340, "?", 80, 80, True, NAVY)]
    return svg(1080, 400, "A test log with five runs ticked, and a build where one wire has been pulled out.", *out)


def check():
    out = [box(20, 140, 200, 120, "#cfe3f5"), box(300, 140, 200, 120, "#fff3bf"), box(580, 140, 200, 120, PINK)]
    for x in (120, 400, 680):
        out.append(t(x, 200, "?", 80, 100, True, NAVY))
    out += [path(f"M{x},200 h60 m-20,-16 l20,16 l-20,16", stroke=NAVY, width=7) for x in (230, 510)]
    return svg(800, 400, "Three empty boxes joined by arrows.", *out)


def logbook():
    return svg(600, 520, "An open notebook with a small block diagram and a few lines of writing.", box(40, 30, 520, 460, "#f3e9c6", NAVY, 20, 8), line(120, 30, 120, 490, NAVY, 5),
               "".join(circle(80, y, 13, GREY) for y in (100, 200, 300, 400)), "".join(box(x, 100, 90, 60, c, r=8) for x, c in ((150, "#cfe3f5"), (300, "#fff3bf"), (450, PINK))),
               path("M242,130 h55 M392,130 h55", width=6), "".join(line(160, y, 520, y, GREY, 8) for y in (230, 290, 350, 410)))


FIGURES = {"title": title_fig, "system": page("fig-system"), "wirea": wiring, "wireb": page("fig-wiring-b"), "builds": builds, "predict": predict, "safety": safety, "divider": divider, "adc": adc, "light": light, "log": log, "fault": fault, "stuck": stuck, "pass": passing, "check": check, "logbook": logbook}
