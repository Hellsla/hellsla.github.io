"""The pure part of the booklets (work queue 16b, teacher 2026-12-04): how a course is split into parts that a saddle-stitch
finisher can fold and staple, and its A4 sheet count. No browser, no PDF library at import,
so scripts/test_booklet_parts.py can run it anywhere.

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
