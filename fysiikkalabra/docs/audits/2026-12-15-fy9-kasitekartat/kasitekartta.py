"""Drafts of the FY9 concept maps (work queue 95.0): one data structure per unit, drawn in two layouts.

    wide(...)     1 060 units wide: a left-to-right tree (main concept, labelled branches, the concepts of each branch)
    narrow(...)   380 units wide: the same content stacked for a phone

A unit's file `<unit id>.py` in this folder defines MAINS and its small situation pictures; `python3 render.py <unit id>`
measures the texts in the browser, draws both layouts, checks them and writes kuvat/<unit id>-levea.png and -puhelin.png.

MAINS = [main, ...]                                         2 or 3 main concepts
main   = {"title": ["MEKAANINEN", "ENERGIA"],               capitals, one or two lines
          "f": r"\\overline{p} = m\\overline{v}",              optional: the defining formula under the title
          "branches": [branch, ...]}                        2 to 4 branches
branch = {"label": [T("muuttuu, kun voima"), ...],           the linking phrase, 1 to 3 short LaTeX lines (lowercase)
          "boxes": [box, box]}                              1 or 2 boxes
box    = {"k": "concept" | "law",                           a quantity or concept (sand) or a law or principle (green frame)
          "n": "voiman impulssi",                           its name, plain Finnish (the unit's own term)
          "f": r"\\overline{I} = \\overline{F}\\Delta t",      its formula as the unit writes it (optional)
          "pic": p_impulssi,                                the situation picture, a function drawing in a 92 x 60 frame
          "arrow": True}                                    optional, on the second box: the first leads to this one

Pictures use the helpers below: every label is LaTeX (t), forces are red with a solid head (force), velocities blue and
accelerations orange with an open head (vel, acc); a friction force is drawn on the contact surface, along it, and a
body's velocity over the middle of the body (teacher 2026-12-15).
"""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
import figlib
from figlib import (Fig, INK, MUTED, RULE, RULE_LIGHT, WHITE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT_LIGHT, HEAT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, COPPER, ICE, ICE_EDGE,
                    GOOD, GOOD_LIGHT, n)
from fbd import FORCE, FORCE_LIGHT, VELOCITY, ACCEL

figlib.set_language({}, ",")
ACCENT = "#1a4d2e"          # the site's dark green (site.css --accent)
LAW_FILL = "#e7f1ea"        # a light tint of it: a law or principle
GREY = "#dee2e6"            # a neutral body: a slope, a table, a block of material
PW, PH, PAD = 92, 60, 6                              # the frame a picture is drawn in, and the padding round it in a box
WIDE = dict(W=1060, MX=12, MW=196, SPX=228, BX=436, GAP=12, PS=1.3, WRAP=200, name=17, form=19, link=16)
NARROW = dict(W=380, X0=30, X1=372, SP=16, PS=1.25, name=16, form=17, link=16)     # PS: how much a picture is enlarged
WIDTHS = {}                 # {(tex, size): px}, measured by render.py; an estimate is used until then
PROBLEMS = []               # what the layout itself finds (render.py prints them with the browser's findings)

T = lambda s: rf"\text{{{s}}}"


def width(tex, size):
    if (tex, size) in WIDTHS: return WIDTHS[(tex, size)]
    s = re.sub(r"\\t?frac\{?\w\}?\{?\w\}?", "½", tex); s = re.sub(r"\\(text|textbf|overline|mathrm)", "", s)
    s = re.sub(r"\\[a-zA-Z]+", "x", s); s = re.sub(r"[{}^_\\ ,]", "", s)
    return len(s) * size * 0.56 + 4


def name_tex(b): return b.get("nt") or rf"\text{{{b['n']}}}"      # "nt": the name as raw LaTeX, when it holds a symbol


def join_title(lines):
    """The title on one line: a line that ends in a hyphen is joined to the next without it."""
    out = ""
    for t in lines: out = out[:-1] + t if out.endswith("-") else (out + " " + t).strip()
    return out


def bh(sz): return math.ceil(PH * sz["PS"]) + 2 * PAD          # the height of a box


def pw(sz): return math.ceil(PW * sz["PS"])                    # the width of its picture


