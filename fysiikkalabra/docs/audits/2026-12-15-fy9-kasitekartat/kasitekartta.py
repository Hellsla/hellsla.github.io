"""Drafts of the FY9 concept maps (work queue 95.0): one data structure per unit, drawn in three layouts.

    wide(...)     the tree at 1 060 units: main concept, a linking phrase on its own line, the boxes of the branch
    narrow(...)   340 units wide: the same content stacked for a phone (checked at 360 and 390 px)
    tree(.., W)   the same tree at any width; pdf.py picks the width that fills an A4 page best

A unit's file `<unit id>.py` in this folder defines MAINS and its small situation pictures; `python3 render.py <unit id>`
measures the texts in the browser, draws the layouts, checks them and writes kuvat/<unit id>-levea.png and -puhelin.png.

MAINS = [main, ...]                                         2 or 3 main concepts
main   = {"title": ["MEKAANINEN", "ENERGIA"],               capitals, one or two lines, never hyphenated
          "f": r"\\overline{p} = m\\overline{v}",              optional: the defining formula under the title (or a list of rows)
          "branches": [branch, ...]}                        2 to 4 branches
branch = {"label": [T("muuttuu, kun voima"), ...],           the linking phrase, 1 or 2 short LaTeX lines (lowercase): main
                                                            concept + phrase + box name read as one sentence
          "boxes": [box, ...]}                              1 to 3 boxes
box    = {"k": "law" | "concept",                           green frame: a law or principle a solution starts from;
                                                            sand: a quantity, a definition, a model or a special case
          "n": "voiman impulssi",                           its name, plain Finnish (the formula's MAFY name when it has one)
          "f": r"\\overline{I} = \\overline{F}\\Delta t",      its formula, or a list of up to three rows (optional); set in display style
          "c": [T("kun voima on vakio")],                   optional, at most two short rows in small print: when the model holds,
                                                            or how the situation is recognised in a picture or a graph
          "see": "fy9-mittaaminen",                         optional: the same idea is in another map (drawn as "-> its short name")
          "pic": p_impulssi,                                the situation picture, a function drawing in a 92 x 60 frame
          "frame": (120, 78),                               optional: a larger frame for a picture that needs it (at most 120 wide)
          "arrow": True}                                    optional, not on the first box: the box before leads to this one

Pictures use the helpers below: every label is LaTeX (t), forces are red with a solid head (force), their components
thinner and dashed (comp), velocities blue and accelerations green with an open head (vel, acc); a net force is a force
(red), named with the sum sign; an energy transfer (heat, work, radiation) is a wide outlined arrow (flow). A friction force is drawn on the contact surface, along it, and a
body's velocity over the middle of the body (teacher 2026-12-15).
"""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
import figlib
from figlib import (Fig, INK, MUTED, RULE, RULE_LIGHT, WHITE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT_LIGHT, HEAT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, COPPER, ICE, ICE_EDGE,
                    GOOD, GOOD_LIGHT, n)
from fbd import FORCE, FORCE_LIGHT, VELOCITY

figlib.set_language({}, ",")
ACCEL = "#2b8a3e"           # an acceleration is green in these maps (teacher 2026-12-15); scripts/fbd.py draws it orange and the net force green
ACCENT = "#1a4d2e"          # the site's dark green (site.css --accent)
LAW_FILL = "#e7f1ea"        # a light tint of it: a law or principle
GREY = "#dee2e6"            # a neutral body: a slope, a table, a block of material
COND = "#495057"            # the small rows of a box: when the model holds, how the situation is recognised
PW, PH, PAD = 92, 60, 7                              # the default frame a picture is drawn in, and the padding round it in a box
TREE = dict(W=1060, MX=10, PS=1.45, name=17, form=20, link=16, cond=14, NAMEW=215)
NARROW = dict(W=340, X0=22, X1=334, SP=10, PS=1.2, name=17, form=18, link=16, cond=14)     # PS: how much a picture is enlarged
PRINT_WIDTHS = range(700, 1081, 20)                  # the widths pdf.py tries for an A4 page (the tallest fit wins)
WIDTHS, HEIGHTS = {}, {}    # {(tex, size): px}, measured by render.py; an estimate is used until then
PROBLEMS = []               # what the layout itself finds (render.py prints them with the browser's findings)
ORDER = ["fy9-mittaaminen", "fy9-kokeellisuus", "fy9-energia", "fy9-lampo", "fy9-kaasut", "fy9-liike", "fy9-voimat",
         "fy9-sailymislait", "fy9-ympyraliike", "fy9-aallot", "fy9-tasavirta", "fy9-sahkokentta", "fy9-magnetismi-valo", "fy9-moderni"]
