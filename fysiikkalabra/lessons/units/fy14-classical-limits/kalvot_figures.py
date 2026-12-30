"""Pictures of the slide deck of fy14-classical-limits (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import base64, importlib.util, math, pathlib, re
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14cl_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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


def oven():
    f = Fig("fy14cl-kv-ov", 560, "A closed oven with a small hole in its wall. A ray of light goes in through the hole and is reflected many times inside.", width=800)
    box(f, 90, 90, 620, 420, "#495057", INK, 8, 30)
    box(f, 130, 130, 540, 340, "#212529", INK, 3, 16)
    f.add('<rect x="84" y="260" width="54" height="52" fill="#212529"/>')
    pts = [(20, 286), (130, 286), (400, 134), (668, 300), (420, 466), (134, 390), (330, 134), (560, 466)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        arrow(f, a, b, c, d, SUN, 6, 22)
    word(f, 130, 40, "small hole", 40, INK, 260)
    arrow(f, 110, 70, 112, 245, INK, 4, 18)
    word(f, 520, 40, "hot oven walls", 40, INK, 300)
    return f.svg()


def bars():
    f = Fig("fy14cl-kv-tb", 420, "Two identical metal bars that glow, one at 4000 kelvin and one at 6000 kelvin. Where is the peak of the radiation of each?", width=900)
    for x, temp in ((60, 4000), (500, 6000)):
        f.add(f'<rect x="{x}" y="170" width="340" height="90" rx="20" fill="#adb5bd" stroke="{INK}" stroke-width="5"/>')
        for k in range(5):
            arrow(f, x + 40 + k * 65, 150, x + 40 + k * 65, 70, MUTED, 6, 22)
        tex(f, x + 170, 320, rf"{temp}\ \text{{K}}", 56, INK, 320, 80)
        tex(f, x + 170, 385, r"\lambda_\text{max} = \text{?}", 46, INK, 320, 70)
    return f.svg()


def standing():
    f = Fig("fy14cl-kv-sw", 560, "Standing waves between two walls of an oven: one half wave, two, three and six half waves. Shorter waves make ever more different patterns.", width=800)
    for row, n in enumerate((1, 2, 3, 6)):
        y = 80 + row * 130
        f.line(90, y - 55, 90, y + 55, INK, 12); f.line(710, y - 55, 710, y + 55, INK, 12)
        for sign, dash in ((1, ""), (-1, ' stroke-dasharray="12 10"')):
            pts = " ".join(f"{90 + 620 * i / 200:.1f},{y - sign * 46 * math.sin(math.pi * n * i / 200):.1f}" for i in range(201))
            f.add(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="6"{dash}/>')
    word(f, 400, 540, "no limit to how short a wave can be", 36, INK, 760, 50)
    return f.svg()


def packets():
    f = Fig("fy14cl-kv-pk", 520, "A long wave with a small energy packet and a short wave with a large energy packet. The packet is E equals h f.", width=900)
    for y, n, side, label in ((120, 2, 70, r"\text{long wave: small }f"), (370, 8, 170, r"\text{short wave: large }f")):
        pts = " ".join(f"{40 + 460 * i / 400:.1f},{y - 50 * math.sin(2 * math.pi * n * i / 400):.1f}" for i in range(401))
        f.add(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="7"/>')
        box(f, 700 - side / 2, y - side / 2, side, side, "#ffd8a8", "#e8590c", 6, 14)
        tex(f, 700, y, r"hf", 40 if side < 100 else 56, INK, 140, 70)
        tex(f, 270, y + 90, label, 38, INK, 520, 60)
    return f.svg()


def bulb():
    f = Fig("fy14cl-kv-bl", 560, "A filament lamp: a glass bulb with a glowing tungsten filament at about 2700 kelvin.", width=600)
    f.add(f'<path d="M300,40 C160,40 100,140 120,240 C135,320 210,350 225,420 L375,420 C390,350 465,320 480,240 C500,140 440,40 300,40 Z" fill="#fff3bf" stroke="{INK}" stroke-width="7"/>')
    f.add(f'<polyline points="250,420 250,260 270,220 290,260 310,220 330,260 350,220 350,420" fill="none" stroke="{SUN}" stroke-width="9" stroke-linejoin="round"/>')
    for k in range(4):
        box(f, 232, 428 + 26 * k, 136, 22, "#adb5bd", INK, 4, 8)
    tex(f, 300, 150, r"T \approx 2700\ \text{K}", 50, INK, 420, 80)
    return f.svg()


def forehead():
    f = Fig("fy14cl-kv-fh", 440, "An infrared thermometer points at the forehead of a head seen from the side. The radiation from the forehead has its peak at 9.4 micrometres.", width=900)
    f.add(f'<path d="M610,60 C760,40 860,150 840,270 C830,330 790,345 780,380 L780,430 L650,430 L650,380 C600,385 565,370 570,330 L560,300 L530,285 L568,220 C560,130 560,80 610,60 Z" fill="#ffd8a8" stroke="{INK}" stroke-width="6"/>')
    box(f, 60, 120, 230, 100, "#495057", INK, 5, 18)
    box(f, 140, 220, 80, 150, "#495057", INK, 5, 14)
    f.line(290, 170, 318, 170, INK, 30)
    for k in range(3):
        f.add(f'<path d="M{480 - k * 55},110 Q{450 - k * 55},160 {480 - k * 55},210" fill="none" stroke="{RED}" stroke-width="7"/>')
    tex(f, 300, 50, r"\lambda_\text{max} = 9.4\ \mu\text{m}", 46, INK, 440, 70)
    return f.svg()


def pizza():
    f = Fig("fy14cl-kv-pz", 420, "A pizza oven at 400 degrees Celsius.", width=700)
    f.add(f'<path d="M90,330 C90,60 610,60 610,330 Z" fill="#c0765a" stroke="{INK}" stroke-width="7"/>')
    f.add(f'<path d="M230,330 C230,190 470,190 470,330 Z" fill="#212529" stroke="{INK}" stroke-width="5"/>')
    f.add('<ellipse cx="350" cy="312" rx="86" ry="17" fill="#ffd43b" stroke="#e8590c" stroke-width="6"/>')
    box(f, 60, 330, 580, 40, "#868e96", INK, 5, 8)
    tex(f, 350, 396, r"400\ ^\circ\text{C}", 46, INK, 300, 60)
    return f.svg()


FIGURES = {"hero": hero, "oven": oven, "bars": bars, "standing": standing, "packets": packets, "bulb": bulb,
           "forehead": forehead, "pizza": pizza, "curves": own("curves"), "catastrophe": own("catastrophe"), "spectrum": own("spectrum")}
