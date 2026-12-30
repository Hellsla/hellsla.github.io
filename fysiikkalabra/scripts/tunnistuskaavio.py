"""The recognition chart of an FY9 review unit ("mistä tunnistan lain?", figure `kartta`): one drawing function for
every unit, in two layouts from the same rows (teacher 2026-12-05, B 274 and B 279 in docs/hyvaksynnat.md; the study
is docs/audits/2026-12-05-pystykaaviot-sarakkeet-selvitys.md).

    import tunnistuskaavio as K
    def kartta(cols=1): return K.kaavio("fy9la-kartta", ARIA, r"\\textbf{mistä tunnistan lain?}", r"\\text{mitä aineelle tapahtuu?}", rows(), cols)
    FIGURES = {"kartta": kartta, "kartta-2": lambda: kartta(2)}
    LAYOUTS = {"kartta-2": "kartta"}            # the wide layout of `kartta`: the catalog lists the figure once (figcat.py)

unit.md holds the two drawings one after the other in one paragraph, `<svg data-fig="kartta" …>…</svg>` and
`<svg data-fig="kartta-2" …>…</svg>`; site.css shows one of them ("Recognition chart": one column under 1024 px
and in print, two columns from 1024 px, where the figure may be wider than the reading column). The hidden one is
`display:none`, so a screen reader reads the description once.

A row is (sign, choice lines, law, pill width, picture, wide): the sign in the task's own words, the choice it leads
to, the law or method in a pill, and a function that draws the situation picture in 144 x 74 local units; `wide` puts
the pill on a row of its own under the choice. A card is the same 342 units wide in both layouts, so no text is
smaller in two columns; in a row of two the shorter card is as tall as the taller and the pictures stand level at
the cards' feet.

One frame only (B 274, 3): the card is the page's white surface with its 1 px line; the picture has no box or
ground of its own, and there is no rule under the sign, no spine and no top line. The question box is drawn like the
closed "Lisää ennusteita" box (details.fold). These colours are the page's own custom properties (figlib.theme), so
a themed course keeps its tint.

The picture kit (t, arr, floor, box, dim, axes) is the one every unit's figures.py copied (work queue 44.7): symbols
only, vectors by their label, force red and solid, velocity blue and acceleration orange with an open head
(scripts/fbd.py)."""
import math, re
import figlib
from figlib import Fig, INK, MUTED, WHITE, SAND_LIGHT, theme, n, translate, visible_len
from fbd import FORCE

ACCENT = "#1a4d2e"                    # the law's pill: the site's dark green (site.css --accent)
SURFACE, LINE, FOLD = "#ffffff", "#e3dccb", "#f1f4ed"     # site.css --surface, --line and the details.fold mix: the fallbacks of the themed colours
CARD = theme(fill="var(--surface,#fff)", stroke="var(--line,#e3dccb)")
HUB_BOX = theme(fill="color-mix(in srgb,var(--accent-soft,#ecf5ee) 55%,var(--bg,#f7f3ec))", stroke="var(--line,#e3dccb)")
PW, PH, S = 322, 74, 1.6              # the picture's place in a card, the local height of a picture and its scale (144 x 74 local units)
PHF = round(PH * S) + 8
M, CW, GAP, HUB, TOP = 8, 342, 16, 72, 14     # the margin, a card's width, the gap between cards, the question box and the space under it


def t(f, x, y, tex, col=INK, anchor="middle", w=None):
    return f.tex(x, y, tex, anchor, col, size=11, w=w)


def arr(f, x1, y1, x2, y2, col=FORCE, kind="force"):
    """A force (solid head) or a velocity or acceleration (open head) from (x1, y1) to the tip (x2, y2)."""
    if kind == "force": return f.arrow(x1, y1, x2, y2, col, 2.5, 8)
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, 2)
    for s in (1, -1):
        f.line(x2, y2, x2 - 8 * ux - s * 4.5 * uy, y2 - 8 * uy + s * 4.5 * ux, col, 2, cap="round")


def floor(f, y, rough=False, x0=8, x1=136):
    f.line(x0, y, x1, y, INK, 2.5, cap="round")
    if rough:
        for x in range(x0 + 4, x1 - 4, 9): f.line(x, y + 1, x - 5, y + 7, MUTED, 1.5, cap="round")


def box(f, cx, yb, w=28, h=20, fill=SAND_LIGHT):
    f.rect(cx - w / 2, yb - h, w, h, fill, "#a97a35", 2, 2)


