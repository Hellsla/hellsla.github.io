"""Tests of the figure catalog and of figures in tasks (scripts/figcat.py). Usage: python scripts/test_figcat.py
Copies the project's sources into a temporary folder and changes one thing at a time there; the real project is not
touched. Checks: the catalog (generated, git-ignored, work queue 0h PR 2) builds and is deterministic, every figure is found without reading a lesson,
a reference resolves and renders in a task, a wrong or decorative reference fails the lint, the exercise set's hash
follows the referenced figure's data and drawing but not another figure of the same figures.py nor the lesson's hash,
a changed figure is the review category "figure", and a translation draws the same figure with its own words."""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


T = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-figcat-"))
for f in ("curriculum.json", "competencies.json", "glossary.json"): shutil.copy(SRC / f, T / f)
for d in ("scripts", "templates", "content", "lessons", "lang", "assets", "docs", "yo", "kemia"):
    shutil.copytree(SRC / d, T / d, ignore=shutil.ignore_patterns("__pycache__", "packet-*", "shots*", "lops2019"))
(T / "docs/figures/catalog.json").unlink(missing_ok=True)   # a developer's cache is not part of the test: every build here starts from the sources
ENV = {**os.environ, "FYSIIKKALABRA_ROOT": str(T)}


def run(*args):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, cwd=T, env=ENV, timeout=600)
    return r.returncode, r.stdout + r.stderr


S = T / "scripts"
code, out = run(S / "figcat.py", "build", "--gate")
expect("the catalog builds without a catalog file and is deterministic (two builds in two processes)", code == 0 and not (T / "docs/figures/catalog.json").exists(), out)
run(S / "figcat.py", "build")
a = (T / "docs/figures/catalog.json").read_text(); run(S / "figcat.py", "build"); b = (T / "docs/figures/catalog.json").read_text()
expect("building twice gives the same bytes", a == b)
cat = json.loads(b)
expect("no SVG or base64 in the catalog", "<svg" not in b and "base64" not in b)
ids = {f["id"] for f in cat["figures"]}
expect("lesson, Sovella and task-only figures are indexed", {"fy1-4/scatter", "fy3-sovella/fy3-s1-graph", "fy3-9/boyle-points"} <= ids, sorted(ids)[:10])
kinds = {f["id"]: f["kind"] for f in cat["figures"]}
expect("kinds are derived: graph, diagram, illustration", (kinds.get("fy1-4/scatter"), kinds.get("fy3-9/iso-processes"), kinds.get("fy3-9/hero")) == ("graph", "diagram", "illustration"), kinds)
used = {f["id"]: f.get("used_in", []) for f in cat["figures"]}
expect("where a figure is used is found (lesson section, exercises)", any("lesson.md § " in u for u in used["fy1-4/scatter"]) and any("exercises.json" in u for u in used["fy1-4/spring-masses"]), used["fy1-4/spring-masses"])
code, out = run(S / "figcat.py", "find", "boyle")
expect("find by words without reading a lesson", code == 0 and "fy3-9/boyle-graphs" in out and "<svg" not in out, out)
code, out = run(S / "figcat.py", "find", "--course", "FY3", "--reusable")
expect("--reusable leaves out what reveals an answer", "fy3-9/iso-processes" in out and "fy3-9/boyle-graphs" not in out, out)
code, out = run(S / "figcat.py", "show", "fy1-4/scatter-points")
expect("show prints the entry and only the code that draws it", "def scatter_points" in out and "def kettle" not in out and "CART" in out, out)

EX = T / "content/fi/FY1/fy1-4/exercises/exercises.json"; ORIG = EX.read_text()
code, out = run(S / "build.py", "fy1-4")
html = (T / "preview/fy1-4.html").read_text()
expect("a referenced figure renders inside its exercise", re.search(r'<li id="fy1-4-L2-05"[^>]*>.*?data-fig="fy1-4/spring-masses".*?</li>', html, re.S) is not None, out)
expect("the rendered figure has its accessible description", 'aria-label="Kuvitus: teräsjousi riippuu telineestä' in html)


def lint_with(fid):
    d = json.loads(ORIG); d["level2"][1]["figure"] = fid; EX.write_text(json.dumps(d, ensure_ascii=False))
    c, o = run(S / "lint_lesson.py", "fy1-4"); EX.write_text(ORIG); return c, o