TITLES = {"fy9-mittaaminen": "Mittaaminen, epävarmuus ja kuvaajat", "fy9-kokeellisuus": "Kokeellinen työ ja sen arviointi",
          "fy9-energia": "Energia, teho ja hyötysuhde", "fy9-lampo": "Lämpö ja olomuodon muutokset",
          "fy9-kaasut": "Paine, kaasut ja lämpövoimakone", "fy9-liike": "Liike kuvaajina",
          "fy9-voimat": "Newtonin lait ja voimakuvio", "fy9-sailymislait": "Mekaaninen energia ja liikemäärä",
          "fy9-ympyraliike": "Tasapaino, ympyräliike ja gravitaatio", "fy9-aallot": "Värähtely, aallot ja ääni",
          "fy9-tasavirta": "Tasavirtapiirit ja sähköenergia", "fy9-sahkokentta": "Sähkökenttä ja kondensaattori",
          "fy9-magnetismi-valo": "Magnetismi, induktio ja valo", "fy9-moderni": "Kvantti-ilmiöt, ydin ja säteily"}
SEE = {"fy9-mittaaminen": "Mittaaminen ja kuvaajat", "fy9-kokeellisuus": "Kokeellinen työ", "fy9-energia": "Energia ja teho",
       "fy9-lampo": "Lämpö", "fy9-kaasut": "Paine ja kaasut", "fy9-liike": "Liike kuvaajina", "fy9-voimat": "Newtonin lait",
       "fy9-sailymislait": "Energia ja liikemäärä", "fy9-ympyraliike": "Ympyräliike ja gravitaatio", "fy9-aallot": "Aallot ja ääni",
       "fy9-tasavirta": "Tasavirtapiirit", "fy9-sahkokentta": "Sähkökenttä", "fy9-magnetismi-valo": "Magnetismi ja valo",
       "fy9-moderni": "Kvantit ja ydin"}                 # the short name a box uses when it points to another map
LEGEND = [("law", r"\text{laki tai periaate, josta ratkaisu aloitetaan}"), ("concept", r"\text{suure, määritelmä, malli tai erikoistapaus}")]

T = lambda s: rf"\text{{{s}}}"
D = lambda s: r"\displaystyle " + s          # a box's formula is set in display style: full-size fractions and indices
B = lambda s: rf"\textbf{{{s}}}"
clamp = lambda v, lo, hi: max(lo, min(hi, v))


def width(tex, size):
    if (tex, size) in WIDTHS: return WIDTHS[(tex, size)]
    s = re.sub(r"\\[td]?frac\{?\w\}?\{?\w\}?", "½", tex); s = re.sub(r"\\(text|textbf|overline|mathrm|displaystyle)", "", s)
    s = re.sub(r"\\[a-zA-Z]+", "x", s); s = re.sub(r"[{}^_\\ ,]", "", s)
    return len(s) * size * 0.56 + 4


def height(tex, size):
    """The ink height of a set formula (measured), or an estimate."""
    if (tex, size) in HEIGHTS: return HEIGHTS[(tex, size)]
    return size * (2.3 if re.search(r"frac|sqrt|sum", tex) else 1.1)


def flist(v): return [] if not v else [v] if isinstance(v, str) else list(v)


def frame(b): return b.get("frame", (PW, PH))                 # "frame": (w, h), a larger drawing area for a picture that needs it


def name_tex(b): return b.get("nt") or T(b["n"])              # "nt": the name as raw LaTeX, when it holds a symbol