def dim(f, x1, x2, y, tex, col=INK, label_dy=9):
    """A dimension line with ticks between x1 and x2 at height y, its label under it."""
    f.line(x1, y, x2, y, col, 1.5)
    for x in (x1, x2): f.line(x, y - 4, x, y + 4, col, 1.5)
    t(f, (x1 + x2) / 2, y + label_dy, tex, col)


def axes(f, x0, y0, x1, y1, xl, yl):
    """Two axes from the origin (x0, y0) to their ends (x1 right, y1 up), each named at its tip."""
    arr(f, x0, y0, x1, y0, INK, "motion"); arr(f, x0, y0, x0, y1, INK, "motion")
    t(f, x1 - 1, y0 + 9, xl, INK, "end"); t(f, x0 + 5, y1 - 2, yl, INK, "start")


def card_height(row):
    return 46 + max(1, len(row[1])) * 22 + (30 if row[5] else 0) + 6 + PHF


def _card(f, row, x0, y, h):
    sign, choice, law, pw, pic, wide = row
    f.rect(x0, y, CW, h, SURFACE, LINE, 1, 10, CARD)                          # the one frame
    f.tex(x0 + 14, y + 24, sign, "start", INK, size=19, w=CW - 28)
    for k, c in enumerate(choice): f.tex(x0 + 14, y + 56 + 22 * k, c, "start", MUTED, size=17, w=168)
    py = y + 56 + 22 * len(choice) + 6 if wide else y + 56
    px = x0 + 14 if wide else x0 + CW - 10 - pw
    f.rect(px, py - 12, pw, 24, ACCENT, ACCENT, 2, 8)
    f.tex(px + pw / 2, py + 1, law, "middle", WHITE, size=17, w=pw - 8)
    # the picture straight on the card, at its foot: level across a row of two
    f.add(f'<g transform="translate({n(x0 + 10 + (PW - 144 * S) / 2)},{n(y + h - PHF)}) scale({S})">'); pic(f); f.add("</g>")


def width(cols): return 2 * M + cols * CW + (cols - 1) * GAP


def kaavio(fid, aria, title, question, rows, cols=1):
    """The chart as one <svg class="fig-cols{cols}">: the question box over the whole width, then the cards in rows of
    `cols` in reading order (1 2 / 3 4); a last row that is not full starts from the left."""
    assert cols in (1, 2), "one column, or two for a wide screen (B 274: not three)"
    W = width(cols)
    groups = [rows[k:k + cols] for k in range(0, len(rows), cols)]
    hs = [max(card_height(r) for r in g) for g in groups]
    ys = [M + HUB + TOP + sum(hs[:k]) + TOP * k for k in range(len(groups))]
    f = Fig(fid if cols == 1 else f"{fid}-{cols}", ys[-1] + hs[-1] + M, aria, width=W, size=21, cls=f"fig-cols{cols}")
    f.rect(M, M, W - 2 * M, HUB, FOLD, LINE, 1, 12, HUB_BOX)
    f.tex(W / 2, M + 26, title, "middle", INK, w=330)
    f.tex(W / 2, M + 54, question, "middle", INK, size=17, w=340)
    for g, y, h in zip(groups, ys, hs):
        for c, r in enumerate(g): _card(f, r, M + c * (CW + GAP), y, h)
    return f.svg()


