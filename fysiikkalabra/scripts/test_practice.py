"""Tests of Sovella itsenäisesti and the self-assessment components (scripts/practice.py). Usage: python scripts/test_practice.py
Copies the parts of the project the checks read into a temporary folder, breaks one thing at a time and expects
practice.py check to name it; then checks a trial English translation and the rendered components. The real project
is not touched."""
import json, os, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


T = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-practice-"))
for f in ("curriculum.json", "competencies.json", "glossary.json", "NOTES.md"): shutil.copy(SRC / f, T / f)
for d in ("scripts", "templates", "content", "lessons", "lang", "kemia"): shutil.copytree(SRC / d, T / d, ignore=shutil.ignore_patterns("__pycache__", "packet-*", "shots*"))
for p in [*(T / "lang").glob("*.json"), *(T / "content").iterdir()]:     # Finnish only: the test adds its own "en"
    if p.stem not in ("fi", "_gold"): shutil.rmtree(p) if p.is_dir() else p.unlink()
ENV = {**os.environ, "FYSIIKKALABRA_ROOT": str(T)}
TASKS = T / "content/fi/FY1/sovella/tasks.json"; SOL = T / "content/fi/FY1/sovella/solutions.md"; LANG = T / "lang/fi.json"
ORIG = {p: p.read_text() for p in (TASKS, SOL, LANG)}


def check():
    r = subprocess.run([sys.executable, str(T / "scripts/practice.py"), "check"], capture_output=True, text=True, cwd=T, env=ENV, timeout=300)
    return r.returncode, r.stdout + r.stderr


def broken(name, edit, needle):
    """Apply edit(data) to tasks.json (or a text edit to solutions.md / lang), expect a failing check that names needle."""
    for p, t in ORIG.items(): p.write_text(t)
    edit()
    code, out = check()
    expect(name, code == 1 and needle in out, out[-500:])


def tasks_edit(fn):
    def go():
        d = json.loads(ORIG[TASKS]); fn(d); TASKS.write_text(json.dumps(d, ensure_ascii=False))
    return go


code, out = check()
expect("the committed tasks pass", code == 0, out)
broken("a part's points differ from its criteria", tasks_edit(lambda d: d["tasks"][0]["parts"][0].update(points=4)), "differ from the sum of its criteria")
broken("an unknown competency tag", tasks_edit(lambda d: d["tasks"][0]["parts"][1]["criteria"][0].update(tag="physics")), "competency tag 'physics'")
broken("an unknown shared criterion", tasks_edit(lambda d: d["tasks"][0]["parts"][0]["criteria"][0].update(key="graph_colour")), "unknown shared criterion")
broken("a criterion without text or key", tasks_edit(lambda d: d["tasks"][0]["parts"][0]["criteria"].append({"points": 1})), "needs a shared `key`")
broken("duplicate task ids", tasks_edit(lambda d: d["tasks"][1].update(id="fy1-s1")), "duplicate task id")
broken("a link to a chapter that does not exist", tasks_edit(lambda d: d["tasks"][0]["links"].update(graph="fy1-9")), "not a lesson of curriculum.json")
broken("a competency without a chapter to practise it", tasks_edit(lambda d: d["tasks"][0]["links"].pop("experiment")), "no link for the competency 'experiment'")
broken("an answer answers.py does not give", tasks_edit(lambda d: d["tasks"][0]["parts"][1]["answer"].update(value=0.95)), "differs from answers.py")
broken("a list of answers without names", tasks_edit(lambda d: d["tasks"][0]["parts"][1].update(answer=[d["tasks"][0]["parts"][1]["answer"]] * 2)), "needs its own `name`")
broken("a named answer answers.py does not give", tasks_edit(lambda d: d["tasks"][0]["parts"][1].update(answer=[dict(d["tasks"][0]["parts"][1]["answer"], name="x")])), "does not compute this part's answer")
broken("a skill from a chapter that does not exist", tasks_edit(lambda d: d["tasks"][0].update(skills=["fy1-4", "fy1-9"])), "skills: 'fy1-9' is not a lesson")
broken("a part has at most three hints (work queue 11c)", tasks_edit(lambda d: d["tasks"][0]["parts"][0].update(hints=["a", "b", "c", "d"])), "hints: a list of one to three texts")
broken("a hint is a text", tasks_edit(lambda d: d["tasks"][0]["parts"][0].update(hints=["a", ""])), "hints: a list of one to three texts")
broken("a missing worked solution", lambda: SOL.write_text(ORIG[SOL].replace("### c)\n", "### x)\n", 1)), "no worked solution")
broken("an incomplete calculation", lambda: SOL.write_text(ORIG[SOL].replace("**Järkevyys:** Pallo kulkee", "Pallo kulkee", 1)), "no '**Järkevyys:**' step")
broken("no common mistakes", lambda: SOL.write_text(ORIG[SOL].replace("### Yleisiä virheitä", "### Virheitä", 1)), "no `### Yleisiä virheitä`")
broken("a shared criterion without its text", lambda: LANG.write_text(json.dumps({k: v for k, v in json.loads(ORIG[LANG]).items() if k != "criteria"}, ensure_ascii=False)), "has no criteria.graph_axes")
broken("a rasti task's criterion is worth one point (work queue 50.1)", tasks_edit(lambda d: (d["tasks"][2].update(rasti=True), d["tasks"][2]["parts"][0]["criteria"][0].update(points=2))), "worth 1 point")
broken("rasti is only true", tasks_edit(lambda d: d["tasks"][0].update(rasti=False)), "rasti: only `true`")


