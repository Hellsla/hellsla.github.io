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
import math
from figlib import Fig, INK, MUTED, WHITE, SAND_LIGHT, theme, n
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