def see_tex(uid): return rf"\rightarrow\ \text{{{SEE[uid]}}}"


def spans(b):
    """Every run of consecutive words of a box's name, as LaTeX: what a wrapped name can consist of."""
    if b.get("nt"): return [b["nt"]]
    w = b["n"].split(" ")
    return [T(" ".join(w[i:j])) for i in range(len(w)) for j in range(i + 1, len(w) + 1)]


def wrap(b, size, room):
    """The name on as few lines as fit in room (at most three), the lines as even as they can be."""
    if b.get("nt"): return [b["nt"]]
    w = b["n"].split(" "); W = lambda i, j: width(T(" ".join(w[i:j])), size)
    best = None
    for k in (1, 2, 3):
        if k > len(w): break
        cuts = [()] if k == 1 else [(i,) for i in range(1, len(w))] if k == 2 else [(i, j) for i in range(1, len(w)) for j in range(i + 1, len(w))]
        for c in cuts:
            e = (0,) + c + (len(w),); ws = [W(e[i], e[i + 1]) for i in range(k)]
            if best is None or max(ws) < best[0]: best = (max(ws), e)
        if best[0] <= room: break
        if k < 3 and k < len(w): best = None
    e = best[1]
    return [T(" ".join(w[e[i]:e[i + 1]])) for i in range(len(e) - 1)]


def row_h(kind, tex, size):
    if kind == "form": return max(height(tex, size), size * 1.15) + 9
    return size * {"name": 1.32, "cond": 1.4, "see": 1.5}[kind]


class Box:
    """One box laid out for a layout: its width w, its height H, and draw(f, x, y, H)."""

    def __init__(self, b, sz, mode):
        self.b, self.sz, self.mode = b, sz, mode
        fw, fh = frame(b); self.pw, self.ph = math.ceil(fw * sz["PS"]), math.ceil(fh * sz["PS"])
        forms = [("form", D(x), sz["form"]) for x in flist(b.get("f"))]
        tail = [("cond", t, sz["cond"]) for t in b.get("c", [])] + ([("see", see_tex(b["see"]), sz["cond"])] if b.get("see") else [])
        W = lambda rows: max([width(t, s) for _, t, s in rows] + [0])
        if mode == "tree":
            room = clamp(max(W(forms), W(tail)), sz["NAMEW"], 300)
            self.right = [("name", t, sz["name"]) for t in wrap(b, sz["name"], room)] + forms + tail; self.below = []
            self.tw = W(self.right); self.w = math.ceil(PAD + self.pw + 12 + self.tw + 14)
        else:
            self.w = sz["X1"] - sz["X0"]; room = self.w - self.pw - 2 * PAD - 16; full = self.w - 2 * PAD - 8
            names = [("name", t, sz["name"]) for t in wrap(b, sz["name"], room)]
            if W(names) > room: PROBLEMS.append(f"puhelin: nimi '{b['n']}' ei mahdu ({W(names):.0f} > {room})")
            side = bool(forms) and W(forms) <= room                    # the formulas beside the picture when every one fits there
            self.right = names + (forms if side else []); self.below = ([] if side else forms) + tail; self.tw = room
            for _, t, s in self.below:
                if width(t, s) > full: PROBLEMS.append(f"puhelin: rivi {t} ei mahdu laatikkoon '{b['n']}' ({width(t, s):.0f} > {full})")
        self.rh = self.block_h(self.right); self.bh = self.block_h(self.below)
        self.top = max(self.ph, self.rh)
        self.H = math.ceil(2 * PAD + self.top + (self.bh + 6 if self.below else 0))

    @staticmethod
    def block_h(rows):
        h, prev = 0, None
        for kind, t, s in rows:
            h += row_h(kind, t, s) + (5 if prev and kind != prev and kind != "name" else 0); prev = kind
        return h

    def rows_at(self, f, xc, y, rows, w):
        prev = None
        for kind, t, s in rows:
            if prev and kind != prev and kind != "name": y += 5
            h = row_h(kind, t, s)
            f.tex(xc, y + h / 2, t, "middle", {"cond": COND, "see": ACCENT}.get(kind, INK), size=s, w=w); y += h; prev = kind

    def draw(self, f, x, y, H=None):
        b, sz = self.b, self.sz; H = H or self.H
        fill, stroke, sw = {"concept": (SAND_LIGHT, SAND, 2), "law": (LAW_FILL, ACCENT, 2.5)}[b["k"]]
        top = H - 2 * PAD - (self.bh + 6 if self.below else 0)          # the zone of the picture and the text beside it
        f.add(f'<g class="kk-box" data-name="{b["n"]}">'); f.rect(x, y, self.w, H, fill, stroke, sw, 10)
        px, py = x + PAD, y + PAD + (top - self.ph) / 2
        f.rect(px, py, self.pw, self.ph, "none", None, 0, 6, 'class="kk-frame"')      # the picture's frame: no fill, the picture stands on the box's own colour (teacher 2026-12-15)
        f.add(f'<g class="kk-pic" transform="translate({n(px)},{n(py)}) scale({sz["PS"]})">'); b["pic"](f); f.add("</g>")
        xa, xb = x + PAD + self.pw + 10, x + self.w - 10
        f.add('<g class="kk-text">')
        self.rows_at(f, (xa + xb) / 2, y + PAD + (top - self.rh) / 2, self.right, xb - xa)
        if self.below: self.rows_at(f, x + self.w / 2, y + PAD + top + 6, self.below, self.w - 2 * PAD)
        f.add("</g></g>")


