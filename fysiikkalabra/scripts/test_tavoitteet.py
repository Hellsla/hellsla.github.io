"""The goal map's checker (scripts/tavoitteet.py): each kind of broken map is found, a sound one passes.

  python scripts/test_tavoitteet.py"""
import copy, json, pathlib, sys, tempfile
import tavoitteet

GOAL = {"id": "fy4-1-t1", "theory": "Voima", "sim": ["exp-1"], "example": "example", "main": ["a", "b", "c", "d"], "secondary": []}


def run(goals, statements=("x",)):
    """(errors, warnings) for a map of these goals beside a one-chapter course."""
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        chapter = root / "content/fi/FY4/fy4-1"
        (chapter / "exercises").mkdir(parents=True)
        (chapter / "exercises/exercises.json").write_text(json.dumps({"level1": [{"id": i} for i in "abcd"]}))
        (chapter / "lesson.md").write_text("## Ydinajatus\n\nEnsimmäinen kappale.\n\n### Voima\n\nToinen kappale.\n")
        (chapter / "inquiry.json").write_text(json.dumps({"activities": [{"id": "exp-1"}, {"id": "example", "type": "theory", "stage": "sovella", "sections": ["Esimerkki"]}, {"id": "koe", "type": "experiment", "stage": "tutki"}]}))
        for d in ("itsearvio", "tavoitteet"): (root / d).mkdir()
        for lang in ("fi", "en"): (root / f"itsearvio/{lang}.json").write_text(json.dumps({"fy4-1": list(statements)}))
        (root / "tavoitteet/fy4.json").write_text(json.dumps({"v": 1, "course": "FY4", "goals": goals}))
        return tavoitteet.check_map(root, root / "tavoitteet/fy4.json")


def broken(**change):
    g = copy.deepcopy(GOAL); g.update(change)
    return [g]


CASES = [("a wrong id", broken(id="fy4-1-x"), "wrong id"), ("a repeated id", [GOAL, GOAL], "twice"),
         ("no such chapter", broken(id="fy4-2-t1"), "no chapter"), ("no such task", broken(main=["a", "b", "c", "d", "e"]), "no task e"),
         ("a task twice", broken(secondary=["a"]), "listed twice"), ("no such heading", broken(theory="Teho"), "no one place"),
         ("no such experiment", broken(sim=["exp-9"]), "no experiment"), ("no such example", broken(example="x"), "no example"), ("an example that is no example box", broken(example="koe"), "no example"),
         ("no such paragraph", broken(theory={"para": "Kolmas"}), "no one place"),
         ("a task in no goal", broken(main=["a", "b", "c"]), "task d is in no goal")]

failed = []
if run([GOAL]) != ([], []): failed.append(f"a sound map: {run([GOAL])}")
if run(broken(theory={"para": "Toinen"}, example=None))[0]: failed.append("a paragraph and no example are sound")
if not any("do not match" in e for e in run([GOAL], ("x", "y"))[0]): failed.append("a statement without a goal")
for name, goals, want in CASES:
    errors = run(goals)[0]
    if not any(want in e for e in errors): failed.append(f"{name}: {errors}")
if not run(broken(main=["a"], secondary=["b", "c", "d"]))[1]: failed.append("a thin goal gives no warning")
if tavoitteet.main() != 0: failed.append("the repository's own maps")
fy4 = tavoitteet.read(tavoitteet.ROOT / "tavoitteet/fy4.json")["goals"]
if {g["id"].rsplit("-t", 1)[0] for g in fy4} != {f"fy4-{n}" for n in range(1, 18)}: failed.append("fy4: every chapter from 1 to 17 has goals")
if len(tavoitteet.statements(tavoitteet.ROOT, "FY4", "fy4-17", "fi")) != 3: failed.append("a chapter without statements of its own uses its learn lines")
# a translation cut into another number of paragraphs: the mark never goes on a ## line (build.py reads sections by it)
FI = "## Ydinajatus\n\nEnsimmäinen.\n\nToinen.\n\n### Voima\n\nKolmas.\n\nNeljäs.\n"
EN = "## Ydinajatus\n\nFirst.\n\n### Force\n\nThird.\n"
goals = [{"id": "fy4-1-t1", "theory": {"para": "Toinen"}}, {"id": "fy4-1-t2", "theory": {"para": "Neljäs"}}]
got = tavoitteet.anchored(FI, EN, goals)
want = '## Ydinajatus\n\n<span id="teoria-t1"></span>First.\n\n### Force <span id="teoria-t2"></span>\n\nThird.\n'
if got != want: failed.append(f"recut sections: {got!r}")
if tavoitteet.recut(tavoitteet.layout(FI), tavoitteet.layout(EN), {"para": "Toinen"}) != ("Ydinajatus", 2, 1): failed.append("a recut section is not told")
if tavoitteet.recut(tavoitteet.layout(FI), tavoitteet.layout(FI), {"para": "Toinen"}): failed.append("an equally cut section is told as recut")
with tempfile.TemporaryDirectory() as tmp:
    root = pathlib.Path(tmp)
    for lang, text in (("fi", FI), ("en", EN)):
        d = root / f"content/{lang}/FY4/fy4-1"; (d / "exercises").mkdir(parents=True)
        (d / "lesson.md").write_text(text)
    (root / "content/fi/FY4/fy4-1/exercises/exercises.json").write_text(json.dumps({"level1": [{"id": "a"}]}))
    (root / "content/fi/FY4/fy4-1/inquiry.json").write_text(json.dumps({"activities": []}))
    for d in ("itsearvio", "tavoitteet"): (root / d).mkdir()
    for lang in ("fi", "en"): (root / f"itsearvio/{lang}.json").write_text(json.dumps({"fy4-1": ["x"]}))
    g = {"id": "fy4-1-t1", "theory": {"para": "Toinen"}, "sim": [], "example": None, "main": ["a"], "secondary": []}
    (root / "tavoitteet/fy4.json").write_text(json.dumps({"v": 1, "course": "FY4", "goals": [g]}))
    errors, warnings = tavoitteet.check_map(root, root / "tavoitteet/fy4.json")
    if errors or not any("in en the section 'Ydinajatus' has 1 paragraphs, in Finnish 2" in w for w in warnings): failed.append(f"recut report: {errors} {warnings}")

for f in failed: print(f"FAIL {f}")
print(f"test_tavoitteet: {len(failed)} failed")
sys.exit(1 if failed else 0)