def splits(b):
    """The two-line forms of a box's name: [(first, second), ...] as LaTeX, one for each space."""
    if b.get("nt"): return []
    w = b["n"].split(" ")
    return [(T(" ".join(w[:i])), T(" ".join(w[i:]))) for i in range(1, len(w))]


def name_lines(b, sz, room):
    """The name on one line, or on two when it is wider than room and has a space to break at."""
    if width(name_tex(b), sz["name"]) <= room or not splits(b): return [name_tex(b)]
    return list(min(splits(b), key=lambda p: max(width(t, sz["name"]) for t in p)))


def text_w(b, sz, room):
    return max([width(t, sz["name"]) for t in name_lines(b, sz, room)] + ([width(b["f"], sz["form"])] if b.get("f") else []))


def box_w(b, sz): return math.ceil(PAD + pw(sz) + 12 + text_w(b, sz, sz["WRAP"]) + 14)


def draw_box(f, x, y, w, b, sz, form=None, room=None):
    fill, stroke, sw = {"concept": (SAND_LIGHT, SAND, 2), "law": (LAW_FILL, ACCENT, 2.5)}[b["k"]]
    H, P = bh(sz), pw(sz)
    f.add('<g class="kk-box">')
    f.rect(x, y, w, H, fill, stroke, sw, 10)
    f.rect(x + PAD, y + PAD, P, H - 2 * PAD, "none", None, 0, 6)      # the picture's frame: no fill, the picture stands on the box's own colour (teacher 2026-12-15)
    f.add(f'<g class="kk-pic" transform="translate({n(x + PAD)},{n(y + PAD)}) scale({sz["PS"]})">'); b["pic"](f); f.add("</g>")
    tx = x + PAD + P + (w - PAD - P) / 2; tw = w - P - 2 * PAD - 8
    names = name_lines(b, sz, room or sz.get("WRAP", 999)); k = len(names); yc = y + H / 2
    ys = ([yc - 13] if k == 1 else [yc - 25, yc - 5]) if b.get("f") else ([yc] if k == 1 else [yc - 10, yc + 10])
    for t, yy in zip(names, ys): f.tex(tx, yy, t, "middle", INK, size=sz["name"], w=tw)
    if b.get("f"): f.tex(tx, yc + (14 if k == 1 else 21), b["f"], "middle", INK, size=form or sz["form"], w=tw)
    f.add("</g>")


def draw_main(f, x, y, w, h, title, formula, sz):
    f.add('<g class="kk-main">')
    f.rect(x, y, w, h, ACCENT, ACCENT, 2, 10)
    lines = [(rf"\textbf{{{t}}}", 18) for t in title] + ([(formula, sz["form"])] if formula else [])
    step = 25; y0 = y + h / 2 - step * (len(lines) - 1) / 2
    for i, (t, s) in enumerate(lines): f.tex(x + w / 2, y0 + i * step, t, "middle", WHITE, size=s, w=w - 12)
    f.add("</g>")


def texts(mains):
    """Every (tex, size) the two layouts draw outside the pictures: render.py measures them."""
    out = set()
    for m in mains:
        for sz in (WIDE, NARROW):
            for t in m["title"]: out.add((rf"\textbf{{{t}}}", 18))
            out.add((rf"\textbf{{{join_title(m['title'])}}}", 18))
            if m.get("f"): out.add((m["f"], sz["form"]))
            for br in m["branches"]:
                for t in br["label"]: out.add((t, sz["link"]))
                for b in br["boxes"]:
                    out.add((name_tex(b), sz["name"]))
                    for pair in splits(b):
                        for t in pair: out.add((t, sz["name"]))
                    if b.get("f"):
                        for s in {sz["form"], 16, 15, 14}: out.add((b["f"], s))
    return sorted(out)


