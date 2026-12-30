"""units.py: the components (data-fx) of a course unit are checked in every text of the unit.

  python scripts/test_units.py

The case that got through (fy14-iron-curtain, found 2026-12-23): a component's data inside inquiry.json is JSON inside JSON, and
one formula was escaped once too little. units.js cannot parse such data, so the task was empty on the published page, and
units.py check said nothing, because it searched the source, where every quote is escaped. A made-up unit folder holds
the same mistake here; no unit of the site is read, so the test does not depend on their content."""
import json, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import units

fails = 0
def check(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": {detail}")); fails += not ok

def component(data, kind="match"): return f'<div class="fx" data-fx="{kind}" id="t"><script type="application/json">{data}</script></div>'

def errors(inquiry=None, md=None, raw=None):
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t)
        if inquiry is not None: (d / "inquiry.json").write_text(json.dumps(inquiry))
        if raw is not None: (d / "inquiry.json").write_text(raw)
        if md is not None: (d / "unit.md").write_text(md)
        return units.component_errors(units.component_texts(d), "FY14")

GOOD = json.dumps({"prompt": "Sort.", "items": [{"text": r"about $1\,\text{keV}$", "answer": "a"}]})
BAD = GOOD.replace("\\\\", "\\")                              # the formula with one backslash: \\, is no JSON escape
act = lambda text: {"activities": [{"id": "a", "text": "Before."}, {"id": "b", "text": text}]}

check("the made-up mistake is one", BAD != GOOD and r"$1\,\text" in BAD, BAD)
check("good data in inquiry.json passes", errors(act("Sort them.\n\n" + component(GOOD))) == [], errors(act(component(GOOD))))
e = errors(act("Sort them.\n\n" + component(BAD)))
check("broken data in inquiry.json is an error", len(e) == 1 and "not JSON" in e[0], e)
check("the error names the file and the activity", bool(e) and e[0].startswith("inquiry.json activities[1].text"), e)
e = errors(act(component(GOOD) + component(BAD) + component(BAD)))
check("every broken component is reported", len(e) == 2, e)
e = errors(act(component(GOOD, "no-such-kind")))
check("an unknown component in inquiry.json is an error", len(e) == 1 and "no-such-kind" in e[0], e)
e = errors(md="# T\n\n" + component(BAD))
check("broken data in unit.md is still an error", len(e) == 1 and e[0].startswith("unit.md"), e)
check("good data in unit.md passes", errors(md="# T\n\n" + component(GOOD)) == [])
check("an inquiry.json that is not JSON does not stop the check", errors(raw="{") == [])

# A carry over a teacher-approved figure hashes an old commit (read=): a picture changed since must be read from that
# commit, but only when every figure drawn on it is approved; another picture still counts as the working tree has it,
# so a page whose unapproved picture changed never matches (work queue 117.10).
import courses, figimage, investigations, reviews

def picture_hashes(m, iid, ref, approved, retired=False):
    """(hash now, hash of a "commit" whose picture at `ref` differs) with the figures on the picture named in `approved`.
    retired: nothing is drawn on the picture any more; only the commit's layout has its row."""
    saved = courses.pic_refs_in, figimage.is_base, figimage.bases, reviews.approved
    courses.pic_refs_in = lambda texts: [ref]
    figimage.is_base = lambda r: r == ref and not retired
    figimage.bases = lambda: {} if retired else {ref: list(approved)}
    reviews.approved = lambda fid: approved[fid]
    path = courses.pic_source(ref).relative_to(m.ROOT).as_posix()
    course = ref.split("/")[1]
    rows = "".join(f"{fid}\tdiagram\t{ref.rsplit('/', 1)[1]}\n" for fid in approved)
    def old(rel, binary=False):
        if rel == f"lessons/{course.upper()}/ASETTELU.tsv": return rows
        return b"the picture before" if rel == path else reviews.WorkTree().read(rel, binary)
    try: return m.content_hash(iid, "en" if m is units else "fi"), m.content_hash(iid, "en" if m is units else "fi", read=old)
    finally: courses.pic_refs_in, figimage.is_base, figimage.bases, reviews.approved = saved

for m, iid, ref in ((units, "fy14-fotoni", "pics/fy14/fy14-fotoni-hero.webp"), (investigations, "fy10-hissi", "pics/fy10/fy10-hissi-hero.webp")):
    now, then = picture_hashes(m, iid, ref, {"a/b": True})
    check(f"{m.__name__}: an old commit is hashed with its own picture", now != then, (now, then))
    now, then = picture_hashes(m, iid, ref, {"a/b": False})
    check(f"{m.__name__}: a changed picture of an unapproved figure never matches", now == then, (now, then))
    now, then = picture_hashes(m, iid, ref, {"a/b": True, "a/c": False})
    check(f"{m.__name__}: nor one that an unapproved figure shares", now == then, (now, then))
    now, then = picture_hashes(m, iid, ref, {"a/b": True}, retired=True)
    check(f"{m.__name__}: a commit's picture that nothing stands on now counts for that commit", now != then, (now, then))
    now, then = picture_hashes(m, iid, ref, {"a/b": False}, retired=True)
    check(f"{m.__name__}: but not when its figure is unapproved", now == then, (now, then))

print(f"{fails} failure(s)" if fails else "units.py components and picture hashes: ok")
sys.exit(1 if fails else 0)
