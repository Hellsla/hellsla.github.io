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
PW, PH, PAD, BH = 92, 60, 6, 72                      # the picture frame, the padding round it, the height of a box
WIDE = dict(W=1060, MX=12, MW=196, SPX=228, BX=436, GAP=12, ROW=88, name=17, form=19, link=16)
NARROW = dict(W=380, X0=30, X1=372, SP=16, name=16, form=17, link=16)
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


def text_w(b, sz):
    return max(width(name_tex(b), sz["name"]), width(b["f"], sz["form"]) if b.get("f") else 0)


def box_w(b, sz): return b.get("w") or math.ceil(PAD + PW + 12 + text_w(b, sz) + 14)


def draw_box(f, x, y, w, b, sz, form=None):
    fill, stroke, sw = {"concept": (SAND_LIGHT, SAND, 2), "law": (LAW_FILL, ACCENT, 2.5)}[b["k"]]
    f.add('<g class="kk-box">')
    f.rect(x, y, w, BH, fill, stroke, sw, 10)
    f.rect(x + PAD, y + PAD, PW, PH, WHITE, RULE, 1.5, 6)
    f.add(f'<g class="kk-pic" transform="translate({n(x + PAD)},{n(y + PAD)})">'); b["pic"](f); f.add("</g>")
    tx = x + PAD + PW + (w - PAD - PW) / 2; tw = w - PW - 2 * PAD - 8
    if b.get("f"):
        f.tex(tx, y + 24, name_tex(b), "middle", INK, size=sz["name"], w=tw)
        f.tex(tx, y + 50, b["f"], "middle", INK, size=form or sz["form"], w=tw)
    else:
        f.tex(tx, y + BH / 2, name_tex(b), "middle", INK, size=sz["name"], w=tw)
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
                    if b.get("f"):
                        for s in {sz["form"], 16, 15, 14}: out.add((b["f"], s))
    return sorted(out)


def wide(fid, aria, mains):
    sz = WIDE; W, MX, MW, SPX, BX, GAP, ROW = (sz[k] for k in ("W", "MX", "MW", "SPX", "BX", "GAP", "ROW"))
    y = 10; plan = []
    for m in mains:
        ys = []
        for br in m["branches"]: ys.append(y + BH / 2); y += ROW
        plan.append(ys); y += 22
    f = Fig(fid, y - 22 - (ROW - BH) + 10, aria, width=W, size=19)
    for m, ys in zip(mains, plan):
        yc = (ys[0] + ys[-1]) / 2; mh = (104 if m.get("f") else 80) if len(m["title"]) > 1 else (80 if m.get("f") else 56)
        f.line(MX + MW, yc, SPX, yc, MUTED, 2); f.line(SPX, ys[0], SPX, ys[-1], MUTED, 2)
        for t in m["title"]:
            if width(rf"\textbf{{{t}}}", 18) > MW - 16: PROBLEMS.append(f"leveä: pääkäsitteen rivi '{t}' on liian pitkä ({width(rf'{chr(92)}textbf{{{t}}}', 18):.0f} > {MW - 16})")
        for br, by in zip(m["branches"], ys):
            f.line(SPX, by, BX, by, MUTED, 2)
            k = len(br["label"]); st = 20
            f.add('<g class="kk-link">')
            for i, t in enumerate(br["label"]):
                if width(t, sz["link"]) > BX - SPX - 14: PROBLEMS.append(f"leveä: kytkentärivi {t} on liian pitkä ({width(t, sz['link']):.0f} > {BX - SPX - 14})")
                f.tex((SPX + BX) / 2, by - st * (k - 1) / 2 + i * st, t, "middle", INK, size=sz["link"], bg=True)
            f.add("</g>")
            x = BX
            for j, b in enumerate(br["boxes"]):
                if j:
                    if b.get("arrow"): f.arrow(x + 4, by, x + 28, by, MUTED, 2.5, 9); x += 32
                    else: x += GAP
                w = box_w(b, sz); draw_box(f, x, by - BH / 2, w, b, sz); x += w
            if x > W - 10: PROBLEMS.append(f"leveä: haaran '{br['boxes'][0]['n']}' rivi on {x - (W - 10):.0f} yksikköä liian leveä")
        draw_main(f, MX, yc - mh / 2, MW, mh, m["title"], m.get("f"), sz)
    return f.svg("kasitekartta-2")


