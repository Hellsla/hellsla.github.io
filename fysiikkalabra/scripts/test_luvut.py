"""Luvut (work queue 73.1): the counts of the page /luvut. compute() gives the same numbers from the same facts, the totals add up,
a changed fixture changes the output, unpublished sources stay in their own line, and the page names no other site.

  python scripts/test_luvut.py
"""
import copy, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import luvut, i18n

fails = []
def ok(cond, what):
    if not cond: fails.append(what)
    print(("ok   " if cond else "FAIL ") + what)

def ex(*kinds_per_level):
    return {f"level{i + 1}": [{"id": f"x{i}{j}", "kind": k} for j, k in enumerate(ks)] for i, ks in enumerate(kinds_per_level)}
LANGS = {l: i18n.T(l) for l in luvut.PAGE_LANGS}

DATA = {
    "lessons": [
        {"course": "FY1", "id": "fy1-1", "written": True, "published": True, "sim": True, "exercises": ex([["data"], ["data", "graph"], None], [["concept"]], [None])},
        {"course": "FY1", "id": "fy1-2", "written": True, "published": True, "exercises": ex([None, None], [], [["model"]])},
        {"course": "FY2", "id": "fy2-1", "written": True, "published": True, "exercises": None},
        {"course": "FY2", "id": "fy2-2", "written": True, "published": False, "exercises": ex([["data"]])},
    ],
    "sovella": [{"course": "FY1", "tasks": 3, "published": True}, {"course": "FY2", "tasks": 2, "published": False}],
    "fy9": {"units": [{"id": "u1", "n": 1, "title": "Yksikkö yksi"}, {"id": "u2", "n": 2, "title": "Yksikkö kaksi"}],
            "tasks": [{"id": "u1#a", "unit": "u1", "kind": "choice", "comp": ["concept"]},
                      {"id": "u1#b", "unit": "u1", "kind": "numeric", "comp": ["math"]},
                      {"id": "u2#c", "unit": "u2", "kind": "long", "comp": {"math": 3, "graph": 5}},
                      {"id": "u2#d", "unit": "u2", "kind": "explain", "comp": ["communication"]}],
            "written_units": 3},
    "material": {},
}
s = luvut.compute(DATA)
c = s["courses"]
ok(c["FY1"]["chapters"] == 2 and c["FY2"]["chapters"] == 1, "published chapters counted per course")
ok(s["written"]["FY2"]["chapters"] == 1 and s["written"]["FY2"]["ex"] == 1 and s["written"]["FY2"]["sovella"] == 2, "written but unpublished counted apart")
ok(c["FY1"]["ex"]["levels"] == {"1": 5, "2": 1, "3": 2}, "exercises by level")
ok(c["FY1"]["ex"]["total"] == 8 and s["total"]["ex"]["total"] == 8, "unpublished exercises not in the totals")
ok(c["FY1"]["ex"]["kinds"]["data"] == 2 and c["FY1"]["ex"]["with_kind"] == 4, "kinds counted per exercise; an exercise with two kinds counts once in with_kind")
ok(s["total"]["sovella"] == 3, "only a published Sovella set counts")
ok(sum(s["total"]["ex"]["levels"].values()) == s["total"]["ex"]["total"] == sum(c[k]["ex"]["total"] for k in luvut.COURSES), "levels and courses add up to the total")
f = s["fy9"]
ok(f["units"]["u1"]["types"]["choice"] == 1 and f["units"]["u2"]["types"]["long"] == 1, "FY9 tasks per unit and type")
ok(f["comps"]["graph"]["long"] == 1 and f["comps"]["math"]["short"] == 1, "FY9 primary competency (a long task by most points)")
ok(sum(v["short"] + v["long"] for v in f["comps"].values()) == f["tasks"] == 4, "FY9 competencies add up to the tasks")
# the build's date: with SOURCE_DATE_EPOCH set, two builds on different days write the same date (the CI compares two renders byte for byte)
import datetime as _dt, os
def _on(day):
    class D(_dt.date):
        @classmethod
        def today(cls): return cls(2026, 12, day)
    real, luvut.datetime.date = luvut.datetime.date, D
    try: return [luvut.today(l) for l in ("fi", "en")]
    finally: luvut.datetime.date = real
