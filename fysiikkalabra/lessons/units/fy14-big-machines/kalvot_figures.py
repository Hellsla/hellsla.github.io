"""Pictures of the slide deck of fy14-big-machines (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14bm_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
RED, BLUE, GREEN, VIOLET, SUN, PINK, GREY = HOT, COLD, "#2f9e44", "#7048e8", "#f59f00", "#e64980", "#dee2e6"


def tex(f, x, y, s, size=40, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def word(f, x, y, s, size=40, colour=INK, w=300, h=70):
    tex(f, x, y, r"\text{" + s + "}", size, colour, w, h)


def arrow(f, x0, y0, x1, y1, colour, w=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def box(f, x, y, w, h, fill="none", edge=INK, sw=4, r=14):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="{sw}"/>')


def ring(f, x, y, rx, ry, colour, w, extra=""):
    f.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{colour}" stroke-width="{w}" {extra}/>')


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name, drop=()):
    """The page's figure; "drop": labels (TeX) left out so that the picture does not give the answer away."""
    def draw():
        s = page.FIGURES[name]()
        if drop:
            s = re.sub(r"<foreignObject\b.*?</foreignObject>", lambda m: "" if any(d in m.group(0) for d in drop) else m.group(0), s, flags=re.S)
        return s.replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')
    return draw


def table(fid, label, head, rows, widths, size=38, rh=84):
    def draw():
        w, h = sum(widths), rh * (len(rows) + 1) + 6
        f = Fig(fid, h, label, width=w)
        for r, row in enumerate([head] + rows):
            y = 3 + r * rh
            if r == 0: f.add(f'<rect x="0" y="{y}" width="{w}" height="{rh}" fill="#e9ecef"/>')
            f.line(0, y + rh, w, y + rh, "#adb5bd", 3)
            x = 0
            for c, cell in enumerate(row):
                word(f, x + widths[c] / 2, y + rh / 2, cell, size, INK, widths[c], rh - 8)
                x += widths[c]
        return f.svg()
    return draw


def cards(fid, label, items, w=900, bw=270, bh=220, size=36, colours=None):
    """Boxes side by side, each with up to three short lines."""
    def draw():
        f = Fig(fid, bh + 20, label, width=w)
        gap = (w - len(items) * bw) / (len(items) + 1)
        for k, lines in enumerate(items):
            x = gap + k * (bw + gap)
            col = (colours or [BLUE, GREEN, VIOLET, SUN])[k % 4]
            box(f, x, 10, bw, bh, "none", col, 6)
            for j, s in enumerate(lines):
                word(f, x + bw / 2, 10 + bh / 2 + (j - (len(lines) - 1) / 2) * 56, s, size, col if j == 0 else INK, bw - 8, 54)
        return f.svg()
    return draw


def heating():
    """The page's figure without its white sheet, so the slide's colour shows."""
    s, n = re.subn(r'(<rect x="0" y="0" width="600" height="492"[^>]*?fill=")[^"]*"', r'\1none"', own("heating")())
    assert n == 1
    return s


def needs():
    return cards("fy14bm-kv-nd", "Three demands on a fusion plasma: a temperature of about 100 million kelvin, enough density, and a long enough energy confinement time.",
                 [("temperature", "about 100", "million K"), ("density", "dense", "enough"), ("confinement", "keep energy", "long enough")], bw=280, bh=240)()


def current():
    f = Fig("fy14bm-kv-cu", 520, "A ring of plasma with an arrow along it: the plasma current I flows round the ring.", width=800)
    ring(f, 400, 240, 270, 170, "#ffc9c9", 80)
    pts = [(400 + 270 * math.cos(a), 240 + 170 * math.sin(a)) for a in [math.pi * (1.15 + .02 * k) for k in range(36)]]
    f.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="9"/>')
    arrow(f, *pts[-3], pts[-1][0] + (pts[-1][0] - pts[-3][0]), pts[-1][1] + (pts[-1][1] - pts[-3][1]), INK, 9, 34)
    tex(f, 400, 240, r"I", 70, INK, 100, 90)
    word(f, 400, 480, "plasma current", 40, INK, 420)
    return f.svg()


def beam():
    f = Fig("fy14bm-kv-bm", 500, "An injector sends fast particles towards a ring of plasma that sits in a magnetic field. Why are the particles made neutral first?", width=900)
    ring(f, 310, 250, 220, 170, "#ffc9c9", 90)
    ring(f, 310, 250, 220, 170, GREEN, 8, 'stroke-dasharray="26 16"')
    box(f, 660, 190, 210, 120, "#495057", INK, 5)
    word(f, 765, 250, "injector", 36, WHITE, 200)
    arrow(f, 660, 250, 555, 250, INK, 10, 34)
    tex(f, 605, 190, "?", 76, INK, 80, 90)
    word(f, 310, 250, "magnetic field", 38, GREEN, 300)
    return f.svg()


def beamfast():
    s = beam()
    return re.sub(r"<foreignObject\b(?:(?!</foreignObject>).)*?\$\?\$.*?</foreignObject>", "", s, flags=re.S)


