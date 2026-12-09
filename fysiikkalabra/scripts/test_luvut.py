"""Luvut (work queue 73.1): the counts of the page /luvut. compute() gives the same numbers from the same facts, the totals add up,
a changed fixture changes the output, unpublished sources stay in their own line, and the page names no other site.

  python scripts/test_luvut.py
"""
import copy, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import luvut

fails = []
def ok(cond, what):
    if not cond: fails.append(what)
    print(("ok   " if cond else "FAIL ") + what)

def ex(*kinds_per_level):
    return {f"level{i + 1}": [{"id": f"x{i}{j}", "kind": k} for j, k in enumerate(ks)] for i, ks in enumerate(kinds_per_level)}

DATA = {
    "lessons": [
        {"course": "FY1", "id": "fy1-1", "written": True, "published": True, "exercises": ex([["data"], ["data", "graph"], None], [["concept"]], [None])},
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
    "date": "9.12.2026",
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
page = luvut.body(s)
ok("Luvut lasketaan rakennuksessa sisällön lähteistä." in page and "Rakennettu 9.12.2026" in page, "source note and build date")
ok("Kirjoitettu, ei vielä julkaistu" in page and "FY9: 1 yksikköä" in page, "the unpublished line")
ok("hellsla" not in page.lower() and "http" not in page, "no other site named or linked")
ok(page.count("<table>") == page.count("<caption>") == 7 and 'scope="col"' in page and 'scope="row"' in page, "tables have captions and headers")
ok(luvut.body(luvut.compute(copy.deepcopy(DATA))) == page, "same facts, same page")
d2 = copy.deepcopy(DATA); d2["lessons"][0]["exercises"]["level1"].append({"id": "new", "kind": ["experiment"]})
p2 = luvut.body(luvut.compute(d2))
ok(p2 != page and luvut.compute(d2)["total"]["ex"]["total"] == 9, "a fixture change changes the output")
d3 = copy.deepcopy(DATA); d3["lessons"][3]["published"] = True
ok(luvut.compute(d3)["total"]["ex"]["total"] == 9 and luvut.compute(d3)["written"]["FY2"]["chapters"] == 0, "publishing a chapter moves it into the totals")
# the real sources: the counts must add up whatever they are
r = luvut.compute(luvut.gather())
t = r["total"]
ok(t["chapters"] == sum(v["chapters"] for v in r["courses"].values()) > 0, "real sources: chapters add up")
ok(sum(t["ex"]["levels"].values()) == t["ex"]["total"], "real sources: levels add up")
ok(r["fy9"]["tasks"] == sum(sum(u["types"].values()) for u in r["fy9"]["units"].values()), "real sources: FY9 types add up")
if fails: sys.exit(f"{len(fails)} failed")
