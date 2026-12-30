"""Pictures of the slide deck of fy14-fusion-society (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14fs_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def bars():
    f = Fig("fy14fs-kv-el", 620, "Bar chart of the sources of the world's electricity in 2025: coal 33.0 per cent, gas 21.8, hydro 14, nuclear 8.9, solar 8.7, wind 8.5, other 5.1 and fusion 0.", width=1000)
    rows = [("coal", 33.0, "33.0"), ("gas", 21.8, "21.8"), ("hydro", 14, "14"), ("nuclear", 8.9, "8.9"), ("solar", 8.7, "8.7"), ("wind", 8.5, "8.5"), ("other", 5.1, "5.1"), ("fusion", 0, "0")]
    for k, (name, v, label) in enumerate(rows):
        y = 45 + k * 74
        word(f, 110, y, name, 38, INK, 200, 60)
        if v: f.add(f'<rect x="230" y="{y - 24}" width="{v * 18}" height="48" rx="6" fill="{BLUE}"/>')
        tex(f, 230 + v * 18 + 70, y, label + r"\,\%", 38, INK, 130, 60)
    return f.svg()


def grid():
    f = Fig("fy14fs-kv-gr", 440, "A balance: supply of electricity on one side and demand on the other, which must be equal at every moment.", width=900)
    f.add(f'<path d="M450,230 L385,400 L515,400 Z" fill="#adb5bd" stroke="{INK}" stroke-width="5"/>')
    f.line(120, 230, 780, 230, INK, 14)
    for x, name, col in ((200, "supply", GREEN), (700, "demand", RED)):
        box(f, x - 130, 90, 260, 130, "none", col, 7)
        word(f, x, 155, name, 48, col, 250, 80)
    tex(f, 450, 70, "=", 90, INK, 100, 100)
    word(f, 450, 425, "every second", 40, INK, 400, 50)
    return f.svg()


def petrol():
    f = Fig("fy14fs-kv-pt", 520, "A petrol canister with one and a half kilograms of petrol beside a tiny speck of fusion fuel, marked with a question mark.", width=800)
    f.add(f'<path d="M80,150 L80,440 Q80,470 110,470 L330,470 Q360,470 360,440 L360,110 Q360,90 330,90 L230,90 L170,150 Z" fill="#ffa8a8" stroke="{INK}" stroke-width="7"/>')
    box(f, 240, 60, 90, 34, "#495057", INK, 4, 6)
    tex(f, 220, 300, r"1.5\ \text{kg}", 54, INK, 250, 80)
    tex(f, 600, 200, "?", 120, INK, 140, 150)
    f.circle(600, 340, 12, VIOLET)
    word(f, 600, 400, "D + T fuel", 46, VIOLET, 300, 60)
    return f.svg()


def decay():
    f = Fig("fy14fs-kv-dc", 520, "Graph of the amount of tritium left, starting from 25 kilograms and halving every 12.3 years.", width=980)
    X = lambda t: 110 + t * 18
    Y = lambda m: 440 - m * 14
    f.line(X(0), Y(0), X(40), Y(0), INK, 4); f.line(X(0), Y(0), X(0), Y(28), INK, 4)
    pts = " ".join(f"{X(t / 2):.1f},{Y(25 * .5 ** (t / 2 / 12.3)):.1f}" for t in range(81))
    f.add(f'<polyline points="{pts}" fill="none" stroke="{VIOLET}" stroke-width="8"/>')
    for t in (0, 10, 20, 30, 40):
        f.line(X(t), Y(0), X(t), Y(0) + 12, INK, 3); tex(f, X(t), Y(0) + 42, str(t), 34, INK, 90, 50)
    for m in (10, 20):
        f.line(X(0) - 12, Y(m), X(0), Y(m), INK, 3); tex(f, X(0) - 50, Y(m), str(m), 34, INK, 80, 50)
    f.circle(X(0), Y(25), 11, VIOLET)
    tex(f, 260, 40, r"\text{tritium (kg)}", 38, INK, 360, 50)
    tex(f, 915, 440, r"t\ \text{(a)}", 36, INK, 120, 50)
    tex(f, 560, 120, r"T_{1/2} = 12.3\ \text{a}", 46, VIOLET, 420, 70)
    return f.svg()


def vessel():
    f = Fig("fy14fs-kv-vs", 520, "A plasma in a ring-shaped steel vessel, seen as a cut through the tube. D and T react there.", width=800)
    f.circle(400, 260, 230, "#ced4da", INK, 7)
    f.circle(400, 260, 170, WHITE, INK, 5)
    f.circle(400, 260, 115, "#ffc9c9", RED, 5)
    tex(f, 400, 232, r"\text{D} + \text{T}", 52, INK, 260, 70)
    word(f, 400, 300, "plasma", 40, INK, 220, 60)
    word(f, 400, 510, "steel vessel around the plasma", 36, INK, 700, 40)
    return f.svg()


def chain():
    f = Fig("fy14fs-kv-ch", 520, "A fission chain reaction: a neutron splits a uranium nucleus, which releases more neutrons that split further nuclei.", width=900)
    def nucleus(x, y): f.circle(x, y, 44, "#c0eb75", "#2b8a3e", 6); tex(f, x, y, r"\text{U}", 40, INK, 80, 60)
    def neutron(x0, y0, x1, y1): arrow(f, x0, y0, x1, y1, BLUE, 7, 24)
    neutron(20, 260, 110, 260); nucleus(160, 260)
    for y in (110, 260, 410):
        neutron(205, 260 + (y - 260) * .25, 395, y); nucleus(450, y)
    for y in (110, 260, 410):
        for dy in (-50, 0, 50):
            neutron(500, y + dy * .4, 640, y + dy)
    word(f, 775, 232, "more and", 40, BLUE, 230, 60); word(f, 775, 288, "more", 40, BLUE, 230, 60)
    return f.svg()


def news():
    return cards("fy14fs-kv-nw", "A headline: fusion breakthrough, a company says it has reached a gain above one.",
                 [("News", "A company: we have", "reached a gain above 1", "(no data published)")], w=760, bw=700, bh=300, size=38, colours=[INK])()


FIGURES = {"hero": hero, "bars": bars, "grid": grid, "petrol": petrol, "cycle": own("cycle"), "decay": decay, "vessel": vessel, "chain": chain, "news": news,
           "compare": table("fy14fs-kv-tb", "Fission: heavy nuclei split, fuel uranium, chain reaction controlled, long-lived spent fuel. Fusion D–T: light nuclei join, fuel deuterium and lithium, no chain reaction, activated structure.",
                            ["", "fission", "fusion (D–T)"],
                            [["reaction", "nuclei split", "nuclei join"], ["fuel", "uranium", "D, lithium"], ["chain reaction", "yes", "no"], ["main waste", "spent fuel", "activated parts"]], [300, 300, 300]),
           "kinds": cards("fy14fs-kv-kd", "Three kinds of statements: established result, institutional plan, corporate claim.",
                          [("result", "measured", "and checked"), ("plan", "public body", "intends"), ("claim", "company", "announces")], bw=280, bh=240),
           "nif": photo("nif", "Photograph of the large round target chamber of the National Ignition Facility.", 1600, 1065)}