# ---- the compact chart: rows without frames (work queue 67; teacher 2026-12-06, B 300 and B 301 in docs/hyvaksynnat.md) ----
# The plan is docs/audits/2026-12-06-fy9-tunnistuskaavio-tiivis.md (mockup B). A unit moves from kaavio() to rivit() when its
# pictures are redrawn as icons (67.1 the pilots fy9-kaasut and fy9-liike, 67.2 and 67.3 the rest); kaavio() above stays
# for the units that have not moved.
#
#     def kartta(cols=1): return K.rivit("fy9ka-kartta", ARIA, r"\textbf{mistä tunnistan lain?}", r"\text{...}", rows(), cols)
#     FIGURES = {"kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3)}
#     LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}
#
# A row is (sign, choice, law, pill width, icon): the icon on the left, drawn straight into 64 x 64 units (no scaling),
# beside it the sign and under it the choice and the law's pill; a pill that does not fit beside the choice goes on a
# line of its own. No frame anywhere: a hairline in the page's line colour between the rows, the question a heading row
# without a box, and the chart stands on the page's own ground. Three layouts from the same rows, a column the same
# 336 units in each, so no text is smaller in three columns: one column (344 units; a phone and print), two (702; a
# tablet from 48 rem) and three (1060; from 64 rem, wider than the reading column); site.css "Recognition chart" shows
# one of them (svg.fig-rows1, -rows2, -rows3).
#
# The icon kit: four colours, in these icons only (B 301, 5; elsewhere the arrow colours of scripts/fbd.py hold): G
# outlines, axes and letters, O the quantity that acts or that the law is about (a force, heat, the graph's line), L the
# matter (a liquid, a gas, a body, the area under a graph) and Q the secondary (particles, a piston, an earlier state,
# heat given off). Colour never alone: every coloured mark has its symbol beside it, and the symbols are all G.
G, O, L, Q = "#1a4b2e", "#d76a10", "#dfe6d5", "#7d9a86"
HAIR = theme(stroke="var(--line,#e3dccb)")
RM, RCW, RGAP, IC, IGAP = 4, 336, 22, 64, 10      # the margin, a column's width, the gap between columns, the icon and the gap to its text
RTW = RCW - IC - IGAP                             # the width of a row's text
RPAD, SIGN_H, LINE_H, PILL_H = 4, 22, 26, 24      # the space over and under a row's content, the sign's line, the choice's line, the pill


def it(f, x, y, tex, anchor="middle", size=12, w=None):
    """A symbol in an icon, always in the outline colour."""
    return f.tex(x, y, tex, anchor, G, size=size, w=w or round(visible_len(tex) * size * 0.7 + 5))


def iarr(f, x1, y1, x2, y2, col=O, w=2, head=5.5):
    """An arrow of an icon: a round-capped shaft and an open head of two strokes at the tip (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    f.add(f'<path d="M{n(x1)},{n(y1)} L{n(x2)},{n(y2)}" fill="none" stroke="{col}" stroke-width="{w:g}" stroke-linecap="round"/>')
    p = [(x2 - head * math.cos(a + d), y2 - head * math.sin(a + d)) for d in (0.5, -0.5)]
    f.add(f'<path d="M{p[0][0]:.1f},{p[0][1]:.1f} L{n(x2)},{n(y2)} L{p[1][0]:.1f},{p[1][1]:.1f}" fill="none" stroke="{col}" stroke-width="{w:g}" stroke-linecap="round" stroke-linejoin="round"/>')


def iline(f, d, col=G, w=1.5, dash=None):
    """An outline path of an icon (round caps and joins)."""
    f.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:g}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")


def idots(f, pts, r=1.8):
    for x, y in pts: f.circle(x, y, r, Q, None)


def idim(f, x, y1, y2):
    """A vertical dimension line with end ticks."""
    iline(f, f"M{n(x)},{n(y1)} V{n(y2)} M{n(x - 3)},{n(y1)} h6 M{n(x - 3)},{n(y2)} h6", G, 1.2)


def iaxes(f, xl, yl, x0=9, y0=52, x1=61, y1=5):
    """The two axes of a graph icon from the origin (x0, y0), each named at its tip (yl may be None: the axis is named by its tick labels)."""
    iarr(f, x0, y0, x1, y0, G, 1.5, 4.5); iarr(f, x0, y0, x0, y1, G, 1.5, 4.5)
    it(f, x1 - 8, y0 + 8, xl)
    if yl: it(f, x0 + 8, y1 + 2, yl)


def _inline(row):
    """Does the pill fit beside the choice? An estimate of the choice's width in the language being drawn; the built page is measured by test_tunnistuskaavio.py."""
    return choice_width(row) + 8 + row[3] <= RTW


def choice_width(row):
    return math.ceil(visible_len(translate(row[1])) * 17 * 0.56 + 16)


def sign_lines(row):
    """The sign in the language being drawn, on one line, or on two when it is longer than the row's text (a translation
    is often longer: "acceleration from the velocity graph"): cut at the space nearest its middle."""
    tex = translate(row[0]); m = re.fullmatch(r"\\text\{([^{}]*)\}", tex)
    if not m or len(m.group(1)) * 18 * 0.45 + 6 <= RTW or " " not in m.group(1): return [tex]
    s = m.group(1); k = min((i for i, c in enumerate(s) if c == " "), key=lambda i: abs(i - len(s) / 2))
    return [rf"\text{{{s[:k]}}}", rf"\text{{{s[k + 1:]}}}"]