def wide(fid, aria, mains):
    """The tree. A branch whose two boxes do not fit side by side puts the second one under the first."""
    sz = WIDE; W, MX, MW, SPX, BX, GAP = (sz[k] for k in ("W", "MX", "MW", "SPX", "BX", "GAP")); BH = bh(sz); ROW = BH + 16
    y = 10; plan = []
    for m in mains:
        rows = []
        for br in m["branches"]:
            ws = [box_w(b, sz) for b in br["boxes"]]
            stack = len(ws) == 2 and BX + sum(ws) + (32 if br["boxes"][1].get("arrow") else GAP) > W - 10
            rows.append((y + BH / 2, stack)); y += ROW + (BH + 14 if stack else 0)
        plan.append(rows); y += 22
    f = Fig(fid, y - 22 - (ROW - BH) + 10, aria, width=W, size=19)
    for m, rows in zip(mains, plan):
        ys = [r[0] for r in rows]
        yc = (ys[0] + ys[-1]) / 2; mh = (104 if m.get("f") else 80) if len(m["title"]) > 1 else (80 if m.get("f") else 56)
        f.line(MX + MW, yc, SPX, yc, MUTED, 2); f.line(SPX, ys[0], SPX, ys[-1], MUTED, 2)
        for t in m["title"]:
            if width(rf"\textbf{{{t}}}", 18) > MW - 16: PROBLEMS.append(f"leveä: pääkäsitteen rivi '{t}' on liian pitkä ({width(rf'{chr(92)}textbf{{{t}}}', 18):.0f} > {MW - 16})")
        for br, (by, stack) in zip(m["branches"], rows):
            k = len(br["label"]); xm = (SPX + BX) / 2
            f.line(SPX, by, BX, by, MUTED, 2)
            lys = {1: [-13], 2: [-13, 13], 3: [-33, -13, 13]}[k]      # the phrase stands on the line and under it: the line is whole and the text needs no patch behind it
            f.add('<g class="kk-link">')
            for i, t in enumerate(br["label"]):
                if width(t, sz["link"]) > BX - SPX - 14: PROBLEMS.append(f"leveä: kytkentärivi {t} on liian pitkä ({width(t, sz['link']):.0f} > {BX - SPX - 14})")
                f.tex(xm, by + lys[i], t, "middle", INK, size=sz["link"])
            f.add("</g>")
            x = BX
            for j, b in enumerate(br["boxes"]):
                w = box_w(b, sz)
                if j and stack:
                    x = BX; by += BH + 14
                    if b.get("arrow"): f.arrow(BX + PAD + pw(sz) / 2, by - BH / 2 - 13, BX + PAD + pw(sz) / 2, by - BH / 2 - 1, MUTED, 2.5, 9)
                elif j:
                    if b.get("arrow"): f.arrow(x + 4, by, x + 28, by, MUTED, 2.5, 9); x += 32
                    else: x += GAP
                draw_box(f, x, by - BH / 2, w, b, sz); x += w
            if x > W - 10: PROBLEMS.append(f"leveä: haaran '{br['boxes'][0]['n']}' rivi on {x - (W - 10):.0f} yksikköä liian leveä")
        draw_main(f, MX, yc - mh / 2, MW, mh, m["title"], m.get("f"), sz)
    return f.svg("kasitekartta-2")