def one_tick(c):
    """tasks[0] as a rasti task whose first part has the one criterion c (the other parts keep theirs)."""
    def fn(d):
        t = d["tasks"][0]; t["rasti"] = True; t["parts"][0].update(criteria=[c], points=1)
    return tasks_edit(fn)


free = lambda text, **more: dict(text=text, tag="graph", points=1, **more)
broken("a rasti criterion is a first-person past act (work queue 50.2)", one_tick(free("Akseleilla on suureet.")), 'starts with "Akseleilla"')
broken("a rasti criterion does not judge understanding", one_tick(free("Kirjoitin, että perustelen nopeuden.")), "judges understanding")
broken("a rasti criterion's own \"oikea\" needs a detail", one_tick(free("Merkitsin pisteet oikeaan kohtaan.")), "without a `detail`")
broken("a rasti criterion writes a number with its unit as LaTeX", one_tick(free("Merkitsin pisteen 5 m kohdalle.")), "in plain text")
for p, t in ORIG.items(): p.write_text(t)
one_tick({"key": "graph_points", "points": 1})()
code, out = check()
expect("a shared tick needs no detail for \"oikea\": its part passes, and unflagged tasks only warn", "fy1-s1-a criterion" not in "".join(l for l in out.splitlines(True) if l.startswith("  ")) and "with a tick-check warning" in out, out[-900:])
for p, t in ORIG.items(): p.write_text(t)

# a trial English translation: the same tasks with translated texts pass; a changed point or formula fails
en = json.loads((T / "lang/fi.json").read_text()); (T / "lang/en.json").write_text(json.dumps(en, ensure_ascii=False))
(T / "content/en/FY1/sovella").mkdir(parents=True); shutil.copy(SOL, T / "content/en/FY1/sovella/solutions.md")
d = json.loads(ORIG[TASKS]); d["tasks"][0]["title"] = "Rolling ball on video"; (T / "content/en/FY1/sovella/tasks.json").write_text(json.dumps(d, ensure_ascii=False))
code, out = check()
expect("a translation with the same structure passes", code == 0 and "en/FY1" in out, out[-400:])
d["tasks"][0]["parts"][0]["criteria"][0]["points"] = 2; d["tasks"][0]["parts"][0]["points"] = 4
(T / "content/en/FY1/sovella/tasks.json").write_text(json.dumps(d, ensure_ascii=False))
code, out = check()
expect("a translation must keep the points", code == 1 and "differs from Finnish" in out, out[-400:])
shutil.rmtree(T / "content/en"); (T / "lang/en.json").unlink()

