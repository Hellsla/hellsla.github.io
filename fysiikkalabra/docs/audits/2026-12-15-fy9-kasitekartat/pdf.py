"""python3 pdf.py   kuvat/fy9-kasitekartat.pdf: every map on its own A4 page, as vector graphics with text that can be selected.

The print layout is the wide layout (K.grid) with less air (TIGHT) and the small print (the rows under a formula and the
legend) set larger than on the screen, so that it is at least SMALL_PT points on the paper. For each size of the small
print (SMALL) and each width of K.PRINT_WIDTHS (two or three columns of boxes) the map's height is computed; the
candidates the layout has no remark on (a row that no longer fits in its box) are compared: the largest map whose small
print is at least SMALL_PT, or, when none reaches it, the one with the largest small print. Then the pictures are
enlarged as far as the page's height allows and the room that is left is spread between the branches, so a map with
few boxes is printed large instead of leaving the lower half of the page empty. Each page's sizes in points are printed."""
import os, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K, render
MM = 96 / 25.4                               # CSS pixels in a millimetre
PAGE_W, PAGE_H, MARGIN, HEADER = 210, 297, 7, 9
AW, AH = (PAGE_W - 2 * MARGIN) * MM, (PAGE_H - 2 * MARGIN - HEADER) * MM      # the room a map has, in CSS pixels
MAX_SCALE = 1.15                             # a map is never enlarged more than this: text stays under about 17 pt
SMALL_PT = 8.0                               # the least the small print should be on the paper (teacher 2026-12-15)
SMALL = (14, 14.4, 14.8, 15.2, 15.6, 16, 16.4, 16.8)      # the sizes tried for the small print (14 on the screen), in the layout's units
TIGHT = dict(main=14, rail=5, stub=10, cond=1.32, see=1.4)      # the air of a printed page (K.AIR on the screen)
GAPS = (12, 18)                              # the least space between two rows of boxes and between two main concepts
BASE = (1.3, K.GRID["PS"])                   # the least picture scale of a page: 1.3 lifts a picture's labels to SMALL_PT
PICTURES = (1.8, 1.7, 1.6, 1.5, 1.4, 1.3)    # the larger picture scales a page with room to spare tries
MAX_GAP, MAIN_SHARE = 84, 1.5                # spread(): the most a gap between branches grows, and how much more a gap between main concepts gets
CSS = f"""@page{{size:A4;margin:0}}html,body{{margin:0;padding:0;background:#f7f3ec;color:{K.INK};font-family:KaTeX_Main,'Times New Roman',serif}}
.page{{width:{PAGE_W}mm;height:{PAGE_H}mm;box-sizing:border-box;padding:{MARGIN}mm;page-break-after:always;overflow:hidden;background:#f7f3ec}}
.page:last-child{{page-break-after:auto}}header{{height:{HEADER}mm;display:flex;justify-content:space-between;align-items:baseline}}
h1{{font-size:15pt;line-height:1.1;margin:0;color:{K.ACCENT};font-weight:700}}.nro{{font-size:9pt;color:{K.COND};margin:0}}
.map{{margin:0 auto}}svg{{display:block;width:100%;height:auto}}.fig-tex{{line-height:1.25;white-space:nowrap}}.fig-tex .katex{{font-size:1em}}"""


def labels(mains, W):
    """The smallest scale a picture is drawn at (its labels are 12 units or more)."""
    svg = K.grid("kk-koe", "", mains, W, gaps=GAPS)
    return min(float(x) for x in re.findall(r'kk-pic" transform="[^"]*scale\(([\d.]+)\)', svg))


def best(mains):
    """(scale, width, height, small print, picture scale): the candidate that prints largest with small print of at
    least SMALL_PT and, when it can be had, picture labels of SMALL_PT too; when none reaches it, the one whose small
    print is largest on the paper. A candidate the layout has a remark on (a row that does not fit) is not used."""
    out = []
    for ps in BASE:
        K.GRID["PS"] = ps
        for c in SMALL:
            K.GRID["cond"] = K.AIR["legend"] = c
            for W in K.PRINT_WIDTHS:
                keep = list(K.PROBLEMS); H, found = K.grid_height(mains, W, GAPS)
                if found: continue
                s = min(AW / W, AH / H, MAX_SCALE); lab = 12 * labels(mains, W) * s * 0.75; K.PROBLEMS[:] = keep
                out.append((min(round(c * s * 0.75, 2), SMALL_PT), min(round(lab, 1), SMALL_PT), round(s / 0.02), W, -c, s, H, ps))
    if not out: sys.exit("pdf.py: kartta ei mahdu sivulle ilman huomautuksia")
    o = max(out); return o[5], o[3], o[6], -o[4], o[7]