def narrow(fid, aria, mains):
    sz = NARROW; W, X0, X1, SP = (sz[k] for k in ("W", "X0", "X1", "SP")); BH = bh(sz)
    y = 8; ops = []
    for m in mains:
        one = width(rf"\textbf{{{join_title(m['title'])}}}", 18) <= W - 16 - 16
        title = [join_title(m["title"])] if one else m["title"]
        mh = 22 + 25 * (len(title) + (1 if m.get("f") else 0))
        ops.append(("main", y, mh, title, m.get("f"))); top = y + mh; y += mh + 12; last = y
        for br in m["branches"]:
            ly = y + 10; last = ly
            ops.append(("tick", ly))
            for i, t in enumerate(br["label"]): ops.append(("label", ly + i * 20, t))
            y = ly + 20 * (len(br["label"]) - 1) + 20
            for j, b in enumerate(br["boxes"]):
                if j and b.get("arrow"): ops.append(("down", X0 + PAD + pw(sz) / 2, y - 3, y + 15)); y += 16
                ops.append(("box", X0, y, b)); y += BH + 8
            y += 6
        ops.append(("spine", top, last)); y += 12
    f = Fig(fid, y - 18, aria, width=W, size=17)
    for op in ops:
        if op[0] == "spine": f.line(SP, op[1], SP, op[2], MUTED, 2)
        elif op[0] == "tick": f.line(SP, op[1], X0 - 5, op[1], MUTED, 2)
    room = X1 - X0 - pw(sz) - 2 * PAD - 14
    for op in ops:
        if op[0] == "label":
            if width(op[2], sz["link"]) > X1 - X0: PROBLEMS.append(f"puhelin: kytkentärivi {op[2]} on liian pitkä")
            f.add('<g class="kk-link">'); f.tex(X0, op[1], op[2], "start", INK, size=sz["link"]); f.add("</g>")
        elif op[0] == "box":
            b = op[3]; form = sz["form"]
            while b.get("f") and width(b["f"], form) > room and form > 14: form -= 1
            if b.get("f") and width(b["f"], form) > room: PROBLEMS.append(f"puhelin: kaava {b['f']} ei mahdu ({width(b['f'], form):.0f} > {room})")
            if max(width(t, sz["name"]) for t in name_lines(b, sz, room)) > room: PROBLEMS.append(f"puhelin: nimi '{b['n']}' ei mahdu ({width(name_tex(b), sz['name']):.0f} > {room})")
            draw_box(f, op[1], op[2], X1 - X0, b, sz, form, room)
        elif op[0] == "main": draw_main(f, 8, op[1], W - 16, op[2], op[3], op[4], sz)
        elif op[0] == "down": f.arrow(op[1], op[2], op[1], op[3], MUTED, 2.5, 9)
    return f.svg("kasitekartta")


# ---- picture helpers: a picture is drawn in a frame 92 wide and 60 high, origin in its top left corner ----
def t(f, x, y, tex, col=INK, anchor="middle", size=13):
    """A LaTeX label centred vertically on y; never under 12."""
    return f.tex(x, y, tex, anchor, col, size=max(12, size))


def force(f, x1, y1, x2, y2, col=FORCE):
    """A force: a solid arrow from (x1, y1) to its tip."""
    return f.arrow(x1, y1, x2, y2, col, 1.8, 6.5)


