"""Pictures of the model slide deck of TSC Lesson 2 (work queue 120): the lesson page's own drawings from the unit's kuvat/
and its NASA photograph, read as they are, and one new drawing: the page's comparison table (block "compare") as bars."""
import base64, html, json, math, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-02.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}


def page(block):
    """A drawing of the lesson page with the page's own alternative text."""
    def draw():
        svg = (UNIT / "kuvat" / LESSON[block]["file"]).read_text(encoding="utf-8")
        svg = re.sub(r"<title>.*?</title>", "", svg, flags=re.S).strip()
        return re.sub(r'<svg([^>]*?) role="presentation"', lambda m: f'<svg{m[1]} role="img" aria-label="{html.escape(LESSON[block]["alt"])}"', svg, count=1)
    return draw


def orientale():
    b = LESSON["moon-photo"]
    data = base64.b64encode((UNIT / "kuvat" / b["file"]).read_bytes()).decode()
    return (f'<svg viewBox="0 0 {b["width"]} {b["height"]}" role="img" aria-label="{html.escape(b["alt"])}">'
            f'<image href="data:image/webp;base64,{data}" x="0" y="0" width="{b["width"]}" height="{b["height"]}"/></svg>')


# where a long cell of the table turns to a second line: before these words (the slide's type is too large to wrap by itself)
BREAKS = (" $21", " (a vacuum)", " $0.16", " to $117", " (all sources)", " at the surface", " (sunrise")


def lines(s):
    for b in BREAKS:
        cut = s.find(b)
        if cut >= 0: return [s[:cut], s[cut + 1:]]
    return [s]


def compare(keep, names):
    """The rows of the page's comparison table, the same words and values; a bar where the page draws one ("rel")."""
    t = LESSON["compare"]
    colours = ("#2f74b5", "#7b8087", "#c96a3a")
    W, left, col, row = 1520, 370, 385, 130
    out = []
    def tex(x, y, w, s, size=34, h=88):
        parts = lines(s)
        top = y + (h - 44 * len(parts)) / 2
        for i, part in enumerate(parts):
            out.append(f'<foreignObject x="{x}" y="{top + 44 * i:.0f}" width="{w - 20}" height="44" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
                       f'style="font-size:{size}px;line-height:44px;white-space:nowrap">{html.escape(part, quote=False)}</div></foreignObject>')
    for i, name in enumerate(t["head"]): tex(left + i * col, 0, col, rf"$\textbf{{{name}}}$", 40, 56)
    y = 64
    for r in (t["rows"][k] for k in keep):
        tex(0, y, left, r["label"])
        for i, c in enumerate(r["cells"]):
            text, rel = (c["t"], c.get("rel")) if isinstance(c, dict) else (c, None)
            tex(left + i * col, y, col, text)
            if rel is not None:
                out.append(f'<rect x="{left + i * col}" y="{y + 94}" width="{max(3, rel * 300):.0f}" height="14" rx="3" fill="{colours[i]}"/>')
        y += row
        out.append(f'<line x1="0" y1="{y - 5}" x2="{W}" y2="{y - 5}" stroke="#d8d0bc" stroke-width="2"/>')
    label = "Table comparing Earth, the Moon and Mars: " + names + "."
    return f'<svg viewBox="0 0 {W} {y}" role="img" aria-label="{html.escape(label)}">{"".join(out)}</svg>'