c, o = lint_with("fy1-4/no-such-figure")
expect("an unknown figure id fails the lint", c == 1 and "names no figure" in o, o[-400:])
c, o = lint_with("fy3-9/hero")
expect("a decorative illustration cannot carry a task", c == 1 and "decorative" in o, o[-400:])
code, out = run(S / "lint_lesson.py", "fy1-4")
expect("a figure id is not taken for a chapter reference", "fy1-4/scatter-points" not in out, out[-400:])

# a figure embedded by id inside a solution step (<svg data-fig="<owner>/<name>"></svg>, figcat.embed): drawn in the
# step, in the page's language, counted where it is used, and an unknown id fails the lint
code, out = run(S / "build.py", "fy5-2")
for lang, page in (("fi", "preview/fy5-2.html"), ("en", "preview/en/fy5-2.html")):
    html = (T / page).read_text() if (T / page).is_file() else ""
    step = re.search(r'<div class="sol-step" data-step="[^"]*"><p class="sol-label">(?:Voimakuvio|Free-body diagram)</p>(?:(?!</div>\s*<div class="sol-step").)*?'
                     r'data-fig="fy5-2/keinu-voimat"', html, re.S)
    expect(f"an embedded figure is drawn inside its solution step ({lang})", step is not None and "FIGREFTOKEN" not in html, out[-400:])
expect("an embedded figure takes the translation's words", 'aria-label="Model free-body diagram: the seesaw' in (T / "preview/en/fy5-2.html").read_text())
cat = json.loads((T / "docs/figures/catalog.json").read_text())
use = next((f.get("used_in", []) for f in cat["figures"] if f["id"] == "fy5-2/keinu-voimat"), [])
expect("an embedded figure is listed where it is used, not as a pasted copy", any("inquiry.json" in u for u in use)
       and not any(f.get("managed") is False and "keinu" in json.dumps(f) for f in cat["figures"]), use)
c, o = run(S / "lint_lesson.py", "fy5-2")
expect("an embedded figure id is not taken for a chapter reference", "\"fy5-2\": name the chapter" not in o, o[-400:])
INQ = T / "content/fi/FY5/fy5-2/inquiry.json"; IORIG = INQ.read_text()
INQ.write_text(IORIG.replace('data-fig=\\"fy5-2/keinu-voimat\\"', 'data-fig=\\"fy5-2/no-such-figure\\"'))
c, o = run(S / "lint_lesson.py", "fy5-2"); INQ.write_text(IORIG)
expect("an unknown embedded figure id fails the lint", c == 1 and "no-such-figure" in o and "names no figure" in o, o[-400:])


def hashes():
    return run(S / "reviews.py", "hash", "fy1-4", "--exercises")[1].strip(), run(S / "reviews.py", "hash", "fy1-4")[1].strip()


FIG = T / "lessons/FY1/fy1-4/figures.py"; FORIG = FIG.read_text()
h0, l0 = hashes()
FIG.write_text(FORIG.replace("ax.point(0, 1, HEAT)", "ax.point(0, 1, COLD)")); h1, l1 = hashes()
expect("another figure of the same figures.py leaves the exercise hash alone", h1 == h0, (h0, h1))
FIG.write_text(FORIG.replace("x, y0, coils, L = 240, 40, 14, 120", "x, y0, coils, L = 240, 40, 14, 130")); h2, l2 = hashes()
expect("the referenced figure's data changes the exercise hash", h2 != h0, (h0, h2))
expect("and leaves the lesson's hash alone", l2 == l0, (l0, l2))
FIG.write_text(FORIG)
SOV = T / "lessons/FY3/sovella/figures.py"; SORIG = SOV.read_text()
p0 = run(S / "practice.py", "status")[1]
SOV.write_text(SORIG.replace('"reveals: the model graph', '"safe: the model graph'))
expect("a Sovella set's hash ignores the REUSE note", run(S / "practice.py", "status")[1] == p0, p0)
SOV.write_text(SORIG)
sys.path.insert(0, str(S)); os.environ["FYSIIKKALABRA_ROOT"] = str(T)
import reviews
expect("a changed figure slice is the review category figure", reviews.classify("figure:fy1-4/scatter-points", ["-x", "+y"], "fy1-4") == {"figure"})

