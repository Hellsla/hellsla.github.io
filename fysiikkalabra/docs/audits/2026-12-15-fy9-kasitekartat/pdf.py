"""python3 pdf.py   kuvat/fy9-kasitekartat.pdf: every map on its own A4 page, as vector graphics with text that can be selected.

The print layout is the tree drawn at the width that fills the page best: for each width of K.PRINT_WIDTHS the tree's
height is computed, and the width that lets the map be printed largest (limited by the page's width or its height) wins.
A narrow tree puts the boxes of a branch under each other, so a map with few boxes is printed large instead of leaving
the lower half of the page empty."""
import os, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K, render
MM = 96 / 25.4                               # CSS pixels in a millimetre
PAGE_W, PAGE_H, MARGIN, HEADER = 210, 297, 11, 17
AW, AH = (PAGE_W - 2 * MARGIN) * MM, (PAGE_H - 2 * MARGIN - HEADER) * MM      # the room a map has, in CSS pixels
MAX_SCALE = 1.15                             # a map is never enlarged more than this: text stays under about 17 pt
MAX_GAP, MAIN_SHARE = 26, 1.8                # spread(): the most a gap between branches grows, and how much more a gap between main concepts gets
CSS = f"""@page{{size:A4;margin:0}}html,body{{margin:0;padding:0;background:#f7f3ec;color:{K.INK};font-family:KaTeX_Main,'Times New Roman',serif}}
.page{{width:{PAGE_W}mm;height:{PAGE_H}mm;box-sizing:border-box;padding:{MARGIN}mm;page-break-after:always;overflow:hidden;background:#f7f3ec}}
.page:last-child{{page-break-after:auto}}header{{height:{HEADER}mm;display:flex;justify-content:space-between;align-items:flex-start}}
h1{{font-size:19pt;line-height:1.1;margin:0;color:{K.ACCENT};font-weight:700}}.sub{{font-size:10pt;color:{K.COND};margin:1.5mm 0 0}}.nro{{font-size:10pt;color:{K.COND};margin:1.5mm 0 0}}
.map{{margin:0 auto}}svg{{display:block;width:100%;height:auto}}.fig-tex{{line-height:1.25;white-space:nowrap}}.fig-tex .katex{{font-size:1em}}"""


def best(mains):
    """(scale, width, height): the tree at the width that prints largest on the page."""
    out = None
    for W in K.PRINT_WIDTHS:
        H, over = K.tree_height(mains, W)
        if over: continue
        s = min(AW / W, AH / H, MAX_SCALE)
        if out is None or s > out[0] + 1e-6: out = (s, W, H)
    return out


def spread(mains, s, H):
    """The gaps between branches and between main concepts that use the height the page still has: a map limited by
    the page's width would leave the foot of the page empty, so the leftover is shared out between its branches
    (at most MAX_GAP more per gap, so that a branch still reads as one group with its main concept)."""
    nb, nm = sum(len(m["branches"]) - 1 for m in mains), len(mains) - 1
    left = AH / s - H
    d = clamp(left / (nb + MAIN_SHARE * nm), 0, MAX_GAP) if nb + nm else 0
    return (18 + d, 30 + MAIN_SHARE * d)


def clamp(v, lo, hi): return max(lo, min(hi, v))


def main():
    pages, rows = [], []
    for i, uid in enumerate(K.ORDER, 1):
        mod = render.prepare(uid); s, W, H = best(mod.MAINS)
        gaps = spread(mod.MAINS, s, H)
        svg = K.tree(f"kk-pdf-{i}", K.TITLES[uid] + ": käsitekartta.", mod.MAINS, W, name="kasitekartta-pdf", gaps=gaps)
        H = float(re.search(r'viewBox="0 0 \S+ (\S+)"', svg).group(1))
        pages.append(f'<section class="page"><header><div><h1>{K.TITLES[uid]}</h1><p class="sub">FY9 Kertaus · käsitekartta</p></div>'
                     f'<p class="nro">{i} / {len(K.ORDER)}</p></header><div class="map" style="width:{W * s / MM:.2f}mm">{svg}</div></section>')
        rows.append((uid, W, s, (AH - H * s) / MM)); print(f"{uid}: leveys {W}, mittakaava {s:.2f}, kaava {K.TREE['form'] * s * 0.75:.1f} pt, tyhjää alla {(AH - H * s) / MM / 10:.1f} cm")
    tmp = tempfile.mkdtemp(prefix="kk-"); html = os.path.join(tmp, "kartat.html")
    head = render.HEAD.split('<link rel="stylesheet" href="file://' + render.TEMPLATES + '/site.css">')
    open(html, "w").write(head[0] + head[1].split("<style>")[0] + f"<style>{CSS}</style></head><body>" + "".join(pages) + render.TAIL.replace("</article>", ""))
    out = os.path.join(HERE, "kuvat", "fy9-kasitekartat.pdf"); render.node("pdf", html, out)
    print(f"{len(pages)} sivua -> {out} ({os.path.getsize(out) / 1e6:.1f} Mt)")
    return rows


if __name__ == "__main__": main()