def main_rows(m, sz, title):
    return [(B(t), 18, 25) for t in title] + [(D(x), sz["form"], max(height(D(x), sz["form"]), sz["form"] * 1.15) + 8) for x in flist(m.get("f"))]


def draw_main(f, x, y, w, rows):
    h = sum(r[2] for r in rows) + 24
    f.add('<g class="kk-main">'); f.rect(x, y, w, h, ACCENT, ACCENT, 2, 10); yy = y + 12
    for t, s, rh in rows: f.tex(x + w / 2, yy + rh / 2, t, "middle", WHITE, size=s, w=w - 12); yy += rh
    f.add("</g>")


def legend(f, x, y, sz, stacked=False):
    """What the two kinds of box mean, in small print under the map."""
    f.add('<g class="kk-legend">')
    for k, t in LEGEND:
        fill, stroke = {"concept": (SAND_LIGHT, SAND), "law": (LAW_FILL, ACCENT)}[k]
        f.rect(x, y - 7, 20, 14, fill, stroke, 2, 4); f.tex(x + 27, y, t, "start", COND, size=13)
        if stacked: y += 21
        else: x += 27 + width(t, 13) + 28
    f.add("</g>")


def join_title(lines): return " ".join(lines)


def texts(mains):
    """Every (tex, size) the layouts draw outside the pictures: render.py measures them."""
    out = {(t, 13) for _, t in LEGEND}
    for m in mains:
        for t in m["title"] + [join_title(m["title"])]: out.add((B(t), 18))
        for sz in (TREE, NARROW):
            for x in flist(m.get("f")): out.add((D(x), sz["form"]))
            for br in m["branches"]:
                for t in br["label"]: out.add((t, sz["link"]))
                for b in br["boxes"]:
                    for t in spans(b): out.add((t, sz["name"]))
                    for x in flist(b.get("f")): out.add((D(x), sz["form"]))
                    for t in b.get("c", []): out.add((t, sz["cond"]))
                    if b.get("see"): out.add((see_tex(b["see"]), sz["cond"]))
    return sorted(out)