def oil():
    f = Fig("fy14bm-kv-oil", 520, "An oil barrel and an arrow for a sharply rising oil price in 1973.", width=700)
    box(f, 90, 120, 260, 340, "#495057", INK, 8, 30)
    for y in (200, 370):
        f.line(90, y, 350, y, "#adb5bd", 12)
    word(f, 220, 285, "oil", 60, WHITE, 200, 90)
    arrow(f, 430, 420, 620, 120, RED, 18, 56)
    word(f, 520, 470, "price", 44, RED, 200)
    tex(f, 220, 60, r"1973", 56, INK, 220, 80)
    return f.svg()


def radius():
    f = Fig("fy14bm-kv-rd", 530, "Left: a tokamak ring seen from above; the major radius R goes from its centre to the middle of the tube, the minor radius r is the radius of the tube. Right: a table of R and r in metres: PLT 1.32 and 0.40, TFTR 2.52 and 0.87, JET 2.96 and 1.25, JT-60 3.0 and 0.85 to 0.95, T-15 2.43 and 0.70.", width=1400)
    cx, cy = 260, 210
    ring(f, cx, cy, 150, 150, "#ffc9c9", 90)
    f.circle(cx, cy, 9, INK)
    ring(f, cx, cy, 150, 150, MUTED, 3, 'stroke-dasharray="14 10"')
    arrow(f, cx, cy, cx + 150, cy, BLUE, 9, 28)
    tex(f, cx + 70, cy - 38, r"R", 56, BLUE, 80, 70)
    arrow(f, cx - 150, cy, cx - 195, cy, RED, 9, 22)
    tex(f, cx - 165, cy - 44, r"r", 56, RED, 80, 70)
    tex(f, 260, 445, r"R \text{: major radius}", 40, BLUE, 500, 60)
    tex(f, 260, 500, r"r \text{: radius of the tube}", 40, RED, 500, 60)
    rows = [("machine", "$R$ (m)", "$r$ (m)"), ("PLT (1975)", "1.32", "0.40"), ("TFTR (1982)", "2.52", "0.87"), ("JET (1983)", "2.96", "1.25"), ("JT-60 (1985)", "3.0", "0.85–0.95"), ("T-15 (1988)", "2.43", "0.70")]
    for k, row in enumerate(rows):
        y = 10 + k * 84
        if k == 0: f.add(f'<rect x="580" y="{y}" width="800" height="84" fill="#e9ecef"/>')
        f.line(580, y + 84, 1380, y + 84, "#adb5bd", 3)
        for x, w, cell in zip((580, 900, 1120), (320, 220, 260), row):
            word(f, x + w / 2, y + 42, cell, 40, INK, w, 74)
    return f.svg()


def ringplain():
    f = Fig("fy14bm-kv-rg", 420, "A large ring-shaped machine drawn beside a small one of the same shape.", width=800)
    ring(f, 160, 260, 90, 56, "#495057", 44)
    ring(f, 540, 220, 220, 140, "#495057", 100)
    word(f, 160, 380, "1968: T-3", 42, INK, 260)
    word(f, 540, 400, "1983: JET", 42, INK, 260)
    return f.svg()


FIGURES = {"hero": hero, "needs": needs, "current": current, "beam": beam, "beamfast": beamfast, "heating": heating, "oil": oil,
           "budget": own("budget"), "radius": radius, "sizes": ringplain,
           "radii": table("fy14bm-kv-tb", "Table: major and minor radius of PLT 1.32 and 0.40 metres, TFTR 2.52 and 0.87, JET 2.96 and 1.25, JT-60 3.0 and 0.85 to 0.95, T-15 2.43 and 0.70.",
                          ["machine", "$R$ (m)", "$r$ (m)"],
                          [["PLT (1975)", "1.32", "0.40"], ["TFTR (1982)", "2.52", "0.87"], ["JET (1983)", "2.96", "1.25"], ["JT-60 (1985)", "3.0", "0.85–0.95"], ["T-15 (1988)", "2.43", "0.70"]], [330, 200, 270]),
           "stamp": photo("t15-stamp", "Soviet postage stamp of 1987 with a drawing of a large tokamak.", 565, 800),
           "jet": photo("jet-exterior", "Photograph of the JET machine hidden under heating systems, pipes and diagnostics.", 1600, 1257),
           "geneva": cards("fy14bm-kv-gv", "Three steps in order: 1985 Geneva summit, 1987 design studies start, 2006 ITER Agreement signed.",
                           [("1985", "Geneva", "summit"), ("1987", "design", "studies start"), ("2006", "ITER", "Agreement")], bw=280, bh=230),
           "news": cards("fy14bm-kv-nw", "A newspaper page of August 1978: PLT reaches 60 million degrees, fusion problem solved, power stations within ten years.",
                         [("August 1978", "PLT: 60 million degrees!", "Fusion solved:", "power stations in 10 years")], w=760, bw=700, bh=300, size=38, colours=[INK])}