def narrow(fid, aria, mains):
    sz = NARROW; W, X0, X1, SP = (sz[k] for k in ("W", "X0", "X1", "SP"))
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
                if j and b.get("arrow"): ops.append(("down", X0 + PAD + PW / 2, y - 3, y + 15)); y += 16
                ops.append(("box", X0, y, b)); y += BH + 8
            y += 6
        ops.append(("spine", top, last)); y += 12
    f = Fig(fid, y - 18, aria, width=W, size=17)
    for op in ops:
        if op[0] == "spine": f.line(SP, op[1], SP, op[2], MUTED, 2)
        elif op[0] == "tick": f.line(SP, op[1], X0 - 5, op[1], MUTED, 2)
    room = X1 - X0 - PW - 2 * PAD - 14
    for op in ops:
        if op[0] == "label":
            if width(op[2], sz["link"]) > X1 - X0: PROBLEMS.append(f"puhelin: kytkentärivi {op[2]} on liian pitkä")
            f.add('<g class="kk-link">'); f.tex(X0, op[1], op[2], "start", INK, size=sz["link"]); f.add("</g>")
        elif op[0] == "box":
            b = op[3]; form = sz["form"]
            while b.get("f") and width(b["f"], form) > room and form > 14: form -= 1
            if b.get("f") and width(b["f"], form) > room: PROBLEMS.append(f"puhelin: kaava {b['f']} ei mahdu ({width(b['f'], form):.0f} > {room})")
            if width(name_tex(b), sz["name"]) > room: PROBLEMS.append(f"puhelin: nimi '{b['n']}' ei mahdu ({width(name_tex(b), sz['name']):.0f} > {room})")
            draw_box(f, op[1], op[2], X1 - X0, b, sz, form)
        elif op[0] == "main": draw_main(f, 8, op[1], W - 16, op[2], op[3], op[4], sz)
        elif op[0] == "down": f.arrow(op[1], op[2], op[1], op[3], MUTED, 2.5, 9)
    return f.svg("kasitekartta")


# ---- picture helpers: a picture is drawn in a frame 92 wide and 60 high, origin in its top left corner ----
def t(f, x, y, tex, col=INK, anchor="middle", size=13):
    """A LaTeX label centred vertically on y; never under 12."""
    return f.tex(x, y, tex, anchor, col, size=max(12, size))


def force(f, x1, y1, x2, y2, col=FORCE):
    """A force: a solid arrow from (x1, y1) to its tip."""
    return f.arrow(x1, y1, x2, y2, col, 2.5, 8)


def vel(f, x1, y1, x2, y2, col=VELOCITY, w=2):
    """A velocity (or any other non-force vector, in its own colour): an open-headed arrow."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, w)
    for s in (1, -1): f.line(x2, y2, x2 - 7 * ux - s * 4 * uy, y2 - 7 * uy + s * 4 * ux, col, w, cap="round")


def acc(f, x1, y1, x2, y2): return vel(f, x1, y1, x2, y2, ACCEL)


def floor(f, y, rough=False, x0=6, x1=86):
    f.line(x0, y, x1, y, INK, 2.5, cap="round")
    if rough:
        for x in range(x0 + 5, x1 - 2, 8): f.line(x, y + 1, x - 4, y + 6, MUTED, 1.5, cap="round")


def crate(f, x, yb, w=24, h=17, fill=SAND_LIGHT):
    """A box whose left edge is x and bottom yb."""
    f.rect(x, yb - h, w, h, fill, GRAIN, 2, 2)


def cart(f, x, yb, w=30, h=16, fill=SAND_LIGHT):
    """A cart on two wheels standing on the line y = yb."""
    crate(f, x, yb - 4, w, h, fill)
    for cx in (x + 7, x + w - 7): f.circle(cx, yb - 3.5, 3.5, WHITE, INK, 2)


def ball(f, x, y, r=6, fill=SAND): f.circle(x, y, r, fill, GRAIN, 2)


def dim_v(f, x, y1, y2, tex, side=1):
    """A vertical dimension line with ticks, its label beside it (side 1 right, -1 left)."""
    f.line(x, y1, x, y2, INK, 1.5)
    for yy in (y1, y2): f.line(x - 4, yy, x + 4, yy, INK, 1.5)
    t(f, x + 6 * side, (y1 + y2) / 2, tex, INK, "start" if side > 0 else "end")


def dim_h(f, x1, x2, y, tex, dy=9):
    """A horizontal dimension line with ticks, its label under it (dy < 0: over it)."""
    f.line(x1, y, x2, y, INK, 1.5)
    for xx in (x1, x2): f.line(xx, y - 4, xx, y + 4, INK, 1.5)
    t(f, (x1 + x2) / 2, y + dy, tex)


def axes(f, xl, yl, x0=12, y0=50, x1=88, y1=5):
    """The two axes of a small graph from the origin (x0, y0), named at their tips (xl under the x axis's tip side)."""
    vel(f, x0, y0, x1, y0, INK); vel(f, x0, y0, x0, y1, INK)
    t(f, x1 - 2, y0 - 10, xl, INK, "end", 12); t(f, x0 + 6, y1 + 6, yl, INK, "start", 12)


def curve(f, pts, col=INK, w=2.5, fill=None, dash=None):
    """A polyline through pts [(x, y), ...]; fill closes it down to nothing (give the closing points yourself)."""
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + (" Z" if fill else "")
    f.path(d, fill or "none", col, w, f'stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ""))


def group(f, x=0, y=0, deg=0, scale=1):
    """Open a moved, turned or scaled group (close it with end(f)). Labels are best placed outside it, upright."""
    f.add(f'<g transform="translate({n(x)},{n(y)}) rotate({n(deg)}) scale({n(scale)})">')


def end(f): f.add("</g>")