# the components as rendered
sys.path.insert(0, str(T / "scripts")); os.environ["FYSIIKKALABRA_ROOT"] = str(T)
import practice, i18n
i18n.T("fi")
shared = json.loads(ORIG[LANG])["criteria"]
bad = {k: practice.rasti_problems(v, shared=True) for k, v in shared.items()}
expect("every shared Finnish criterion is a tick", not any(bad.values()), {k: v for k, v in bad.items() if v})
ok = "Piirsin suoran, joka alkaa pisteestä $(0\\,\\text{s}, 0\\,\\text{m})$, ja merkitsin sen oikealle puolelle selitteen."
expect("a formula is one word, \"oikealle\" is a direction and two \"ja\" are fine", not practice.rasti_problems(ok), practice.rasti_problems(ok))
for text in ("Luin arvon kymmenesosan tarkkuudella ja pyöristin sen kymmenesosaan.", "Sijoitin arvon yhtälön oikealle puolelle ja tarkistin osaan b saadun tuloksen."):
    expect("part words are not judgements: " + text[:40], not practice.rasti_problems(text), practice.rasti_problems(text))
expect("\"osaan laskea / osaan ratkaisemaan\" style judgements are caught", any("judges" in m for m in practice.rasti_problems("Kirjoitin, että osaan ratkaisemaan tehtävän.")) and any("judges" in m for m in practice.rasti_problems("Kirjoitin, mitä ymmärsin.")))
expect("thirty words at most", any("words" in m for m in practice.rasti_problems("Kirjoitin " + "sana " * 30)))
three = "Luin arvon ja laskin sen ja pyöristin sen ja merkitsin sen."
expect("three \"ja\" only warn", not practice.rasti_problems(three) and practice.rasti_warning(three), practice.rasti_problems(three))
expect("four \"ja\" are several acts", any('"ja"' in m for m in practice.rasti_problems(three[:-1] + " ja tarkistin sen.")))
md = lambda s: f"<p>{s}</p>"
task = {k: v for k, v in practice.load("FY1")["tasks"][0].items() if k != "rasti"}   # the old form, whatever the course has moved to
h = practice.rubric_html(task, md)
expect("the rubric has one point group per criterion, 0..max each", h.count('class="crit"') == sum(len(p["criteria"]) for p in task["parts"]) and h.count('type="radio"') == sum(c["points"] + 1 for p in task["parts"] for c in p["criteria"]), h[:300])
expect("the rubric says the points are self-assessed and not YTL's", "oma arviosi" in h and "ei YTL:n virallinen" in h.replace("eikä se ole YTL:n virallinen", "ei YTL:n virallinen"), h[-600:])
expect("weak-competency links name chapters, never ids", ">Graafinen esitys ja suoran sovittaminen</a>" in h and ">fy1-4<" not in h, h[-600:])
hr = practice.rubric_html(dict(task, rasti=True), md)
expect("a rasti rubric has one checkbox per criterion, value = its points, and no radio buttons", 'data-rasti="1"' in hr and 'type="radio"' not in hr and hr.count('type="checkbox"') == sum(len(p["criteria"]) for p in task["parts"]) and 'class="crit"' not in hr and "Rastita ne kohdat" in hr, hr[:400])
expect("the old rubric is unchanged by the rasti branch (no flag, no tick text)", "data-rasti" not in h and "Rastita" not in h)
rcard = practice._card(dict(task, rasti=True), {}, md, md, "FY1")[3]
expect("a written task has the paper tick before its lock, and a rasti task shows the ticks before the model answer", 'class="paper-done"' in rcard and "Olen tehnyt ratkaisun" in rcard and rcard.index('class="rubric"') < rcard.index("<h3>Mallivastaus</h3>"), rcard[:500])
expect("without the flag the rubric still follows the model answer", practice._card(task, {}, md, md, "FY1")[3].index('class="rubric"') > practice._card(task, {}, md, md, "FY1")[3].index("<h3>Mallivastaus</h3>"))
task = dict(task, skills=["fy1-4"])
body, _ = practice.render("FY1", "fi", md, md, "x", embedded=True)
expect("an embedded task set has no page header, only task cards", "practice-head" not in body and body.count('class="activity task-card practice-task"') == len(practice.load("FY1")["tasks"]), body[:300])
expect("skills name the chapters, never ids", '>Graafinen esitys ja suoran sovittaminen</a>' in practice.skills_html(task) and ">fy1-4<" not in practice.skills_html(task), practice.skills_html(task))