def svg(w, h, label, *body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">{"".join(body)}</svg>'


def tex(x, y, s, size=40, extra=""):
    return (f'<foreignObject x="{x - 100}" y="{y - 30}" width="200" height="60" overflow="visible"{extra}><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
            f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;white-space:nowrap">${s}$</div></foreignObject>')


INK, ROCK, ROCK_EDGE, RAD = "#1f2933", "#a7a9ad", "#5f636a", "#e8590c"


def ray(d, tip, angle, opacity=1):
    """One path of arriving radiation: an orange motion path (no force arrow) with its head at "tip"."""
    x, y = tip
    return (f'<g opacity="{opacity}"><path d="{d}" fill="none" stroke="{RAD}" stroke-width="5" stroke-dasharray="12 8"/>'
            f'<path d="M0,0 L-20,-11 L-20,11 Z" fill="{RAD}" transform="translate({x},{y}) rotate({angle})"/></g>')


def field():
    loops = "".join(f'<ellipse cx="{300 + side * r}" cy="250" rx="{r}" ry="{r * 0.72:.0f}" fill="none" stroke="#7b5ea7" stroke-width="4"/>'
                    for r in (90, 120) for side in (-1, 1))
    return svg(900, 500, "Left: the Earth with a layer of air and magnetic field lines around it. Radiation arrives from the left: paths bend "
               "away at the field lines or end in the air. Right: the Moon with no air and no field; the radiation reaches its surface.",
               loops, '<circle cx="300" cy="250" r="96" fill="#cfe3f5"/><circle cx="300" cy="250" r="74" fill="#2f74b5" stroke="#1f2933" stroke-width="3"/>',
               '<path d="M255,220 q30,-28 58,-6 q-6,30 -36,26 q-24,10 -22,-20 Z M312,268 q34,-8 40,16 q-20,26 -40,10 Z" fill="#5c9a5c"/>',
               ray("M0,200 Q70,200 90,70", (93, 45), -80), ray("M0,250 L200,250", (218, 250), 0), ray("M0,300 Q70,300 90,430", (93, 455), 80),
               f'<circle cx="730" cy="250" r="74" fill="{ROCK}" stroke="{INK}" stroke-width="3"/>',
               f'<circle cx="705" cy="235" r="13" fill="{ROCK_EDGE}"/><circle cx="750" cy="275" r="9" fill="{ROCK_EDGE}"/><circle cx="758" cy="225" r="7" fill="{ROCK_EDGE}"/>',
               ray("M540,205 L650,205", (667, 205), 0), ray("M540,250 L638,250", (656, 250), 0), ray("M540,295 L650,295", (667, 295), 0))


def mound():
    return svg(900, 300, "A dome-shaped habitat on the Moon covered by a thick mound of regolith. Most of the arriving radiation stops in the mound; "
               "a fainter part gets through to the habitat.",
               f'<path d="M80,260 C200,260 250,70 450,70 C650,70 700,260 820,260 Z" fill="{ROCK}" stroke="{ROCK_EDGE}" stroke-width="3"/>',
               f'<path d="M340,260 C340,120 560,120 560,260 Z" fill="#ffffff" fill-opacity="0.9" stroke="{INK}" stroke-width="4"/>',
               f'<rect x="425" y="205" width="50" height="55" rx="6" fill="#ffd43b" stroke="{INK}" stroke-width="3"/>',
               f'<line x1="20" y1="261" x2="880" y2="261" stroke="{INK}" stroke-width="5"/>',
               ray("M300,5 L300,125", (300, 142), 90), ray("M600,5 L600,125", (600, 142), 90), ray("M450,0 L450,80", (450, 96), 90),
               ray("M450,100 L450,170", (450, 188), 90, 0.4))


def walls():
    """Two walls, d and 2d: the heat flow through the thick one is asked for and, at step "v", shown half as wide."""
    def wall(y, t):
        return f'<rect x="380" y="{y}" width="{t}" height="170" fill="#d9c49a" stroke="{INK}" stroke-width="4"/>' + tex(380 + t / 2, y + 205, "d" if t == 90 else "2d")
    def heat(x0, x1, y, h):
        return (f'<path d="M{x0},{y - h / 2} L{x1 - 40},{y - h / 2} L{x1 - 40},{y - h / 2 - 16} L{x1},{y} L{x1 - 40},{y + h / 2 + 16} L{x1 - 40},{y + h / 2} '
                f'L{x0},{y + h / 2} Z" fill="#e03131"/>')
    return svg(900, 500, "Two walls of the same material, the lower one twice as thick. A wide heat arrow, power P, passes the thin wall; "
               "for the thick wall the arrow is first a question mark and then half as wide, power P over 2.",
               wall(20, 90), heat(150, 700, 105, 64), tex(770, 105, "P"), wall(260, 180),
               tex(680, 345, r"\text{?}", 60, ' class="kv-gone"'),
               f'<g class="f" data-f="v">{heat(150, 760, 345, 32)}{tex(830, 345, "P/2")}</g>')


def cups():
    out = []
    for i, kind in enumerate(("felt", "bubble", "foil", "bare")):
        x = 60 + i * 230
        out.append(f'<path d="M{x},110 L{x + 160},110 L{x + 140},330 L{x + 20},330 Z" fill="#cfe8f7" stroke="{INK}" stroke-width="4"/>')
        wrap = f"M{x + 4},150 L{x + 156},150 L{x + 143},295 L{x + 17},295 Z"
        if kind == "felt":
            out.append(f'<path d="{wrap}" fill="#8a6d4b" stroke="{INK}" stroke-width="3"/>')
            out += [f'<line x1="{x + 30 + 17 * (k % 7)}" y1="{170 + 24 * (k // 7)}" x2="{x + 40 + 17 * (k % 7)}" y2="{162 + 24 * (k // 7)}" stroke="#e8d8bd" stroke-width="3"/>' for k in range(35)]
        elif kind == "bubble":
            out.append(f'<path d="{wrap}" fill="#eef4f8" stroke="{INK}" stroke-width="3"/>')
            out += [f'<circle cx="{x + 34 + 23 * (k % 5)}" cy="{170 + 27 * (k // 5)}" r="10" fill="#cfe0ec" stroke="#6b8aa3" stroke-width="2"/>' for k in range(25)]
        elif kind == "foil":
            out.append(f'<path d="{wrap}" fill="#c3c9cf" stroke="{INK}" stroke-width="3"/>')
            out.append(f'<clipPath id="tsc-kv-foil"><path d="{wrap}"/></clipPath><g clip-path="url(#tsc-kv-foil)">')
            for k in range(20):                                     # crumpled facets
                cx, cy = x + 28 + 27 * (k % 5) + 7 * (k % 3), 168 + 33 * (k // 5) + 6 * (k % 2)
                out.append(f'<path d="M{cx},{cy} l18,6 l-12,17 Z" fill="{("#eef1f4", "#9aa3ad", "#dde2e7")[k % 3]}"/>')
            out.append('</g>')
        out.append(tex(x + 80, 372, r"\text{" + {"felt": "felt", "bubble": "bubble wrap", "foil": "foil", "bare": "bare"}[kind] + "}", 30))
        out.append(f'<rect x="{x - 8}" y="92" width="176" height="20" rx="8" fill="#4c5560"/>')
        out.append(f'<rect x="{x + 100}" y="20" width="12" height="150" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="3"/><circle cx="{x + 106}" cy="170" r="11" fill="#e03131"/>'
                   f'<line x1="{x + 106}" y1="70" x2="{x + 106}" y2="165" stroke="#e03131" stroke-width="5"/>')
    return svg(960, 405, "Four cups with lids and thermometers, wrapped from left to right in felt, bubble wrap, foil, and nothing.", *out)


def outline():
    lines = [(299, 143, 60, 60), (243, 224, 60, 200), (450, 90, 560, 25), (601, 143, 840, 70), (657, 224, 840, 200)]
    out = [f'<path d="M230,300 C230,20 670,20 670,300 Z" fill="none" stroke="{INK}" stroke-width="6"/>',
           f'<line x1="40" y1="301" x2="860" y2="301" stroke="{INK}" stroke-width="5"/>',
           f'<rect x="420" y="230" width="60" height="70" rx="6" fill="none" stroke="{INK}" stroke-width="4"/>']
    for x0, y0, x1, y1 in lines:
        end = x1 + (150 if x1 > 450 else -30)
        out.append(f'<circle cx="{x0}" cy="{y0}" r="7" fill="{INK}"/><polyline points="{x0},{y0} {x1},{y1} {end},{y1}" fill="none" stroke="{INK}" stroke-width="3"/>')
    return svg(1000, 320, "Outline of a habitat on the Moon with five empty label lines to fill in.", *out)


def dome():
    """The page's pressure dome with its arrows redrawn (teacher B 820): the air inside pushes, each tip touching the wall."""
    svg_ = page("fig-pressure")()
    svg_ = re.sub(r'<line x1="[\d.]+" y1="[\d.]+" x2="[\d.]+" y2="[\d.]+" stroke="#c92a2a" stroke-width="4"/><path d="[^"]*" fill="#c92a2a"/>', "", svg_)
    arrows = []
    for a in (150, 120, 90, 60, 30):
        c, q = math.cos(math.radians(a)), -math.sin(math.radians(a))
        at = lambda r, side=0: f"{220 + r * c - side * q:.1f},{240 + r * q + side * c:.1f}"
        arrows.append(f'<path d="M{at(132)} L{at(162)}" stroke="#c92a2a" stroke-width="5"/><path d="M{at(178)} L{at(160, 8)} L{at(160, -8)} Z" fill="#c92a2a"/>')
    return svg_.replace("</svg>", "".join(arrows) + "</svg>")


FIGURES = {"worlds": page("worlds"), "weight": page("fig-weight"), "dome": dome, "heat": page("fig-heat"),
           "cooling": page("fig-cooling"), "orientale": orientale,
           "compare-a": lambda: compare((0, 1, 2), "surface gravity, air pressure and air"),
           "compare-b": lambda: compare((3, 4, 5), "temperature, length of a day and radiation dose"),
           "field": field, "mound": mound, "walls": walls, "cups": cups, "outline": outline}
