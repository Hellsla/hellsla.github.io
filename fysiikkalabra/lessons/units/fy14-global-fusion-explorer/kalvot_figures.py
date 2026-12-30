"""Pictures of the slide deck of fy14-global-fusion-explorer (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14gfe_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def panel():
    f = Fig("fy14ge-kv-pn", 500, "A facility panel of the explorer: Model A, 1953 to question mark, type, status and sources.", width=800)
    box(f, 40, 20, 720, 460, "#f8f9fa", INK, 5, 24)
    word(f, 400, 90, "Model A, 1953–?", 56, INK, 660, 90)
    for k, s in enumerate(("type and status", "years", "achievements", "sources and date checked")):
        y = 190 + k * 70
        word(f, 400, y, s, 42, INK, 540, 60)
    return f.svg()


def pins():
    f = Fig("fy14ge-kv-pi", 420, "Map markers with a question mark: in how many countries?", width=800)
    for x, y in ((200, 200), (400, 130), (600, 230)):
        f.add(f'<path d="M{x},{y + 90} C{x - 80},{y - 10} {x - 45},{y - 80} {x},{y - 80} C{x + 45},{y - 80} {x + 80},{y - 10} {x},{y + 90} Z" fill="{BLUE}" stroke="{INK}" stroke-width="5"/>')
        f.circle(x, y - 25, 22, WHITE)
    tex(f, 400, 340, "?", 100, INK, 130, 130)
    return f.svg()


def years():
    f = Fig("fy14ge-kv-yr", 520, "Bar chart: facilities that the explorer's year filter shows: 6 in 1958, 8 in 1985 and 24 operating in 2026. The number of countries is given under each year: 3, 6 and 12.", width=900)
    f.line(80, 390, 870, 390, INK, 4)
    for x, year, n, c in ((160, "1958", 6, 3), (400, "1985", 8, 6), (640, "2026", 24, 12)):
        h = n * 13
        f.add(f'<rect x="{x}" y="{390 - h}" width="140" height="{h}" rx="6" fill="{BLUE}"/>')
        tex(f, x + 70, 390 - h - 35, str(n), 44, INK, 160, 60)
        tex(f, x + 70, 425, year, 40, INK, 160, 50)
        word(f, x + 70, 480, f"{c} countries", 36, INK, 230, 50)
    word(f, 250, 40, "facilities", 38, INK, 260, 50)
    return f.svg()


def network():
    f = Fig("fy14ge-kv-nt", 520, "Points joined by lines into a network, like facilities in different countries working together.", width=800)
    pts = [(100, 110), (300, 60), (520, 100), (700, 200), (160, 330), (400, 260), (610, 400), (320, 440), (90, 450)]
    for a, b in ((0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 5), (3, 6), (5, 6), (4, 5), (4, 7), (5, 7), (6, 7), (4, 8)):
        f.line(*pts[a], *pts[b], "#adb5bd", 6)
    for x, y in pts:
        f.circle(x, y, 26, BLUE, WHITE, 5)
    return f.svg()


def laser():
    f = Fig("fy14ge-kv-ls", 420, "A laser beam goes into the ring-shaped plasma of the Soviet T-3 tokamak to measure its temperature.", width=900)
    ring(f, 600, 210, 230, 140, "#ffc9c9", 90)
    box(f, 20, 170, 160, 90, "#495057", INK, 5)
    word(f, 100, 215, "laser", 40, WHITE, 150, 60)
    arrow(f, 180, 215, 385, 215, RED, 10, 34)
    word(f, 600, 210, "T-3", 54, INK, 200, 80)
    tex(f, 450, 405, r"\text{about } 10\ \text{million K}", 44, INK, 600, 40)
    return f.svg()


FIGURES = {"hero": hero, "panel": panel, "pins": pins, "years": years, "network": network, "laser": laser,
           "secret": cards("fy14ge-kv-sc", "Three countries that ran secret fusion programmes: the United States, the United Kingdom and the Soviet Union.",
                           [("USA", "secret"), ("UK", "secret"), ("USSR", "secret")], bw=270, bh=170),
           "open": cards("fy14ge-kv-op", "Geneva 1958: the three countries declassify their fusion research.",
                         [("Geneva 1958", "declassified", "fusion research")], w=760, bw=640, bh=220, size=40, colours=[GREEN]),
           "share": cards("fy14ge-kv-sh", "Three steps: 1978 JET Joint Undertaking, 1985 Geneva proposal, 2006 ITER Agreement.",
                          [("1978", "JET", "shared"), ("1985", "Geneva", "proposal"), ("2006", "ITER", "agreement")], bw=280, bh=230),
           "claim": cards("fy14ge-kv-cl", "A facility panel says: company-reported.",
                          [("Company record", "company-reported")], w=760, bw=640, bh=180, size=44, colours=[VIOLET]),
           "pick": cards("fy14ge-kv-pk", "Three facilities: JT-60SA, ZETA and T-1.",
                         [("JT-60SA",), ("ZETA",), ("T-1",)], bw=270, bh=150, size=44)}