link = f'<a href="{practice.TECHNIQUE}">Vastaustekniikka ylioppilaskokeessa</a>'     # work queue 88.10
page, _ = practice.render("FY1", "fi", md, md, "x")
expect("every Sovella rubric links to the answering technique", page.count(link) == page.count('class="rubric"') > 0, page[:300])
expect("an embedded unit task set has no technique link", practice.TECHNIQUE not in body)

# a unit's task set: key units/<id>, ids <id>-s<n>, found by unit_sets and checked like a course's
U = T / "content/fi/units/fy9-test/sovella"; U.mkdir(parents=True); (T / "lessons/units/fy9-test/sovella").mkdir(parents=True)
U.joinpath("tasks.json").write_text(ORIG[TASKS].replace("fy1-s", "fy9-test-s")); U.joinpath("solutions.md").write_text(ORIG[SOL].replace("fy1-s", "fy9-test-s"))
(T / "lessons/units/fy9-test/sovella/answers.py").write_text((T / "lessons/FY1/sovella/answers.py").read_text().replace("fy1-s", "fy9-test-s"))
if (T / "lessons/FY1/sovella/figures.py").is_file(): (T / "lessons/units/fy9-test/sovella/figures.py").write_text((T / "lessons/FY1/sovella/figures.py").read_text())
code, out = check()
expect("a unit's task set is found and passes", code == 0 and "fi/units/fy9-test" in out, out[-400:])
U.joinpath("tasks.json").write_text(ORIG[TASKS])
code, out = check()
expect("a unit's task ids are <unit id>-s<n>", code == 1 and "id must be fy9-test-s<n>" in out, out[-400:])
U.joinpath("tasks.json").write_text(ORIG[TASKS].replace("fy1-s", "fy9-test-s"))

# an Esimerkkikoe (key <COURSE>/koe, docs/exam-guidelines.md): sections, selection rules, maximum, multiple choice
E = T / "content/fi/FY1/koe/tasks.json"; EORIG = E.read_text()
def exam_broken(name, fn, needle):
    d = json.loads(EORIG); fn(d); E.write_text(json.dumps(d, ensure_ascii=False))
    code, out = check(); expect(name, code == 1 and needle in out, out[-400:])
code, out = check()
expect("the FY1 exam passes", code == 0 and "fi/FY1/koe" in out, out[-400:])
exam_broken("an exam's max_points is the maximum under its selection rules", lambda d: d.update(max_points=120), "differs from the sections' maximum 70")
exam_broken("every task is in one section", lambda d: d["sections"][1]["tasks"].pop(), "sections must list every task once")
exam_broken("choose is smaller than the section's task count", lambda d: d["sections"][1].update(choose=4), "choose must be 1–3")
exam_broken("a choice part names a valid correct option", lambda d: d["tasks"][0]["parts"][0].update(correct=7), "correct: the index")
exam_broken("a choice part has 3–5 options", lambda d: d["tasks"][0]["parts"][0].update(options=["a", "b"]), "options: 3–5 texts")
exam_broken("an exam has no hints", lambda d: d["tasks"][0]["parts"][0].update(hints=["a"]), "hints belong to a written part")
exam_broken("exam task ids are <slug>-k<n>", lambda d: d["tasks"][6].update(id="fy1-s7"), "id must be fy1-k<n>")
E.write_text(EORIG)
# a translated exam: the options of a choice part are texts (work queue 88.4b); `correct` and their formulas are not
(T / "lang/en.json").write_text((T / "lang/fi.json").read_text()); EN = T / "content/en/FY1/koe"; EN.mkdir(parents=True)
shutil.copy(T / "content/fi/FY1/koe/solutions.md", EN / "solutions.md")
def en_exam(fn):
    d = json.loads(EORIG); d["tasks"][0]["title"] = "Multiple choice"; fn(d); (EN / "tasks.json").write_text(json.dumps(d, ensure_ascii=False))
    return check()
