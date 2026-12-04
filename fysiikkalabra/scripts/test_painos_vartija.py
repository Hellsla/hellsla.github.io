"""Unit tests of scripts/painos_vartija.py (work queue 45b): which paths are frozen, when the guard is on, which rows cover a change."""
import pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import painos_vartija as pv

def eq(a, b, msg):
    assert a == b, f"{msg}: {a!r} != {b!r}"

# frozen content
eq(pv.frozen("content/fi/FY3/fy3-4/lesson.md"), ("FY3", "fy3-4"), "fi lesson")
eq(pv.frozen("content/en/FY1/fy1-2/lesson.md"), ("FY1", "fy1-2"), "en lesson")
eq(pv.frozen("content/fi-easy/FY8/fy8-16/lesson.md"), ("FY8", "fy8-16"), "fi-easy lesson")
eq(pv.frozen("content/en/FY2/fy2-1/figures.json"), ("FY2", "fy2-1"), "en figure words")
eq(pv.frozen("lessons/FY5/fy5-3/figures.py"), ("FY5", "fy5-3"), "figure code")
eq(pv.frozen("assets/pics/fy4/kuva.png"), ("FY4", None), "picture")
for p in ("content/fi/FY3/fy3-4/exercises/exercises.json", "content/fi/FY3/fy3-4/inquiry.json", "content/fi/FY9/fy9-1/lesson.md",
          "content/fi/FY10/x/lesson.md", "lessons/FY3/fy3-4/answers.py", "assets/sims/FY3/x/sim.js", "assets/pics/fy10/a.png",
          "content/fi/FY3/sovella/a.md", "templates/site.css", "content/fi/FY3/fy3-4/lesson.md.bak"):
    eq(pv.frozen(p), None, p)

# the switch
eq(pv.active('{"active": true}'), True, "on")
eq(pv.active('{"active": false}'), False, "off")
eq(pv.active('{"active": "true"}'), False, "only the boolean true")
eq(pv.active("not json"), False, "broken switch is off")
eq(pv.active(), False, "the committed switch is off until the coordinator turns it on")

# the guard
ch = ["content/fi/FY3/fy3-4/lesson.md", "content/en/FY3/fy3-4/lesson.md"]
eq(pv.check(ch, [], False), [], "inactive guard never fails")
eq(len(pv.check(ch, [], True)), 2, "active, no row")
eq(pv.check(ch, [{"course": "FY3", "lesson": "fy3-4"}], True), [], "row names the chapter")
eq(len(pv.check(ch, [{"course": "FY3", "lesson": "fy3-5"}], True)), 2, "row for another chapter")
eq(pv.check(["assets/pics/fy4/a.png"], [{"course": "FY4", "lesson": "*"}], True), [], "course row covers a picture")
eq(len(pv.check(["assets/pics/fy4/a.png"], [{"course": "FY4", "lesson": "fy4-1"}], True)), 1, "chapter row does not cover a picture")
eq(pv.check(["content/fi/FY3/fy3-4/exercises/exercises.json", "README.md"], [], True), [], "unfrozen files are free")

# added rows
old = "date\tcourse\tlesson\tx\n2027-01-01\tFY1\tfy1-1\ta\n"
new = old + "2027-02-01\tFY3\tfy3-4\tb\n"
eq([r["lesson"] for r in pv.added_rows(old, new)], ["fy3-4"], "only the new row")
eq(pv.added_rows(old, old), [], "no new row")
eq(pv.added_rows("", "date\tcourse\tlesson\n"), [], "header only")

# the committed files carry their headers and the switch is off
for f, cols in ((pv.FIXES, ["date", "course", "lesson", "wrong", "right", "version", "pr"]), (pv.PROPOSALS, ["date", "course", "lesson", "proposal", "pr"])):
    eq(f.read_text(encoding="utf-8").splitlines()[0].split("\t"), cols, f.name)
eq(pv.active(), False, "committed switch")
print("test_painos_vartija: ok")
