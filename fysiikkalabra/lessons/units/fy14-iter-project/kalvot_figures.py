"""Pictures of the slide deck of fy14-iter-project (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14ip_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def tokamak():
    f = Fig("fy14ip-kv-tk", 520, "A ring-shaped plasma with coils round it and a central coil in the middle. The plasma carries a current that goes round the ring.", width=800)
    ring(f, 400, 210, 270, 145, "#ffc9c9", 90)
    for k in range(8):
        a = 2 * math.pi * (k + .5) / 8
        x, y = 400 + 270 * math.cos(a), 210 + 145 * math.sin(a)
        ring(f, round(x, 1), round(y, 1), 30, 64, "#e8590c", 9)
    box(f, 370, 130, 60, 160, "#495057", INK, 5, 10)
    word(f, 400, 480, "coils and a central coil", 40, INK, 700, 50)
    return f.svg()


def size():
    f = Fig("fy14ip-kv-sz", 520, "A very large machine with a price of tens of billions of euros.", width=800)
    ring(f, 330, 220, 250, 160, "#495057", 100)
    tex(f, 330, 220, "?", 110, INK, 140, 140)
    word(f, 400, 480, "tens of billions of euros", 46, INK, 700, 60)
    return f.svg()


def share():
    f = Fig("fy14ip-kv-sh", 440, "Bar chart of the shares of the construction costs: the European Union 45.6 per cent, each of China, India, Japan, Korea, Russia and the United States 9.1 per cent.", width=680)
    rows = [("EU", 45.6, "45.6"), ("China", 9.1, "9.1"), ("India", 9.1, "9.1"), ("Japan", 9.1, "9.1"), ("Korea", 9.1, "9.1"), ("Russia", 9.1, "9.1"), ("USA", 9.1, "9.1")]
    for k, (name, v, label) in enumerate(rows):
        y = 35 + k * 60
        word(f, 90, y, name, 36, INK, 160, 50)
        f.add(f'<rect x="180" y="{y - 20}" width="{v * 8}" height="40" rx="6" fill="{BLUE}"/>')
        tex(f, 180 + v * 8 + 75, y, label + r"\,\%", 36, INK, 140, 50)
    return f.svg()


def plan():
    return cards("fy14ip-kv-pl", "Two boxes: the 2016 baseline with first plasma in 2025 and an empty box for the 2024 baseline.",
                 [("2016 plan", "first plasma", "2025"), ("2024 plan", "experiments", "?")], w=620, bw=295, bh=250, size=46)()


FIGURES = {"hero": hero, "tokamak": tokamak, "size": size, "share": share, "plan": plan, "schedule": lambda: own("schedule", (r"+4\ \text{years}",))().replace('x="315" y="246.5"', 'x="288" y="246.5"'),
           "offers": cards("fy14ip-kv-of", "Four places offered for ITER: Clarington in Canada, Vandellòs in Spain, Cadarache in France and Rokkasho in Japan.",
                           [("Clarington", "Canada"), ("Vandellòs", "Spain"), ("Cadarache", "France"), ("Rokkasho", "Japan")], w=1100, bw=250, bh=170, size=36),
           "story": cards("fy14ip-kv-st", "Three steps: 1985 Geneva summit, 1987 four partners agree to design together, 2006 ITER Agreement.",
                          [("1985", "Geneva", "summit"), ("1987", "4 partners", "design"), ("2006", "7 Members", "sign")], bw=280, bh=230),
           "news18": cards("fy14ip-kv-nw", "A newspaper of 2018: ITER first plasma in 2025.",
                           [("2018 newspaper", "ITER: first plasma", "in 2025")], w=760, bw=640, bh=240, size=40, colours=[INK]),
           "news26": cards("fy14ip-kv-n2", "A website in 2026: France is building ITER, which will produce 500 megawatts of electricity from 2025.",
                           [("Website, 2026", "France is building ITER,", "which makes 500 MW of", "electricity from 2025.")], w=760, bw=700, bh=300, size=38, colours=[INK]),
           "pit": photo("iter-tokamak-pit", "Photograph of the ITER tokamak building under construction.", 1600, 1030),
           "aerial": photo("iter-site-aerial", "Aerial photograph of the ITER construction site surrounded by forest.", 1600, 1060),
           "coil": photo("iter-magnet-coil", "Photograph of a very large ring-shaped magnet coil in a factory hall.", 1600, 1067),
           "solenoid": photo("iter-central-solenoid", "Photograph of workers winding a superconducting cable into a coil.", 1600, 1067)}