# a translation: the same figure, its words from content/<lang>/…/figures.json, its decimal sign from lang/<lang>.json
lang = json.loads((T / "lang/fi.json").read_text()); lang["format"]["decimal"] = "."
(T / "lang/xx.json").write_text(json.dumps(lang, ensure_ascii=False))
tr = T / "content/xx/FY1/fy1-4"; tr.mkdir(parents=True)
(tr / "figures.json").write_text(json.dumps({"Kuvaaja mittakaavassa: kärryn kulkema matka s ajan t funktiona, kuusi mittauspistettä ilman sovitettua suoraa. "
                                             "Pisteet ovat (1 s; 0,6 m), (2 s; 0,8 m), (3 s; 1,6 m), (4 s; 2,1 m), (5 s; 2,4 m) ja (6 s; 2,9 m). Aika-akseli jatkuu 9 sekuntiin "
                                             "ja matka-akseli 4,5 metriin, ruudukon väli on 1 s ja 0,5 m.": "A graph to scale: six points."}))
code, out = run(S / "figcat.py", "render", "fy1-4/scatter-points", "--lang", "xx")
expect("a translation draws the same figure with its own description", code == 0 and 'aria-label="A graph to scale: six points."' in out, out[:400])
shutil.rmtree(T / "content/xx"); (T / "lang/xx.json").unlink()

# a course unit's own Sovella set is a figure owner (work queue 0j): <unit>-sovella
import figcat as _fc
expect("a unit's Sovella figures.py is an owner", "fy9-liike-sovella" in [o[0] for o in _fc.owners()] and _fc.owner("fy9-liike-sovella") is not None, "owners()/owner()")
expect("a unit's Sovella figure id resolves", _fc.exists("fy9-liike-sovella/" + next(iter(_fc.module(str(_fc.owner("fy9-liike-sovella")[0])).FIGURES))), "exists()")

expect("a unit's and an investigation's own figure ids resolve (figimage, FY14 and FY10)", _fc.exists("fy14-plasma/hero") and _fc.exists("fy10-heiluri/hero") and not _fc.exists("fy14-plasma/nope"), "exists()")
import reviews as _rv                                   # figcat knowing an investigation's or a unit's figure must not change the hash a teacher approval row names (reviews.figure_hash draws these as figures.py does)
expect("a figure of an investigation approved before figcat knew its owner is still approved", _rv.approved("fy10-hiuksen-paksuus/model"), "approved()")
# an earlier commit's figures.py (reviews.Commit.read) may use __file__, as the working tree's does: an exercise set held back for review draws from it
_code = 'import pathlib\nFIGURES = {"f": lambda: "<svg>" + pathlib.Path(__file__).name + "</svg>"}\n'
try: _svg = _fc.render("fy9-liike-sovella/f", read=lambda rel: _code, raw=True)
except NameError as e: _svg = repr(e)
expect("figures.py read from a commit sees __file__", "figures.py</svg>" in _svg, _svg)
# the unit fy9-koe has the form of a course exam's id (fy4-koe): a unit's own figures.py goes first, the exams stay as they were (B 869, 2026-12-24)
_code, _out = run("-c", "import sys; sys.path.insert(0, 'scripts'); import figcat; [print(o, figcat.owner(o)[0].relative_to(figcat.ROOT), figcat.owner(o)[1].relative_to(figcat.ROOT)) for o in ('fy9-koe', 'fy4-koe', 'fy4-sovella')]")
expect("the unit fy9-koe is a unit, not a course exam; fy4-koe and fy4-sovella stay the course's", _out.split("\n")[:3] == [
    "fy9-koe lessons/units/fy9-koe content/fi/units/fy9-koe", "fy4-koe lessons/FY4/koe content/fi/FY4/koe", "fy4-sovella lessons/FY4/sovella content/fi/FY4/sovella"], _out)
_rows = T / "docs/teacher-figures.tsv"
_rows.write_text("".join(l for l in _rows.read_text().splitlines(True) if "\tfy9-koe/" not in l))
_code, _out = run(S / "reviews.py", "approve-figures", "fy9-koe")
expect("approve-figures fy9-koe records the unit's figures", _code == 0 and "\tfy9-koe/steps\t" in _rows.read_text(), _out)
shutil.rmtree(T, ignore_errors=True)
print("all figure catalog tests passed" if not failures else f"{len(failures)} FAILED: {', '.join(failures)}")
sys.exit(1 if failures else 0)
