"""CI guard of the frozen booklet content (work queue 45b, teacher 2026-12-04, B 229 decision 6).

Once docs/painos/2027/jaadytys.json says `"active": true` (the coordinator switches it on when FY8's booklet is printed), a
pull request that changes the frozen content of FY1-FY8 needs an added row in docs/painos/2027/korjaukset.tsv (an error fixed
at once) or docs/painos/2027/ehdotukset.tsv (an improvement for the yearly round) naming the changed chapter.

Frozen content = what a booklet prints (theory, examples, formulas, figures) in fi and en; fi-easy follows fi:
  content/<fi|en|fi-easy>/FY1..FY8/<chapter>/lesson.md   the chapter text
  content/en/FY1..FY8/<chapter>/figures.json              the translated words of its figures
  lessons/FY1..FY8/<chapter>/figures.py                   the figures' drawing code
  assets/pics/fy1..fy8/**                                 pictures (the chapter is the row's `lesson`; "*" or the course covers a picture)
Not frozen: exercises, Sovella, exams, simulations, FY9, FY10, FY14, Ahjo, LUMA-tutor, site technology.

  python scripts/painos_vartija.py [<base-ref>]   exit 1 when the guard is active and a changed chapter has no row
"""
import csv, io, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / "docs" / "painos" / "2027"
SWITCH, FIXES, PROPOSALS = (DIR / n for n in ("jaadytys.json", "korjaukset.tsv", "ehdotukset.tsv"))
REL = {p: p.relative_to(ROOT).as_posix() for p in (SWITCH, FIXES, PROPOSALS)}
FROZEN = (
    re.compile(r"content/(?:fi|en|fi-easy)/(FY[1-8])/([^/]+)/lesson\.md"),
    re.compile(r"content/en/(FY[1-8])/([^/]+)/figures\.json"),
    re.compile(r"lessons/(FY[1-8])/([^/]+)/figures\.py"),
)
PIC = re.compile(r"assets/pics/fy([1-8])/.+")


def frozen(path):
    """(course, chapter or None) when `path` (relative to fysiikkalabra/) is frozen booklet content, else None."""
    for rx in FROZEN:
        m = rx.fullmatch(path)
        if m: return m.group(1), m.group(2)
    m = PIC.fullmatch(path)
    return (f"FY{m.group(1)}", None) if m else None


def active(text=None):
    try: return json.loads(SWITCH.read_text(encoding="utf-8") if text is None else text).get("active") is True
    except (OSError, ValueError): return False


def added_rows(old, new):
    """Rows of tsv text `new` that `old` does not have."""
    def rows(t): return [r for r in csv.DictReader(io.StringIO(t), delimiter="\t") if any((v or "").strip() for v in r.values())]
    seen = [tuple(sorted(r.items())) for r in rows(old)]
    return [r for r in rows(new) if tuple(sorted(r.items())) not in seen]


def check(changed, rows, on):
    """Problems (strings) for the changed paths given the added rows; none when the guard is off or nothing frozen changed.
    A row covers a chapter by its `lesson`; lesson `*` covers every picture (and chapter) of its `course`."""
    if not on: return []
    lessons = {(r.get("lesson") or "").strip() for r in rows}
    whole = {(r.get("course") or "").strip() for r in rows if (r.get("lesson") or "").strip() == "*"}
    out = []
    for p in sorted(changed):
        f = frozen(p)
        if not f: continue
        course, chapter = f
        if course in whole or (chapter and chapter in lessons): continue
        out.append(f"{p}: frozen booklet content changed ({chapter or course}) with no added row in {REL[FIXES]} or {REL[PROPOSALS]} naming it")
    return out


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def main(argv):
    base = argv[0] if argv else "origin/main"
    mb = git("merge-base", base, "HEAD").strip()
    changed = [l for l in git("diff", "--name-only", "--relative", mb, "HEAD", "--", ".").splitlines() if l]
    show = lambda ref, rel: subprocess.run(["git", "show", f"{ref}:fysiikkalabra/{rel}"], cwd=ROOT, capture_output=True, text=True).stdout
    rows = added_rows(show(mb, REL[FIXES]), (ROOT / REL[FIXES]).read_text(encoding="utf-8")) \
         + added_rows(show(mb, REL[PROPOSALS]), (ROOT / REL[PROPOSALS]).read_text(encoding="utf-8"))
    on = active(show(mb, REL[SWITCH]) or None)   # the base's switch: the pull request that flips it is not held by it
    problems = check(changed, rows, on)
    n = sum(1 for p in changed if frozen(p))
    print(f"painos guard: {'ACTIVE' if on else 'inactive'}; {n} frozen file(s) changed; {len(rows)} row(s) added")
    for p in problems: print("FAIL", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
