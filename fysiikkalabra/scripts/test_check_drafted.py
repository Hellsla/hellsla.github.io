"""check_drafted.py: a unit reviewed on the base and not reviewed now fails, in every language (work queue 103.3).
Usage: python scripts/test_check_drafted.py
Makes two copies of a small project (the base and the changed one) with the lesson fy3-3 in Finnish and English."""
import contextlib, io, json, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
sys.path.insert(0, str(HERE))
import check_drafted as cd
LESSON = "fy3-3"
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {detail[:600]}"))
    if not cond: failures.append(name)


def project():
    tmp = pathlib.Path(tempfile.mkdtemp())
    for lang in ("fi", "en"):
        shutil.copytree(SRC / "content" / lang / "FY3" / LESSON, tmp / "content" / lang / "FY3" / LESSON, ignore=shutil.ignore_patterns("review"))
    shutil.copytree(SRC / "lessons/FY3" / LESSON, tmp / "lessons/FY3" / LESSON, ignore=shutil.ignore_patterns("__pycache__"))
    for f in ("glossary.json", "curriculum.json", "competencies.json", "local-courses.json"): shutil.copy(SRC / f, tmp / f)
    shutil.copytree(SRC / "scripts", tmp / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
    for d in ("templates", "lang", "assets/pics"): shutil.copytree(SRC / d, tmp / d)
    (tmp / "tests/sims").mkdir(parents=True); shutil.copy(SRC / "tests/sims" / f"{LESSON}.json", tmp / "tests/sims")
    return tmp


def report(tmp, name, lang="fi", part="lesson", verdict="PASS"):
    arg = ["--lang", lang] if lang != "fi" else []
    ex = ["--exercises"] if part == "exercises" else []
    h = subprocess.run([sys.executable, "scripts/reviews.py", "hash", LESSON, *arg, *ex], cwd=tmp, capture_output=True, text=True, check=True).stdout.strip()
    d = tmp / "content" / lang / "FY3" / LESSON / ("exercises/review" if ex else "review"); d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}.md").write_text(f"VERDICT: {verdict}\nCONTENT-HASH: {h}\n\n## Blocking\nnone\n")


def run(base, head):
    out = io.StringIO()
    with contextlib.redirect_stdout(out): code = cd.main([str(base), str(head)])
    return code, out.getvalue()


base = project()
for lang in ("fi", "en"):
    for n in ("science", "pedagogy", "visual"): report(base, n, lang); report(base, n, lang, "exercises")
def copy():
    head = pathlib.Path(tempfile.mkdtemp()) / "p"; shutil.copytree(base, head); return head

code, out = run(base, copy())
expect("an unchanged tree passes", code == 0 and "OK: all" in out, out)

head = copy(); p = head / "content/en/FY3" / LESSON / "lesson.md"; p.write_text(p.read_text() + "\nA new sentence.\n")
code, out = run(base, head)
expect("an English lesson changed without a review fails, and says which", code == 1 and f"en lesson {LESSON}: reviewed on the base, draft now" in out and "fi lesson" not in out, out)

head = copy(); p = head / "content/en/FY3" / LESSON / "exercises/exercises.json"; ex = json.loads(p.read_text()); ex["level1"][0]["text"] += " More."; p.write_text(json.dumps(ex))
code, out = run(base, head)
expect("an English exercise set changed fails", code == 1 and f"en lesson {LESSON} exercises: reviewed on the base, draft now" in out, out)

head = copy(); report(head, "pedagogy", "fi", verdict="FAIL")
code, out = run(base, head)
expect("a FAIL report on a reviewed lesson fails", code == 1 and f"fi lesson {LESSON}: reviewed on the base" in out, out)

head = copy(); p = head / "content/en/FY3" / LESSON / "lesson.md"; p.write_text(p.read_text() + "\nA new sentence.\n")
for n in ("science", "pedagogy", "visual"): report(head, n, "en")
code, out = run(base, head)
expect("the changed lesson with its new reviews passes", code == 0, out)

head = copy(); shutil.rmtree(head / "content/en/FY3" / LESSON)
code, out = run(base, head)
expect("a removed unit is not this check's matter (check_site_removals.py)", code == 0, out)

empty = copy(); shutil.rmtree(empty / "content")
try: run(empty, empty); ok = False
except SystemExit as e: ok = "nothing was checked" in str(e)
expect("a tree without units is an error, not a pass", ok)

print("\n" + ("all check_drafted tests passed" if not failures else f"{len(failures)} FAILED: " + ", ".join(failures)))
sys.exit(1 if failures else 0)