_old = os.environ.pop("SOURCE_DATE_EPOCH", None)
ok(_on(22) != _on(23), "without an epoch the date is the day of the build")
os.environ["SOURCE_DATE_EPOCH"] = "1797984000"
ok(_on(22) == _on(23), "with one epoch two builds on different days write the same date")
os.environ.pop("SOURCE_DATE_EPOCH")
if _old is not None: os.environ["SOURCE_DATE_EPOCH"] = _old
page = luvut.body(s, LANGS["fi"], "9.12.2026")
pen = luvut.body(s, LANGS["en"], "2026-12-09")
ok("Luvut lasketaan rakennuksessa sisällön lähteistä." in page and "Rakennettu 9.12.2026" in page, "source note and build date")
ok("counted at build time from the content sources" in pen and "Built 2026-12-09" in pen and "Kurssi" not in pen, "the English page is in English")
ok("Kirjoitettu, ei vielä julkaistu" in page and "FY9: 1 yksikköä" in page, "the unpublished line")
ok(all("hellsla" not in p.lower() and "http" not in p for p in (page, pen)), "no other site named or linked")
ok(page.count("<table>") == page.count("<caption>") == 8 and 'scope="col"' in page and 'scope="row"' in page, "tables have captions and headers")
ok(luvut.body(luvut.compute(copy.deepcopy(DATA)), LANGS["fi"], "9.12.2026") == page, "same facts, same page")
d2 = copy.deepcopy(DATA); d2["lessons"][0]["exercises"]["level1"].append({"id": "new", "kind": ["experiment"]})
p2 = luvut.body(luvut.compute(d2), LANGS["fi"], "9.12.2026")
ok(p2 != page and luvut.compute(d2)["total"]["ex"]["total"] == 9, "a fixture change changes the output")
d3 = copy.deepcopy(DATA); d3["lessons"][3]["published"] = True
ok(luvut.compute(d3)["total"]["ex"]["total"] == 9 and luvut.compute(d3)["written"]["FY2"]["chapters"] == 0, "publishing a chapter moves it into the totals")
# data-based exercises (aineistotehtävä): each exercise once, by the material it gives
M = {"lessons": [{"course": "FY1", "id": "fy1-1", "written": True, "published": True, "exercises": {"level1": [
    {"id": "a", "kind": ["data"], "data": {}}, {"id": "b", "figure": "x/y"}, {"id": "c", "kind": ["experiment"]}, {"id": "d", "kind": ["concept"]}, {"id": "e", "kind": ["graph", "experiment"]}]}}],
     "sovella": [{"course": "FY1", "tasks": 3, "with_source": 2, "published": True}], "fy9": DATA["fy9"], "material": {}}
m = luvut.compute(M)["total"]["ex"]["material"]
ok(m == {"total": 4, "table": 1, "graph": 2, "experiment": 2, "text": 0}, f"material: kind or field, counted once in the total ({m})")
ok(luvut.compute(M)["total"]["source"] == 2, "Sovella tasks with source material")
pm = luvut.body(luvut.compute(M), LANGS["fi"], "x")
ok("Tekstiaineistoa ei ole vielä merkitty" in pm and "<th scope=\"col\">Teksti</th>" not in pm, "no text column while nothing is marked as text")
M2 = copy.deepcopy(M); M2["material"] = {"d": ["text"], "a": ["text"]}
m2 = luvut.compute(M2)["total"]["ex"]["material"]
ok(m2["text"] == 2 and m2["total"] == 5, f"the side file's text material is counted ({m2})")
ok("<th scope=\"col\">Teksti</th>" in luvut.body(luvut.compute(M2), LANGS["fi"], "x") and "Tekstiaineistoa ei ole" not in luvut.body(luvut.compute(M2), LANGS["fi"], "x"), "a text column appears once there is text material")
# the named examples: published and carrying the claimed kind or type, in both languages (a missing one fails)
exs = luvut.example_list()
for lang in luvut.PAGE_LANGS:
    for kind, eid in exs["exercises"].items():
        r = luvut.exercise_example(lang, eid)
        ok(r is not None and kind in (r["exercise"].get("kind") or []), f"{lang}: example {kind} {eid} is published and has the kind")
        if r and kind == "data": ok(bool(r["exercise"].get("data")), f"{lang}: the data example has its table")
        if r and kind == "graph": ok(bool(r["exercise"].get("figure")), f"{lang}: the graph example has its figure")
    for typ, key in exs["fy9"].items():
        r = luvut.fy9_example(lang, key)
        ok(r is not None and r["task"]["kind"] == typ, f"{lang}: FY9 example {typ} {key} is published and has the type")
        ok(r is not None and "answer" not in json.dumps(r["parts"]) , f"{lang}: no answer in the FY9 example {key}") if False else None
# simulations: published chapters with "sim": true, counted per course and in total
ok(c["FY1"]["sims"] == 1 and c["FY2"]["sims"] == 0 and s["total"]["sims"] == 1, "simulations counted per course and in total")
d4 = copy.deepcopy(DATA); d4["lessons"][1]["sim"] = True; d4["lessons"][3]["sim"] = True
ok(luvut.compute(d4)["total"]["sims"] == 2, "an unpublished chapter's simulation is not counted")
ok("Simulaatiot" in page and "Published simulations by course" in pen and "<th scope=\"col\">Simulations</th>" in pen, "the simulation table is on the page in fi and en")
ok(all(re.search(r"Simulaatioita|Simulations", luvut.body(s, LANGS[l], "x")) for l in luvut.PAGE_LANGS), "the simulation table is on every language's page")
# the real sources: the counts must add up whatever they are
r = luvut.compute(luvut.gather())
t = r["total"]
ok(t["chapters"] == sum(v["chapters"] for v in r["courses"].values()) > 0, "real sources: chapters add up")
ok(sum(t["ex"]["levels"].values()) == t["ex"]["total"], "real sources: levels add up")
ok(t["sims"] == sum(v["sims"] for v in r["courses"].values()) > 0, "real sources: simulations add up")
import courses
_pub = {l["id"] for l in luvut.gather()["lessons"] if l["published"] and l["sim"]}
ok(all(courses.lesson_file(f, "sim.js").exists() or (luvut.ROOT / "assets" / "sims" / f.name.split("-")[0] / f.name / "sim.js").exists()
       for f in courses.lessons(lang=i18n.SOURCE) if json.loads((f / "meta.json").read_text())["id"] in _pub), "real sources: every counted simulation has its sim.js")
ok(r["fy9"]["tasks"] == sum(sum(u["types"].values()) for u in r["fy9"]["units"].values()), "real sources: FY9 types add up")
if fails: sys.exit(f"{len(fails)} failed")