def vel(f, x1, y1, x2, y2, col=VELOCITY, w=1.6):
    """A velocity (or any other non-force vector, in its own colour): an open-headed arrow."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, w)
    for s in (1, -1): f.line(x2, y2, x2 - 6 * ux - s * 3.2 * uy, y2 - 6 * uy + s * 3.2 * ux, col, w, cap="round")


def acc(f, x1, y1, x2, y2): return vel(f, x1, y1, x2, y2, ACCEL)


def floor(f, y, rough=False, x0=6, x1=86):
    f.line(x0, y, x1, y, INK, 2, cap="round")
    if rough:
        for x in range(x0 + 5, x1 - 2, 8): f.line(x, y + 1, x - 4, y + 6, MUTED, 1.2, cap="round")


def crate(f, x, yb, w=24, h=17, fill=SAND_LIGHT):
    """A box whose left edge is x and bottom yb."""
    f.rect(x, yb - h, w, h, fill, GRAIN, 1.6, 2)


def cart(f, x, yb, w=30, h=16, fill=SAND_LIGHT):
    """A cart on two wheels standing on the line y = yb."""
    crate(f, x, yb - 4, w, h, fill)
    for cx in (x + 7, x + w - 7): f.circle(cx, yb - 3.5, 3.5, WHITE, INK, 1.6)


def ball(f, x, y, r=6, fill=SAND): f.circle(x, y, r, fill, GRAIN, 1.6)


def dim_v(f, x, y1, y2, tex, side=1):
    """A vertical dimension line with ticks, its label beside it (side 1 right, -1 left)."""
    f.line(x, y1, x, y2, INK, 1.2)
    for yy in (y1, y2): f.line(x - 3, yy, x + 3, yy, INK, 1.2)
    t(f, x + 6 * side, (y1 + y2) / 2, tex, INK, "start" if side > 0 else "end")


def dim_h(f, x1, x2, y, tex, dy=9):
    """A horizontal dimension line with ticks, its label under it (dy < 0: over it)."""
    f.line(x1, y, x2, y, INK, 1.2)
    for xx in (x1, x2): f.line(xx, y - 3, xx, y + 3, INK, 1.2)
    t(f, (x1 + x2) / 2, y + dy, tex)


def axes(f, xl, yl, x0=12, y0=50, x1=88, y1=5):
    """The two axes of a small graph from the origin (x0, y0), named at their tips (xl under the x axis's tip side)."""
    vel(f, x0, y0, x1, y0, INK, 1.4); vel(f, x0, y0, x0, y1, INK, 1.4)
    t(f, x1 - 2, y0 - 10, xl, INK, "end", 12); t(f, x0 + 6, y1 + 6, yl, INK, "start", 12)


def curve(f, pts, col=INK, w=2, fill=None, dash=None):
    """A polyline through pts [(x, y), ...]; fill closes it down to nothing (give the closing points yourself)."""
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + (" Z" if fill else "")
    f.path(d, fill or "none", col, w, f'stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ""))


def group(f, x=0, y=0, deg=0, scale=1):
    """Open a moved, turned or scaled group (close it with end(f)). Labels are best placed outside it, upright."""
    f.add(f'<g transform="translate({n(x)},{n(y)}) rotate({n(deg)}) scale({n(scale)})">')


def end(f): f.add("</g>")


# ---- props: recognisable things for the situation pictures (the same thing looks the same in every unit) ----
def _g(f, x, y, sx=1, sy=None, deg=0):
    f.add(f'<g transform="translate({x:.2f},{y:.2f}) rotate({deg:.1f}) scale({sx:.3f},{sx if sy is None else sy:.3f})" stroke-linecap="round" stroke-linejoin="round">')


def smooth(f, fn, x0, x1, col=INK, w=2, dash=None, k=60):
    """The graph of y = fn(x) from x0 to x1, in the picture's own coordinates."""
    curve(f, [(x0 + i * (x1 - x0) / k, fn(x0 + i * (x1 - x0) / k)) for i in range(k + 1)], col, w, dash=dash)


def wave(f, x0, x1, y, amp, lam, phase=0, col=COLD, w=2, dash=None):
    """A sine wave along y from x0 to x1: amplitude amp, wavelength lam, phase in turns at x0."""
    smooth(f, lambda x: y - amp * math.sin(2 * math.pi * ((x - x0) / lam + phase)), x0, x1, col, w, dash, k=max(40, int((x1 - x0) * 2)))


def car(f, x, yb, d=1, fill=COLD_LIGHT, w=38):
    """A car on the line y = yb, its left end at x; d = 1 heads right, d = -1 left."""
    s = w / 38; _g(f, x + (w if d < 0 else 0), yb, d * s, s)
    f.path("M2,-5 V-11 Q2,-14 6,-14 H9 L14,-21 Q15,-22.5 17,-22.5 H25 Q27,-22.5 28.5,-21 L33,-14 Q37,-13.5 37,-10 V-5 Z", fill, INK, 1.4)
    f.path("M12,-14 L15.5,-20 H19.5 V-14 Z M21.5,-14 V-20 H25.5 L29.5,-14 Z", WHITE, INK, 1)
    for cx in (10, 29): f.circle(cx, -4.5, 4.5, INK); f.circle(cx, -4.5, 1.8, GREY)
    end(f)


def person(f, x, yb, h=34, d=1, pose="stand", col=INK):
    """A simple figure standing on y = yb, its middle at x, h high. pose: "stand", "push" (leaning, arms forward
    towards d) or "up" (arms raised)."""
    s = h / 34; _g(f, x, yb, d * s, s)
    if pose == "push":
        f.circle(4, -29, 4, col)
        f.path("M2,-23 L-3,-11 M-3,-11 L-8,0 M-3,-11 L3,-1 M1,-21 L11,-18 M1,-19 L11,-14", "none", col, 2.4)
    else:
        f.circle(0, -30, 4, col)
        f.path("M0,-24 V-11 M0,-11 L-4,0 M0,-11 L4,0", "none", col, 2.6)
        f.path("M0,-22 L-6,-13 M0,-22 L6,-13" if pose == "stand" else "M0,-22 L-7,-30 M0,-22 L7,-30", "none", col, 2.3)
    end(f)


def first_law(f):
    """Lämpöopin 1. pääsääntö, the same picture in every unit: gas in a cylinder, the heat Q in, the work W done on the gas."""
    f.path("M28,24 L28,52 L66,52 L66,24", "none", INK, 1.9)
    f.rect(29, 24, 36, 5, ALUMINIUM, INK, 1.6, 1); f.line(47, 10, 47, 24, INK, 1.9)
    for x, y in ((38, 38), (50, 43), (57, 35), (44, 47)): f.circle(x, y, 2.5, HEAT_LIGHT, HEAT, 1.5)
    force(f, 47, 4, 47, 22); t(f, 58, 11, "W", FORCE)
    f.arrow(4, 44, 24, 44, HEAT, 1.5, 6.5); t(f, 14, 33, "Q", HEAT)


def two_scales(f):
    """A thermometer read in two scales, celsius and kelvin; the same picture in every unit."""
    f.path("M41,8 a5,5 0 0 1 10,0 V38 a9,9 0 1 1 -10,0 Z", WHITE, INK, 1.6)
    f.line(46, 20, 46, 46, FORCE, 4, cap="round"); f.circle(46, 47, 6, FORCE, None)
    for y in (14, 24, 34): f.line(52, y, 58, y, INK, 1.5); f.line(34, y, 40, y, INK, 1.5)
    t(f, 25, 24, r"\theta", INK, "middle", 13); t(f, 68, 24, "T", INK, "middle", 13)


def thermometer(f, x, yt, yb, frac=0.6, col=FORCE, r=5):
    """A thermometer: the tube from yt down to the bulb centred on (x, yb); the column fills frac of the tube."""
    f.path(f"M{x - 2.5},{yb - r + 1.5} V{yt + 2.5} a2.5,2.5 0 0 1 5,0 V{yb - r + 1.5}", WHITE, INK, 1.6)
    f.circle(x, yb, r, col, INK, 1.6)
    f.line(x, yb - r + 1, x, yb - r - (yb - r - yt - 3) * frac, col, 2.4)


def vessel(f, x, yb, w=34, h=24, frac=0.7, liquid=WATER_LIGHT):
    """An open vessel standing on y = yb, its left wall at x, filled to frac of its height."""
    lv = yb - h * frac
    f.rect(x + 1, lv, w - 2, yb - lv - 1, liquid, None, 0); f.line(x + 1, lv, x + w - 1, lv, WATER, 1.5)
    f.path(f"M{x},{yb - h} V{yb} H{x + w} V{yb - h}", "none", INK, 1.8, 'stroke-linejoin="round" stroke-linecap="round"')


def flame(f, x, yb, h=12):
    """A flame standing on (x, yb)."""
    _g(f, x, yb, h / 12)
    f.path("M0,0 C-6.5,0 -6.5,-6 -2.5,-9 C-2,-6.5 0,-7 -0.5,-12.5 C3.5,-9.5 6.5,-6 5.5,-3 C5,-1 3,0 0,0 Z", HEAT, HOT, 0.8)
    f.path("M0,-0.6 C-3,-0.6 -2.5,-4 0,-6.5 C2,-4.5 3,-0.6 0,-0.6 Z", "#ffd43b", None, 0)
    end(f)


def steam(f, x, y, k=3, h=10, col=MUTED):
    """k wisps of steam (or of heat) rising from (x, y)."""
    for i in range(k):
        xx = x + (i - (k - 1) / 2) * 6
        f.path(f"M{xx},{y} q-3,{-h / 4} 0,{-h / 2} q3,{-h / 4} 0,{-h}", "none", col, 1.5, 'stroke-linecap="round"')


def ice(f, x, yb, s=10):
    f.rect(x, yb - s, s, s, ICE, ICE_EDGE, 1.5, 2); f.line(x + 2.5, yb - s + 3, x + s - 4, yb - s + 3, WHITE, 1.5, cap="round")


def spring(f, x1, x2, y, turns=6, amp=4, col=INK):
    """A coil spring from x1 to x2 along y."""
    k = 2 * turns; L = x2 - x1 - 6
    curve(f, [(x1, y), (x1 + 3, y)] + [(x1 + 3 + L * (i + 0.5) / k, y + (amp if i % 2 else -amp)) for i in range(k)] + [(x2 - 3, y), (x2, y)], col, 1.8)


def bulb(f, x, y, r=8, lit=True):
    """A light bulb, its glass centred on (x, y), the base under it."""
    if lit:
        for a in range(-170, 0, 32):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            f.line(x + (r + 3) * c, y + (r + 3) * s, x + (r + 7) * c, y + (r + 7) * s, "#f08c00", 1.8, cap="round")
    f.rect(x - 3.5, y + r - 1.5, 7, 6.5, GREY, INK, 1.5, 1)
    f.circle(x, y, r, "#ffe066" if lit else WHITE, INK, 1.8)


def battery(f, x, y, w=30, h=14):
    """A battery lying down, its top left corner at (x, y), the plus pole at the right end."""
    f.rect(x + w - 1, y + h / 2 - 3, 4, 6, INK, INK, 1, 1); f.rect(x, y, w, h, GOOD_LIGHT, INK, 2, 3)
    f.rect(x, y, w * 0.28, h, INK, INK, 2, 3)


def phone(f, x, yb, w=15, h=27, level=0.6):
    """A phone standing on y = yb, its left edge at x, with a battery bar filled to level."""
    f.rect(x, yb - h, w, h, INK, INK, 1, 3); f.rect(x + 1.5, yb - h + 3, w - 3, h - 6, WHITE, None, 0, 1)
    hh = (h - 12) * level; f.rect(x + 4, yb - 6 - hh, w - 8, hh, GOOD, None, 0, 1)
    f.rect(x + 4, yb - 6 - (h - 12), w - 8, h - 12, "none", INK, 1, 1)


def speaker(f, x, y, d=1, s=1):
    """A loudspeaker at (x, y), its cone opening towards d."""
    _g(f, x, y, d * s, s); f.path("M-7,-3.5 H-2 L5,-10 V10 L-2,3.5 H-7 Z", GREY, INK, 1.8); end(f)


def fronts(f, x, y, radii, a=38, d=1, col=COLD, w=1.8):
    """Wave fronts: arcs centred on (x, y) of the given radii, opening towards d, a degrees each way."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    for r in radii: f.path(f"M{x + d * r * c:.2f},{y - r * s:.2f} A{r},{r} 0 0 {1 if d > 0 else 0} {x + d * r * c:.2f},{y + r * s:.2f}", "none", col, w, 'stroke-linecap="round"')


def earth(f, x, y, r=12):
    f.circle(x, y, r, WATER_LIGHT, WATER, 2)
    f.path(f"M{x - .55 * r:.2f},{y - .5 * r:.2f} q{.35 * r:.2f},{-.35 * r:.2f} {.7 * r:.2f},{-.05 * r:.2f} q{-.05 * r:.2f},{.45 * r:.2f} {-.4 * r:.2f},{.45 * r:.2f} q{-.3 * r:.2f},{-.05 * r:.2f} {-.3 * r:.2f},{-.4 * r:.2f} z", GOOD_LIGHT, GOOD, 0.8)
    f.path(f"M{x + .1 * r:.2f},{y + .3 * r:.2f} q{.3 * r:.2f},{-.15 * r:.2f} {.45 * r:.2f},{.1 * r:.2f} q{-.1 * r:.2f},{.35 * r:.2f} {-.4 * r:.2f},{.3 * r:.2f} z", GOOD_LIGHT, GOOD, 0.8)


def satellite(f, x, y, s=1, deg=0):
    _g(f, x, y, s, s, deg)
    for xx in (-9, 3.5): f.rect(xx, -2, 5.5, 4, COLD_LIGHT, COLD, 1)
    f.rect(-3, -3, 6, 6, SAND, INK, 1.4, 1); end(f)


def magnet(f, x, y, w=32, h=11):
    """A bar magnet, its top left corner at (x, y): the red half is N, the blue S."""
    f.rect(x, y, w / 2, h, FORCE_LIGHT, None, 0); f.rect(x + w / 2, y, w / 2, h, COLD_LIGHT, None, 0)
    f.rect(x, y, w, h, "none", INK, 1.8, 1.5); f.line(x + w / 2, y, x + w / 2, y + h, INK, 1.2)


def coil(f, x, y, w=40, r=9, turns=6, col=COPPER):
    """A coil lying along y from x to x + w: the front halves of its turns."""
    for i in range(turns):
        cx = x + w * (i + 0.5) / turns
        f.path(f"M{cx - 2:.2f},{y - r} C{cx + 4.5:.2f},{y - r} {cx + 4.5:.2f},{y + r} {cx - 2:.2f},{y + r}", "none", col, 2.2, 'stroke-linecap="round"')


def charge(f, x, y, sign=1, r=6):
    """A charged particle: red with a plus, blue with a minus."""
    col = FORCE if sign > 0 else COLD
    f.circle(x, y, r, FORCE_LIGHT if sign > 0 else COLD_LIGHT, col, 1.8); f.line(x - r * .5, y, x + r * .5, y, col, 1.8)
    if sign > 0: f.line(x, y - r * .5, x, y + r * .5, col, 1.8)


def nucleus(f, x, y, r=3):
    """A small nucleus: protons red, neutrons blue."""
    for i, (dx, dy) in enumerate(((0, -1.9), (1.7, -.7), (-1.6, -.9), (-1.7, 1), (1.5, 1.3), (-.1, 1.9), (0, 0))):
        f.circle(x + dx * r, y + dy * r, r, FORCE_LIGHT if i % 2 else COLD_LIGHT, FORCE if i % 2 else COLD, 1)


def ruler(f, x, y, w=60, h=9):
    """A ruler, its top left corner at (x, y), the scale on its upper edge."""
    f.rect(x, y, w, h, "#fff3bf", GRAIN, 1.4, 1)
    for i in range(int((w - 3) / 4) + 1): f.line(x + 2 + i * 4, y + .7, x + 2 + i * 4, y + (5 if i % 5 == 0 else 3), INK, .9)


def stopwatch(f, x, y, r=10):
    f.rect(x - 2, y - r - 4, 4, 4.5, INK, INK, 1, 1); f.circle(x, y, r, WHITE, INK, 2)
    f.line(x, y, x + r * .5, y - r * .6, FORCE, 1.8, cap="round"); f.circle(x, y, 1.3, INK)


def target(f, x, y, r=22, hits=()):
    """A target centred on (x, y) with hits [(dx, dy), ...] from its centre."""
    for k, fill in ((1, WHITE), (.68, COLD_LIGHT), (.36, WHITE)): f.circle(x, y, r * k, fill, INK, 1.4)
    f.circle(x, y, r * .1, FORCE)
    for hx, hy in hits: f.circle(x + hx, y + hy, 2.3, INK, WHITE, .8)


def wrench(f, x, y, L=48, deg=0):
    """A spanner on a nut at (x, y), its handle L long towards the right (turned deg about the nut)."""
    _g(f, x, y, 1, 1, deg)
    f.rect(5, -2.8, L - 5, 5.6, ALUMINIUM, METAL_EDGE, 1.5, 2.5); f.circle(0, 0, 8.5, ALUMINIUM, METAL_EDGE, 1.5)
    f.path("M" + " L".join(f"{5 * math.cos(math.radians(a)):.2f},{5 * math.sin(math.radians(a)):.2f}" for a in range(0, 360, 60)) + " Z", GREY, INK, 1.5)
    end(f)


def parachute(f, x, y, w=30):
    """A jumper under a canopy whose top is at (x, y); the jumper's feet are 37 under it."""
    f.line(x - w / 2, y + 10, x, y + 25, INK, .9); f.line(x + w / 2, y + 10, x, y + 25, INK, .9); f.line(x, y + 10, x, y + 25, INK, .9)
    f.path(f"M{x - w / 2},{y + 10} A{w / 2},11 0 0 1 {x + w / 2},{y + 10} Z", HEAT_LIGHT, HEAT, 1.8, 'stroke-linejoin="round"')
    f.circle(x, y + 26.5, 2.6, INK); f.line(x, y + 29, x, y + 36, INK, 2.6, cap="round")


def slope(f, x0, x1, yb, h, up="left"):
    """A wedge on y = yb from x0 to x1, h high at its upper end (the left one by default)."""
    f.path(f"M{x0},{yb} H{x1} L{x0 if up == 'left' else x1},{yb - h} Z", GREY, INK, 1.8, 'stroke-linejoin="round"')
