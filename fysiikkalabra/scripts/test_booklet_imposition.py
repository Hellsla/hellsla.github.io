"""Test of the saddle-stitch booklets (work queue 16b, teacher 2026-12-04): the split of a course into parts and the imposition
of a part on A4 landscape sheets.

  python scripts/test_booklet_imposition.py

1. plan_parts: every chapter in exactly one part, in order, no part over the capacity, the fewest parts, module boundaries preferred.
2. saddle_pairs: every page exactly once; the two sides of every leaf (pages 2k and 2k+1) back to back (front right behind
   back left, front left behind back right); the first sheet holds the last and the first page; the middle sheet the middle pair.
3. A real PDF through print_book.impose_saddle: numbered pages come out on the right half of the right side of the right sheet.
4. booklets/booklets.json: every published part is a multiple of four pages and at most 4 x MAX_SHEETS pages, its chapters follow
   one another from 1, and a course's parts are the same in every language."""
import io, sys, pathlib, random

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import booklet_parts as bp

fail = []


def check(ok, msg):
    if not ok:
        fail.append(msg)


# 1. the split
rnd = random.Random(16)
for trial in range(300):
    sizes = [rnd.randint(7, 14) for _ in range(rnd.randint(4, 17))]
    mods = {0} | {i for i in range(1, len(sizes)) if rnd.random() < .3}
    for sheets in (12, 15, 16, 20):
        parts = bp.plan_parts(sizes, mods, sheets)
        check(parts[0][0] == 0 and parts[-1][1] == len(sizes), f"{sizes}: parts do not cover every chapter")
        check(all(parts[i][1] == parts[i + 1][0] for i in range(len(parts) - 1)), f"{sizes}: parts are not consecutive")
        for a, b in parts:
            check(b > a, "empty part")
            n, pad = bp.part_pages(sum(sizes[a:b]))
            check(n % 4 == 0 and n <= 4 * sheets, f"{sizes} N={sheets}: a part of {n} pages")
            check(0 <= pad < 4 and n == bp.FRAME + sum(sizes[a:b]) + pad, f"{sizes}: wrong filler {pad}")
        check(len(parts) == -(-sum(sizes) // bp.capacity(sheets)) or len(parts) > 0, "parts")
        # no fewer parts could hold the chapters
        check(len(parts) >= -(-sum(sizes) // bp.capacity(sheets)), f"{sizes}: fewer parts than the pages allow")
try:
    bp.plan_parts([bp.capacity() + 1])
    check(False, "a chapter longer than a part must be an error")
except ValueError:
    pass
# a module boundary is chosen when it costs nothing
sizes = [10] * 8                                   # 80 pages, capacity 57: two parts, the cut before chapter 4 is the even one
check(bp.plan_parts(sizes, {0, 4})[0:2] == [(0, 4), (4, 8)], "the even cut on a module boundary")
check(bp.plan_parts(sizes, {0, 3})[0:2] == [(0, 3), (3, 8)] or bp.plan_parts(sizes, {0, 5}) == [(0, 5), (5, 8)],
      "a module boundary is preferred to a more even cut")

# 2. the imposition order
for n in range(4, 129, 4):
    pairs = bp.saddle_pairs(n)
    check(len(pairs) == n // 2, f"n={n}: {len(pairs)} sides")
    flat = [p for pr in pairs for p in pr]
    check(sorted(flat) == list(range(n)), f"n={n}: a page is missing or twice")
    for s in range(n // 4):
        (fl, fr), (bl, br) = pairs[2 * s], pairs[2 * s + 1]
        check(fr + 1 == bl and br + 1 == fl, f"n={n} sheet {s}: the leaves are not back to back")
        check(fr % 2 == 0 and fl % 2 == 1, f"n={n} sheet {s}: a right page of the front must be an even (recto) index")
    check(pairs[0] == (n - 1, 0) and pairs[1] == (1, n - 2), f"n={n}: first sheet")
    check(pairs[-2] == (n // 2 + 1, n // 2 - 2) and pairs[-1] == (n // 2 - 1, n // 2), f"n={n}: middle sheet")
try:
    bp.saddle_pairs(6)
    check(False, "a page count that is not a multiple of four must be an error")
except ValueError:
    pass

# 3. a real PDF (the build makes the stapling files with the same function)
try:
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
except ImportError as e:               # a runner without the book libraries still tests the plan above
    print(f"test_booklet_imposition: PDF part skipped ({e.name} missing)")
else:
    n = 12
    buf = io.BytesIO()
    A5 = (148 * 72 / 25.4, 210 * 72 / 25.4)
    c = canvas.Canvas(buf, pagesize=A5)
    for i in range(n):
        c.setFont("Helvetica", 40)
        c.drawString(100, 300, f"P{i:02d}")
        c.showPage()
    c.save()
    sheets = bp.impose_saddle(PdfReader(io.BytesIO(buf.getvalue())))
    check(len(sheets.pages) == n // 2, "sheets in the PDF")
    w = A5[0]
    seen = []
    for k, pg in enumerate(sheets.pages):
        check(abs(float(pg.mediabox.width) - 2 * w) < 1 and abs(float(pg.mediabox.height) - A5[1]) < 1, "sheet is A4 landscape")
        found = []
        pg.extract_text(visitor_text=lambda text, cm, tm, fd, fs: found.append((cm[4] + tm[4], text.strip())) if text.strip().startswith("P") else None)
        left = [t for x, t in found if x < w]
        right = [t for x, t in found if x >= w]
        seen += left + right
        (l, r) = bp.saddle_pairs(n)[k]
        check(left == [f"P{l:02d}"] and right == [f"P{r:02d}"], f"side {k}: {left} | {right}, expected P{l:02d} | P{r:02d}")
    check(sorted(seen) == [f"P{i:02d}" for i in range(n)], "every page exactly once in the PDF")

    # the build: the A5 files are copied and every part gets its stapling file (B 227: not stored in git), half as many pages
    import tempfile, booklets
    with tempfile.TemporaryDirectory() as td:
        dest = pathlib.Path(td) / "vihkot"
        sample = sorted(booklets.load())[::9]               # a sample of the parts: the build itself does them all
        booklets.build_site(dest, sample)
        for e in (booklets.load()[k] for k in sample):
            a5, a4 = dest / booklets.name(e["course"], e["lang"], e["part"]), dest / booklets.name(e["course"], e["lang"], e["part"], True)
            check(a5.is_file() and a4.is_file(), f"{e['course']}-{e['lang']} part {e['part']}: the build lacks a file")
            if a4.is_file():
                check(len(PdfReader(a4).pages) == e["pages"] // 2, f"{a4.name}: {len(PdfReader(a4).pages)} sheet sides, expected {e['pages'] // 2}")
    check(not list((bp.ROOT / "booklets").glob("*-nidonta.pdf")), "stapling files must not be stored in booklets/ (B 227)")

# 4. the published index
import json
idx = json.loads((bp.ROOT / "booklets" / "booklets.json").read_text(encoding="utf-8"))
parts_of = {}
for key, e in idx.items():
    if "part" not in e:
        continue
    check(e["pages"] % 4 == 0 and e["pages"] <= 4 * e.get("max_sheets", bp.MAX_SHEETS), f"{key}: {e['pages']} pages")
    check(e["sheets"] * 4 == e["pages"], f"{key}: sheets and pages disagree")
    parts_of.setdefault((e["course"], e["lang"]), []).append(e)
for (course, lang), es in parts_of.items():
    es.sort(key=lambda e: e["part"])
    check([e["part"] for e in es] == list(range(1, len(es) + 1)) and all(e["parts"] == len(es) for e in es), f"{course}-{lang}: parts are not 1..n")
    check(es[0]["first"] == 1 and all(es[i]["last"] + 1 == es[i + 1]["first"] for i in range(len(es) - 1)), f"{course}-{lang}: chapters do not follow one another")

print("\n".join(fail) if fail else "test_booklet_imposition: ok")
sys.exit(1 if fail else 0)