def spread(mains, s, W, H):
    """The gaps between rows of boxes and between main concepts that use the height the page still has: a map limited
    by the page's width would leave the foot of the page empty, so the leftover is shared out between its rows
    (at most MAX_GAP more per gap, so that a branch still reads as one group with its main concept)."""
    wider = K.grid_height(mains, W, (GAPS[0] + 10, GAPS[1] + MAIN_SHARE * 10))[0] - H          # what ten units more per gap add to the height
    d = clamp((AH / s - H) / (wider / 10), 0, MAX_GAP) if wider > 0 else 0
    return (GAPS[0] + d, GAPS[1] + MAIN_SHARE * d)


def clamp(v, lo, hi): return max(lo, min(hi, v))


def main():
    pages, rows = [], []; air, cond = dict(K.AIR), K.GRID["cond"]; K.AIR.update(TIGHT)
    for i, uid in enumerate(K.ORDER, 1):
        mod = render.prepare(uid); s, W, H, c, base = best(mod.MAINS); K.GRID["cond"] = K.AIR["legend"] = c; ps = base
        for q in PICTURES:                   # a page with room to spare gets larger pictures before wider gaps
            if q <= base: break
            K.GRID["PS"] = q; h, found = K.grid_height(mod.MAINS, W, GAPS)
            if not found and h * s <= AH: H, ps = h, q; break
        K.GRID["PS"] = ps
        gaps = spread(mod.MAINS, s, W, H)
        svg = K.grid(f"kk-pdf-{i}", K.TITLES[uid] + ": käsitekartta.", mod.MAINS, W, name="kasitekartta-pdf", gaps=gaps)
        H = float(re.search(r'viewBox="0 0 \S+ (\S+)"', svg).group(1)); labels = [float(x) for x in re.findall(r'kk-pic" transform="[^"]*scale\(([\d.]+)\)', svg)]
        pages.append(f'<section class="page"><header><h1>{K.TITLES[uid]}</h1><p class="nro">FY9 Kertaus · käsitekartta · {i} / {len(K.ORDER)}</p></header>'
                     f'<div class="map" style="width:{W * s / MM:.2f}mm">{svg}</div></section>')
        pt = lambda px: px * s * 0.75
        rows.append((uid, W, s, pt(c), pt(12 * min(labels)), (AH - H * s) / MM))
        print(f"{uid}: leveys {W}, mittakaava {s:.2f}, pienin teksti {pt(c):.1f} pt (kuvateksti), nimi {pt(K.GRID['name']):.1f} pt, kaava {pt(K.GRID['form']):.1f} pt, "
              f"kuvan pienin nimiö {pt(12 * min(labels)):.1f} pt, kuvat {ps:.2f}, tyhjää alla {(AH - H * s) / MM / 10:.1f} cm")
        K.GRID["PS"] = BASE[-1]
    K.AIR.clear(); K.AIR.update(air); K.GRID["cond"] = cond
    tmp = tempfile.mkdtemp(prefix="kk-"); html = os.path.join(tmp, "kartat.html")
    head = render.HEAD.split('<link rel="stylesheet" href="file://' + render.TEMPLATES + '/site.css">')
    open(html, "w").write(head[0] + head[1].split("<style>")[0] + f"<style>{CSS}</style></head><body>" + "".join(pages) + render.TAIL.replace("</article>", ""))
    out = os.path.join(HERE, "kuvat", "fy9-kasitekartat.pdf"); render.node("pdf", html, out)
    print(f"{len(pages)} sivua -> {out} ({os.path.getsize(out) / 1e6:.1f} Mt)")
    return rows


if __name__ == "__main__": main()
