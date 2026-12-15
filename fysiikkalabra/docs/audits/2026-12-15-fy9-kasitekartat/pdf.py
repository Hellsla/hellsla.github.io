"""python3 pdf.py   kuvat/fy9-kasitekartat.pdf: every map on its own A4 page, as vector graphics with text that can be selected.

The print layout is the wide layout (K.grid) drawn at the width that fills the page best: for each width of
K.PRINT_WIDTHS (two or three columns of boxes) the map's height is computed, and the width that lets the map be printed
largest (limited by the page's width or its height) wins. Then the pictures are enlarged as far as the page's height
allows and the room that is left is spread between the branches, so a map with few boxes is printed large instead of
leaving the lower half of the page empty."""
import os, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K, render
MM = 96 / 25.4                               # CSS pixels in a millimetre
PAGE_W, PAGE_H, MARGIN, HEADER = 210, 297, 11, 17
AW, AH = (PAGE_W - 2 * MARGIN) * MM, (PAGE_H - 2 * MARGIN - HEADER) * MM      # the room a map has, in CSS pixels
MAX_SCALE = 1.15                             # a map is never enlarged more than this: text stays under about 17 pt
PICTURES = (1.8, 1.7, 1.6, 1.5, 1.4, 1.3, K.GRID["PS"])      # the picture scales a page tries, the layout's own last
MAX_GAP, MAIN_SHARE = 44, 1.5                # spread(): the most a gap between branches grows, and how much more a gap between main concepts gets
CSS = f"""@page{{size:A4;margin:0}}html,body{{margin:0;padding:0;background:#f7f3ec;color:{K.INK};font-family:KaTeX_Main,'Times New Roman',serif}}
.page{{width:{PAGE_W}mm;height:{PAGE_H}mm;box-sizing:border-box;padding:{MARGIN}mm;page-break-after:always;overflow:hidden;background:#f7f3ec}}
.page:last-child{{page-break-after:auto}}header{{height:{HEADER}mm;display:flex;justify-content:space-between;align-items:flex-start}}
h1{{font-size:19pt;line-height:1.1;margin:0;color:{K.ACCENT};font-weight:700}}.sub{{font-size:10pt;color:{K.COND};margin:1.5mm 0 0}}.nro{{font-size:10pt;color:{K.COND};margin:1.5mm 0 0}}
.map{{margin:0 auto}}svg{{display:block;width:100%;height:auto}}.fig-tex{{line-height:1.25;white-space:nowrap}}.fig-tex .katex{{font-size:1em}}"""


def best(mains):
    """(scale, width, height): the layout at the width that prints largest on the page (a width the layout has remarks on only when no other is left)."""
    out = []
    for W in K.PRINT_WIDTHS:
        H, found = K.grid_height(mains, W)
        out.append((bool(found), -round(min(AW / W, AH / H, MAX_SCALE) / 0.03), -W, H))      # scales within 3 %: the wider layout, which fills the page's width
    bad, _, W, H = min(out)
    return min(AW / -W, AH / H, MAX_SCALE), -W, H


def spread(mains, s, W, H):
    """The gaps between rows of boxes and between main concepts that use the height the page still has: a map limited
    by the page's width would leave the foot of the page empty, so the leftover is shared out between its rows
    (at most MAX_GAP more per gap, so that a branch still reads as one group with its main concept)."""
    wider = K.grid_height(mains, W, (20 + 10, 30 + MAIN_SHARE * 10))[0] - H          # what ten units more per gap add to the height
    d = clamp((AH / s - H) / (wider / 10), 0, MAX_GAP) if wider > 0 else 0
    return (20 + d, 30 + MAIN_SHARE * d)


def clamp(v, lo, hi): return max(lo, min(hi, v))


def main():
    pages, rows = [], []
    for i, uid in enumerate(K.ORDER, 1):
        mod = render.prepare(uid); s, W, H = best(mod.MAINS)
        for ps in PICTURES:                  # a page with room to spare gets larger pictures before wider gaps
            K.GRID["PS"] = ps; h, found = K.grid_height(mod.MAINS, W)
            if ps == PICTURES[-1] or (not found and h * s <= AH): H = h; break
        gaps = spread(mod.MAINS, s, W, H)
        svg = K.grid(f"kk-pdf-{i}", K.TITLES[uid] + ": käsitekartta.", mod.MAINS, W, name="kasitekartta-pdf", gaps=gaps)
        H = float(re.search(r'viewBox="0 0 \S+ (\S+)"', svg).group(1))
        pages.append(f'<section class="page"><header><div><h1>{K.TITLES[uid]}</h1><p class="sub">FY9 Kertaus · käsitekartta</p></div>'
                     f'<p class="nro">{i} / {len(K.ORDER)}</p></header><div class="map" style="width:{W * s / MM:.2f}mm">{svg}</div></section>')
        K.GRID["PS"] = PICTURES[-1]; rows.append((uid, W, s, (AH - H * s) / MM)); print(f"{uid}: leveys {W}, mittakaava {s:.2f}, kaava {K.GRID['form'] * s * 0.75:.1f} pt, kuvat {ps:.2f}, tyhjää alla {(AH - H * s) / MM / 10:.1f} cm")
    tmp = tempfile.mkdtemp(prefix="kk-"); html = os.path.join(tmp, "kartat.html")
    head = render.HEAD.split('<link rel="stylesheet" href="file://' + render.TEMPLATES + '/site.css">')
    open(html, "w").write(head[0] + head[1].split("<style>")[0] + f"<style>{CSS}</style></head><body>" + "".join(pages) + render.TAIL.replace("</article>", ""))
    out = os.path.join(HERE, "kuvat", "fy9-kasitekartat.pdf"); render.node("pdf", html, out)
    print(f"{len(pages)} sivua -> {out} ({os.path.getsize(out) / 1e6:.1f} Mt)")
    return rows


if __name__ == "__main__": main()