def tree(fid, aria, mains, W=None, sz=TREE, name="kasitekartta-2", gaps=(18, 30)):
    """The left-to-right tree: main concept, spine, a linking phrase on its own line, the boxes of the branch.
    The boxes of a branch stand side by side while they fit and continue on the next row when they do not; a box that
    follows from the one before it ("arrow") is joined to it by an arrow, any other by a plain line from the branch.
    gaps: the space between two branches and between two main concepts (pdf.py widens them to fill an A4 page)."""
    W = W or sz["W"]; MX = sz["MX"]; GB, GM = gaps
    for m in mains:
        for t in m["title"]:
            if t.endswith("-"): PROBLEMS.append(f"pääkäsitteen '{join_title(m['title'])}' otsikko on tavutettu")
    MW = clamp(max(width(t, s) for m in mains for t, s, _ in main_rows(m, sz, m["title"])) + 34, 150, 260)
    LW = clamp(max(width(t, sz["link"]) for m in mains for br in m["branches"] for t in br["label"]) + 20, 120, 250)
    SPX = MX + MW + 18; BUS = SPX + LW; BX = BUS + 14
    y = 10; plan = []
    for m in mains:
        mtop = y; brs = []
        for br in m["branches"]:
            if len(br["label"]) > 2: PROBLEMS.append(f"puu: kytkentälauseessa yli 2 riviä: {br['label']}")
            rows, cur, x = [], [], BX
            for bx in (Box(b, sz, "tree") for b in br["boxes"]):
                gap = 0 if not cur else 36 if bx.b.get("arrow") else 16
                if cur and x + gap + bx.w > W - MX: rows.append(cur); cur, x, gap = [], BX, 0
                if x + gap + bx.w > W - MX: PROBLEMS.append(f"puu ({W}): laatikko '{bx.b['n']}' on {x + gap + bx.w - (W - MX):.0f} yksikköä liian leveä")
                cur.append((x + gap, bx)); x += gap + bx.w
            rows.append(cur); ry = []
            for i, row in enumerate(rows):
                if i: y += 22 if row[0][1].b.get("arrow") else 12
                h = max(bx.H for _, bx in row)
                if not i and h / 2 < 19 * len(br["label"]) + 8: y += 19 * len(br["label"]) + 8 - h / 2      # room for the phrase over the line
                ry.append((y, h)); y += h
            brs.append((br, rows, ry)); y += GB
        y -= GB; mr = main_rows(m, sz, m["title"]); mh = sum(r[2] for r in mr) + 24
        if y - mtop < mh: y = mtop + mh
        plan.append((m, mtop, y, brs, mr, mh)); y += GM
    H = y - GM + 34
    f = Fig(fid, H, aria, width=W, size=19)
    for m, mtop, mbot, brs, mr, mh in plan:
        ys = [ry[0][0] + ry[0][1] / 2 for _, _, ry in brs]
        yc = clamp((ys[0] + ys[-1]) / 2, mtop + mh / 2, max(mtop + mh / 2, mbot - mh / 2))
        f.line(MX + MW, yc, SPX, yc, MUTED, 2); f.line(SPX, min(ys[0], yc), SPX, max(ys[-1], yc), MUTED, 2)
        for (br, rows, ry), cy in zip(brs, ys):
            f.line(SPX, cy, BX, cy, MUTED, 2)
            k = len(br["label"]); f.add('<g class="kk-link">')
            for i, t in enumerate(br["label"]): f.tex(SPX + LW / 2, cy - 13 - 19 * (k - 1 - i), t, "middle", INK, size=sz["link"])      # the whole phrase stands on the line
            f.add("</g>")
            ticks = [y0 + h / 2 for (y0, h), row in zip(ry[1:], rows[1:]) if not row[0][1].b.get("arrow")]
            if ticks:
                f.line(BUS, cy, BUS, ticks[-1], MUTED, 2)
                for ty in ticks: f.line(BUS, ty, BX, ty, MUTED, 2)
            for i, (row, (y0, h)) in enumerate(zip(rows, ry)):
                if i and row[0][1].b.get("arrow"): f.arrow(BX + 40, ry[i - 1][0] + ry[i - 1][1] + 1, BX + 40, y0 - 1, MUTED, 2.5, 9)
                for j, (x, bx) in enumerate(row):
                    if j:
                        px = row[j - 1][0] + row[j - 1][1].w
                        if bx.b.get("arrow"): f.arrow(px + 5, y0 + h / 2, x - 3, y0 + h / 2, MUTED, 2.5, 9)
                        else: f.line(px, y0 + h / 2, x, y0 + h / 2, MUTED, 2)
                    bx.draw(f, x, y0, h)
        draw_main(f, MX, yc - mh / 2, MW, mr)
    legend(f, MX + 2, H - 14, sz)
    return f.svg(name)


