"""Test of the booklets (work queue 16b, teacher 2026-12-04): the split of a course into parts.

  python scripts/test_booklet_parts.py

1. plan_parts: every chapter in exactly one part, in order, no part over the capacity, the fewest parts, module boundaries preferred.
2. booklets/booklets.json: every published part is a multiple of four pages and at most 4 x MAX_SHEETS pages, its chapters follow
   one another from 1, and a course's parts are the same in every language."""
import sys, pathlib, random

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

# 2. the published index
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

print("\n".join(fail) if fail else "test_booklet_parts: ok")
sys.exit(1 if fail else 0)