def en_opt(d, i=0, f=lambda t: "Translated option. " + t): d["tasks"][0]["parts"][0]["options"][i] = f(d["tasks"][0]["parts"][0]["options"][i])
code, out = en_exam(lambda d: en_opt(d))
expect("a translated choice option passes", "options" not in out, out[-500:])
code, out = en_exam(lambda d: d["tasks"][0]["parts"][0].update(correct=(d["tasks"][0]["parts"][0]["correct"] + 1) % 3))
expect("a translation must keep the correct option", "differs from Finnish" in out and "correct" in out, out[-400:])
code, out = en_exam(lambda d: en_opt(d, f=lambda t: t + " $x^{2}$"))
expect("a translated option keeps the Finnish formulas", "formulas differ from Finnish" in out and "options" in out, out[-400:])
# a unit that is a word is translated (a fixed map, practice.UNIT_WORDS); every other unit stays as in Finnish
NUM = next((i, j) for i, t in enumerate(json.loads(EORIG)["tasks"]) for j, p in enumerate(t["parts"]) if isinstance(p.get("answer"), dict))
def unit_of(d, u): d["tasks"][NUM[0]]["parts"][NUM[1]]["answer"]["unit"] = u
differs = lambda out: ".unit: " in out and "differs from Finnish" in out
code, out = en_exam(lambda d: unit_of(d, "turns"))
expect("any other unit stays as in Finnish", differs(out), out[-400:])
fi = json.loads(EORIG); unit_of(fi, "kierrosta"); E.write_text(json.dumps(fi, ensure_ascii=False))
def en_unit(u):
    d = json.loads(E.read_text()); d["tasks"][0]["title"] = "Multiple choice"; unit_of(d, u); (EN / "tasks.json").write_text(json.dumps(d, ensure_ascii=False)); return check()[1]
out = en_unit("turns"); expect("the English unit of 'kierrosta' is 'turns'", not differs(out), out[-400:])
for bad in ("kierrosta", "rounds"):
    out = en_unit(bad); expect(f"the English unit of 'kierrosta' is not '{bad}'", differs(out), out[-400:])
E.write_text(EORIG)
shutil.rmtree(T / "content/en"); (T / "lang/en.json").unlink()
sys.path.insert(0, str(T / "scripts")); os.environ["FYSIIKKALABRA_ROOT"] = str(T)
expect("max_points: Osa 1 all, best two of four, best one of two", practice.max_points(json.loads(EORIG)) == 70, practice.max_points(json.loads(EORIG)))
# a unit's review packets carry unit.md (work queue 20, FY9 Pysähdy ja mieti): a change of unit.md reaches the science, pedagogy and visual packets
UM = T / "content/fi/units/fy9-voimat/unit.md"; MARK = "TESTIMUUTOS-unit-md-7431"
UM.write_text(UM.read_text() + f"\n\n{MARK} Tämä lause on uusi.\n")
def packet(role):
    r = subprocess.run([sys.executable, str(T / "scripts/practice.py"), "packet", "units/fy9-voimat", "--role", role], capture_output=True, text=True, cwd=T, env=ENV, timeout=300)
    pf = next(T.glob(f"content/fi/units/fy9-voimat/**/packet-{role}.md"), None)
    return r.returncode, (pf.read_text() if pf else ""), r.stdout + r.stderr
for role in ("science", "pedagogy", "visual"):
    code, txt, out = packet(role)
    expect(f"a unit's {role} packet holds the changed unit.md", code == 0 and MARK in txt and "unit hash now" in txt or role == "visual" and MARK in txt, out[-300:])
code, txt, out = packet("visual")
expect("the visual packet of a changed unit is not 'none' and names the unit's hash command", "Mode: **full**" in txt and "units.py hash fy9-voimat" in txt, txt[:400])
# the reasonableness step has its own box in every language: each rule for the Finnish step key names the English one too
rules = [l.split("{")[0] for l in (SRC / "templates/site.css").read_text().splitlines() if "data-step=järkevyys]" in l]
expect("site.css styles the reasonableness step in English as in Finnish", rules and all(f"data-step={k}]" in r for r in rules for k in ("reasonableness", "sense-check")), rules)
shutil.rmtree(T, ignore_errors=True)
print(f"\n{'FAILED: ' + ', '.join(failures) if failures else 'all practice tests passed'}")
sys.exit(1 if failures else 0)
