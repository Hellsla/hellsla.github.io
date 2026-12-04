"""The pure part of the booklets (work queue 16b, teacher 2026-12-04): how a course is split into parts that a saddle-stitch
finisher can fold and staple, and how the pages of a part are imposed on A4 sheets. No browser, no PDF library at import,
so scripts/test_booklet_imposition.py can run it anywhere.

A part is: front cover, inside cover (the course contents), the chapters, blank filler pages, back cover. Its page count is
a multiple of four and at most 4 x MAX_SHEETS (the finisher's limit: "up to 60 pages" = 15 A4 sheets, teacher 2026-12-04).
The frame (front cover, inside cover, back cover) takes FRAME pages; the chapters get the rest.
"""
import json, pathlib

MAX_SHEETS = 15            # A4 sheets in one stapled booklet (teacher 2026-12-04: 60 pages); change here only
FRAME = 3                  # front cover, inside cover (contents), back cover
ROOT = pathlib.Path(__file__).resolve().parent.parent


def capacity(max_sheets=MAX_SHEETS):
    """Chapter pages that fit in one part."""
    return 4 * max_sheets - FRAME


def part_pages(chapter_pages):
    """(A5 pages of the part, blank filler pages) for a part holding `chapter_pages` pages of chapters."""
    n = -(-(chapter_pages + FRAME) // 4) * 4
    return n, n - FRAME - chapter_pages


def module_starts(course):
    """Indices of the chapters (lessons) that start a module (curriculum.json `themes`)."""
    cur = json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))
    ids = [l["id"] for l in cur[course]["lessons"]]
    return {ids.index(t["first"]) for t in cur[course].get("themes", []) if t["first"] in ids}


def plan_parts(sizes, module_start=(), max_sheets=MAX_SHEETS):
    """Cut the chapters (their page counts `sizes`, in order) into consecutive parts of at most capacity() pages.
    Fewest parts first; then the fewest cuts that split a module (a cut before chapter i is on a module boundary when i is in
    `module_start`); then the most even parts. Returns the list of (first chapter, end chapter) pairs (end exclusive). A chapter is
    never split, so a chapter longer than the capacity is an error."""
    cap, n = capacity(max_sheets), len(sizes)
    if max(sizes) > cap:
        raise ValueError(f"a chapter of {max(sizes)} pages does not fit a part of {cap} chapter pages")
    pre = [0]
    for s in sizes:
        pre.append(pre[-1] + s)
    mods = set(module_start)
    k = -(-pre[-1] // cap)

    def search(k):
        best = None

        def rec(start, left, cuts):
            nonlocal best
            if left == 1:
                if pre[n] - pre[start] > cap:
                    return
                bounds = [0] + cuts + [n]
                ps = [pre[bounds[i + 1]] - pre[bounds[i]] for i in range(len(bounds) - 1)]
                key = (sum(1 for c in cuts if c not in mods), sum((p - pre[n] / len(ps)) ** 2 for p in ps))
                if best is None or key < best[0]:
                    best = (key, bounds)
                return
            for c in range(start + 1, n):
                if pre[c] - pre[start] > cap:
                    break
                rec(c, left - 1, cuts + [c])
        rec(0, k, [])
        return best

    while True:
        b = search(k)
        if b:
            bounds = b[1]
            return [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
        k += 1


def saddle_pairs(n):
    """Imposition of a booklet of `n` pages (a multiple of four, pages 0..n-1 in reading order) on A4 landscape sheets printed
    double-sided, turned on the short edge. Returns one (left, right) pair of page indices per sheet side, in print order:
    sheet s front = (n-1-2s, 2s), back = (2s+1, n-2-2s). Folded in the middle, the pages 2s and 2s+1 are the two sides of one leaf,
    so are n-2-2s and n-1-2s."""
    if n % 4:
        raise ValueError("a saddle-stitch booklet has a multiple of four pages")
    out = []
    for s in range(n // 4):
        out.append((n - 1 - 2 * s, 2 * s))
        out.append((2 * s + 1, n - 2 - 2 * s))
    return out


def impose_saddle(src):
    """The pages of `src` (a pypdf PdfReader of a multiple of four equal pages, A5) imposed for saddle stitch on A4 landscape sheets,
    double-sided, turned on the short edge, in the order of saddle_pairs(). Returns a pypdf PdfWriter. The build makes the stapling
    files of the booklets with it from the A5 files in booklets/ (work queue 16b, B 227: they are not stored in git)."""
    from pypdf import PageObject, PdfWriter, Transformation
    pages = list(src.pages)
    w, h = float(pages[0].mediabox.width), float(pages[0].mediabox.height)
    out = PdfWriter()
    for left, right in saddle_pairs(len(pages)):
        s = PageObject.create_blank_page(width=2 * w, height=h)
        s.merge_transformed_page(pages[left], Transformation())
        s.merge_transformed_page(pages[right], Transformation().translate(w, 0))
        out.add_page(s).compress_content_streams()
    out.compress_identical_objects()
    return out