def _pill(law, mid):
    """The pill's height and where the law's centre goes from the pill's. KaTeX's line box hangs low in it (a subscript or a
    fraction's denominator reaches the foot): with `mid` the law is raised, and a fraction gets a taller pill."""
    if not mid: return PILL_H, 1
    return (PILL_H + 4, -1) if re.search(r"\\[td]?frac", law) else (PILL_H, -0.5)


def _text_height(row, mid=False):
    ph = _pill(row[2], mid)[0]
    return SIGN_H * len(sign_lines(row)) + LINE_H + (ph - PILL_H if _inline(row) else ph + 4)


def row_height(row, mid=False):
    return max(IC, _text_height(row, mid)) + 2 * RPAD


def _row(f, row, x0, y, h, slack=0, mid=False):
    sign, choice, law, pw, icon = row
    f.add(f'<g transform="translate({n(x0)},{n(y + (h - IC) / 2)})">'); icon(f); f.add("</g>")
    inline, lines = _inline(row), sign_lines(row)
    ph, dy = _pill(law, mid)
    tx, ty = x0 + IC + IGAP, y + (h - _text_height(row, mid)) / 2
    held = figlib.TEXTS, figlib.DECIMAL                  # the lines are in the page's language already
    figlib.TEXTS, figlib.DECIMAL = {}, "{,}"
    try:
        for k, line in enumerate(lines): f.tex(tx, ty + SIGN_H * (k + 0.5), line, "start", INK, size=18, w=RTW + slack)
    finally: figlib.TEXTS, figlib.DECIMAL = held
    ty += SIGN_H * len(lines)
    cy = ty + LINE_H / 2
    cw = choice_width(row)
    f.tex(tx, cy, choice, "start", MUTED, size=17, w=cw if inline else RTW)
    px, py = (tx + cw + 8, cy) if inline else (tx, ty + LINE_H + 2 + ph / 2)
    f.rect(px, py - ph / 2, pw, ph, G, None, 0, 7)
    f.tex(px + pw / 2, py + dy, law, "middle", WHITE, size=17, w=pw - 8)


def row_width(cols): return 2 * RM + cols * RCW + (cols - 1) * RGAP


def rivit(fid, aria, title, question, rows, cols=1, slack=0, qsize=17, mid=False):
    """The compact chart as one <svg class="fig-rows{cols}">: the question as a heading row (one line from two columns
    on, two lines in one column), a hairline under it, then the rows in `cols` columns in reading order (1 2 3 / 4 5 6)
    with a hairline under each; the rows of a line are as tall as the tallest of them. The boxes of the texts are estimates:
    where the built page measures a heading or a sign a few units wider (test_tunnistuskaavio.py), `slack` widens those boxes
    without moving anything; `qsize` sets the question smaller where one column cannot hold it in a language; `mid` centres the
    laws in their pills (_pill)."""
    assert cols in (1, 2, 3), "one column, two for a tablet or three for a wide screen (B 301, 3)"
    W = row_width(cols)
    head = 52 if cols == 1 else 30
    groups = [rows[k:k + cols] for k in range(0, len(rows), cols)]
    hs = [max(row_height(r, mid) for r in g) for g in groups]
    ys = [head + sum(hs[:k]) for k in range(len(groups))]
    f = Fig(fid if cols == 1 else f"{fid}-{cols}", ys[-1] + hs[-1] + 2, aria, width=W, size=19, cls=f"fig-rows{cols}")
    if cols == 1:
        f.tex(RM, 13, title, "start", INK, w=RCW); f.tex(RM, 37, question, "start", MUTED, size=qsize, w=RCW)
    else:
        tw = math.ceil(visible_len(translate(title)) * 19 * 0.56 + 10)
        f.tex(RM, 13, title, "start", INK, w=tw + slack); f.tex(RM + tw + 6, 14, question, "start", MUTED, size=qsize, w=W - 2 * RM - tw - 6)
    hair = lambda x, y, w: f.add(f'<path d="M{n(x)},{n(y)} h{n(w)}" fill="none" stroke="#e3dccb" stroke-width="1" {HAIR}/>')
    hair(RM, head - 0.5, W - 2 * RM)
    for g, y, h in zip(groups, ys, hs):
        for c, r in enumerate(g):
            x = RM + c * (RCW + RGAP)
            _row(f, r, x, y, h, slack, mid); hair(x, y + h - 0.5, RCW)
    return f.svg()