def wide(fid, aria, mains): return tree(fid, aria, mains)


def tree_height(mains, W):
    """The height of the tree at the width W, without keeping what the trial run found."""
    keep = list(PROBLEMS); svg = tree("kk-koe", "", mains, W); found = PROBLEMS[len(keep):]; PROBLEMS[:] = keep
    return float(re.search(r'viewBox="0 0 \S+ (\S+)"', svg).group(1)), [p for p in found if "liian leveä" in p]


def narrow(fid, aria, mains):
    sz = NARROW; W, X0, X1, SP = (sz[k] for k in ("W", "X0", "X1", "SP"))
    y = 6; ops = []
    for m in mains:
        one = width(B(join_title(m["title"])), 18) <= W - 12 - 20
        mr = main_rows(m, sz, [join_title(m["title"])] if one else m["title"]); mh = sum(r[2] for r in mr) + 24
        ops.append(("main", y, mr)); top = y + mh; y += mh + 12; last = y
        for br in m["branches"]:
            ly = y + 10; last = ly
            ops.append(("tick", ly))
            for i, t in enumerate(br["label"]): ops.append(("label", ly + i * 20, t))
            y = ly + 20 * (len(br["label"]) - 1) + 20
            for j, b in enumerate(br["boxes"]):
                bx = Box(b, sz, "narrow")
                if j and b.get("arrow"): ops.append(("down", X0 + 40, y - 3, y + 15)); y += 16
                ops.append(("box", X0, y, bx)); y += bx.H + 8
            y += 6
        ops.append(("spine", top, last)); y += 12
    f = Fig(fid, y - 18 + 54, aria, width=W, size=17)
    for op in ops:
        if op[0] == "spine": f.line(SP, op[1], SP, op[2], MUTED, 2)
        elif op[0] == "tick": f.line(SP, op[1], X0 - 4, op[1], MUTED, 2)
    for op in ops:
        if op[0] == "label":
            if width(op[2], sz["link"]) > X1 - X0: PROBLEMS.append(f"puhelin: kytkentärivi {op[2]} on liian pitkä")
            f.add('<g class="kk-link">'); f.tex(X0, op[1], op[2], "start", INK, size=sz["link"]); f.add("</g>")
        elif op[0] == "box": op[3].draw(f, op[1], op[2])
        elif op[0] == "main": draw_main(f, 6, op[1], W - 12, op[2])
        elif op[0] == "down": f.arrow(op[1], op[2], op[1], op[3], MUTED, 2.5, 9)
    legend(f, 8, y - 18 + 20, sz, stacked=True)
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


def comp(f, x1, y1, x2, y2, col=FORCE):
    """A component of a force: thinner, dashed, with an open head, in the colour of the force (scripts/fbd.py)."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, 1.3, "3 2")
    for s in (1, -1): f.line(x2, y2, x2 - 5 * ux - s * 2.6 * uy, y2 - 5 * uy + s * 2.6 * ux, col, 1.3, cap="round")


def flow(f, x1, y1, x2, y2, col=HEAT, fill=HEAT_LIGHT, w=5):
    """An energy transfer (heat Q, work W as energy, radiation): a wide outlined arrow, so that it is never read as a
    force vector. w is the shaft's width; make w tell the size when two flows are compared."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux; h = min(w * 1.5, L * 0.55); a, b = w / 2, w
    bx, by = x2 - ux * h, y2 - uy * h
    pts = [(x1 + px * a, y1 + py * a), (bx + px * a, by + py * a), (bx + px * b, by + py * b), (x2, y2),
           (bx - px * b, by - py * b), (bx - px * a, by - py * a), (x1 - px * a, y1 - py * a)]
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z", fill, col, 1.2)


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
