"""FY9-valmentaja, the competence view and the recommendations (work queue 11b PR 4; templates/valmentaja.js, docs/FY9_ADAPTIVE_PLAN.md 5, 6, 7.3).
Usage: python scripts/test_valmentaja_coach.py [site|preview]   (default: site, else preview)

Golden cases (window.flCoach, the pure functions, on a small fixed index and fixed logs; a change of a weight shows as a change here):
  empty log, only self-assessment, a guesser, one weak topic, a revisit that is due, everything strong, a log of rows this index does not know,
  a tie, a follow-up task, the minutes left, no stuck topic, over the night, a day in the student's own time zone, folding old rows into cells,
  a second attempt that is not evidence
The pages (fi, en, fi-easy): the coach page and the row on the course page, without a script, with no data, with a log, with blocked storage,
  Tyhjennä, no network request, at 360 and 1280 px no overflow and every control 40 px or more
Exit status 1 on any failure."""
import functools, http.server, json, pathlib, re, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
SITE = ROOT / (args[0] if args and (ROOT / args[0]).is_dir() else ("site" if (ROOT / "site" / "FY9-valmentaja.html").is_file() else "preview"))
KEY = "ruukkilabra:fy9-valmentaja"
fails = 0
DIAG_HREF = "fy9-koe.html#testi-ohje"   # PR 7b: straight to the 24-task diagnostic (section 5 Esimerkit: its instruction, then the module boxes)


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


if not (SITE / "FY9-valmentaja.html").is_file():
    print("FAIL FY9-valmentaja.html is not built in", SITE); sys.exit(1)


def views(p, tab):
    """Open a view of the tabbed page (78.2) and the boxes of it that hold something."""
    p.evaluate("(t) => { document.getElementById('coach-tab-' + t).click(); for (const e of document.querySelectorAll('#coach-p-' + t + ' details.coach-view')) if (!e.hidden) e.open = true; }", tab)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}/"


def task(i, unit, kind, comp, minutes, **kw):
    t = {"id": i, "unit": unit, "kind": kind, "check": "auto" if kind in ("choice", "numeric") else "self", "comp": comp, "min": minutes, "href": f"{unit}.html#{i.split('#')[-1]}", "title": i}
    t.update(kw); return t


INDEX = {"units": [{"id": u, "chapter": 1, "title": u, "n": f"1.{k}"} for k, u in enumerate(("fy9-a", "fy9-b", "fy9-c"), 1)], "tasks": [
    task("fy9-a#c1", "fy9-a", "choice", ["concept"], 2), task("fy9-a#n1", "fy9-a", "numeric", ["math"], 4, followups=["fy9-c#n1"]),
    task("fy9-a#n2", "fy9-a", "numeric", ["math"], 4), task("fy9-a#n3", "fy9-a", "numeric", ["math"], 4), task("fy9-a#e1", "fy9-a", "explain", ["communication"], 5),
    task("fy9-a-s1", "fy9-a", "long", {"math": 6, "concept": 4}, 30),
    task("fy9-b#n1", "fy9-b", "numeric", ["math"], 4), task("fy9-b#c1", "fy9-b", "choice", ["concept"], 2), task("fy9-b#c2", "fy9-b", "choice", ["concept"], 2),
    task("fy9-c#n1", "fy9-c", "numeric", ["math"], 4), task("fy9-c#c1", "fy9-c", "choice", ["concept"], 2)]}


def unit(u, k, course=None):
    o = {"id": u, "chapter": 1, "title": u, "n": f"1.{k}"}
    if course: o["course"] = course
    return o


def mk(u):
    return [task(f"{u}#c1", u, "choice", ["concept"], 2), task(f"{u}#c2", u, "choice", ["graph"], 2), task(f"{u}#n1", u, "numeric", ["math"], 4), task(f"{u}#n2", u, "numeric", ["math"], 4),
            task(f"{u}#e1", u, "explain", ["communication"], 5), task(f"{u}#i1", u, "interpret", ["graph"], 4),
            task(f"{u}-s1", u, "long", {"math": 6, "concept": 4}, 30), task(f"{u}-s2", u, "long", {"transfer": 5, "communication": 5}, 30)]


# PR 4b: three units, two of them of a course each (1 and 2), the third (an exam unit) of none
INDEX2 = {"units": [unit("fy9-a", 1, 1), unit("fy9-b", 2, 2), unit("fy9-x", 3)], "tasks": mk("fy9-a") + mk("fy9-b") + mk("fy9-x")}


def row(day, tid, way="a", result="ok", first=1, hints=0, mistake=None, mode="p", hour="10:00"):
    return [f"{day}T{hour}Z", tid, way, result, first, hints, mistake, mode]


def D(log, cells=None): return {"v": 1, "log": log, "cells": cells or {}}


with sync_playwright() as pw:
    b = launch(pw)
    ctx = b.new_context(timezone_id="Europe/Helsinki")
    pg = ctx.new_page()
    pg.goto(BASE + "FY9-valmentaja.html")
    ev = lambda f, *a: pg.evaluate(f, list(a))
    recommend = lambda d, today, o=None: ev("([i, d, t, o]) => window.flCoach.recommend(i, d, t, o)", INDEX, d, today, o)
    cells = lambda d, today: ev("([i, d, t]) => window.flCoach.cells(d.log, i, t, d.cells)", INDEX, d, today)
    ids = lambda r: [x["id"] for x in r["recs"]]

    # 1 an empty log: only the diagnostic is offered
    r = recommend(D([]), "2026-11-23")
    expect("an empty log: no recommendation, the diagnostic is offered", r["diag"] and r["recs"] == [], r)
    r = recommend(D([row("2026-11-01", "unknown#x")]), "2026-11-23")
    expect("rows of tasks this index does not know are no evidence", r["diag"], r)

    # 2 only self-assessment never gives Vahva and says so
    log = [row(f"2026-11-{d:02d}", "fy9-a-s1", "s", 0.9) for d in (10, 12, 14)] + [row("2026-11-16", "fy9-a-s1", "s", 0.9, first=1, hour="11:00")]
    c = cells(D(log), "2026-11-23")["fy9-a|math"]
    expect("four own assessments of 0.9 (weight 0.6): Kehittyy, by the student's own assessment, never Vahva", c["state"] == "growing" and c["own"], c)

    # 3 a guesser: right choices, one day, are not Vahva
    log = [row("2026-11-20", t) for t in ("fy9-b#c1", "fy9-b#c2", "fy9-a#c1")]
    c = cells(D(log), "2026-11-23")["fy9-b|concept"]
    expect("two right choices in one day: Näyttöä vähän (weight 0.7 each)", c["state"] == "few" and abs(c["W"] - 1.4) < 1e-9, c)
    log = [row("2026-11-18", "fy9-b#n1"), row("2026-11-19", "fy9-a#n1"), row("2026-11-20", "fy9-a#n2"), row("2026-11-21", "fy9-a#n3")]
    cs = cells(D(log), "2026-11-23")
    expect("right numbers on four days: fy9-a math is Vahva, 3 tasks on 3 days, not due yet", cs["fy9-a|math"]["state"] == "strong" and cs["fy9-a|math"]["n"] == 3 and cs["fy9-a|math"]["days"] == 3 and not cs["fy9-a|math"]["due"], cs["fy9-a|math"])
    expect("a topic with one right number is Näyttöä vähän", cs["fy9-b|math"]["state"] == "few", cs["fy9-b|math"])
    expect("a cell with no attempt is Ei vielä näyttöä", cs["fy9-c|math"]["state"] == "none", cs["fy9-c|math"])

    # 4 a second attempt is practice, not evidence
    log = [row("2026-11-20", "fy9-a#n1", result="no"), row("2026-11-20", "fy9-a#n1", first=0), row("2026-11-21", "fy9-a#n1", first=0)]
    c = cells(D(log), "2026-11-23")["fy9-a|math"]
    expect("only the first attempt counts: one wrong number, then two right ones that are practice", abs(c["W"] - 1) < 1e-9 and c["M"] == 0, c)

    # 5 one weak topic
    log = [row("2026-11-21", "fy9-a#n1", result="no", mistake=1), row("2026-11-22", "fy9-a#n2", result="no")]
    c = cells(D(log), "2026-11-23")["fy9-a|math"]
    expect("two wrong numbers: Harjoittele", c["state"] == "practise" and c["M"] == 0, c)
    r = recommend(D(log), "2026-11-23")
    expect("the follow-up of a task that went wrong is among the three, with that reason", any(x["id"] == "fy9-c#n1" and x["reason"]["key"] == "wrong" for x in r["recs"]), r["recs"])
    expect("the tasks touched in the last 7 days are not recommended", not {"fy9-a#n1", "fy9-a#n2"} & set(ids(r)), ids(r))
    expect("at most one task per cell and two per unit, three in all", len(r["recs"]) <= 3 and len({x["cell"] for x in r["recs"]}) == len(r["recs"]) and all(sum(x["task"]["unit"] == u for x in r["recs"]) <= 2 for u in ("fy9-a", "fy9-b", "fy9-c")), r["recs"])
    expect("with a weak cell the three include a task the page checks", any(x["task"]["check"] == "auto" for x in r["recs"]))

    # 6 a revisit that is due, and over the night
    log = [row("2026-11-10", "fy9-a#n1"), row("2026-11-11", "fy9-a#n2"), row("2026-11-12", "fy9-a#n3")]
    c1 = cells(D(log), "2026-11-13")["fy9-a|math"]
    expect("Vahva after three right numbers on three days (the revisit is 2 -> 5 -> 10 days: next 2026-11-22)", c1["state"] == "strong" and c1["next"] == "2026-11-22" and not c1["due"], c1)
    c2 = cells(D(log), "2026-11-22")["fy9-a|math"]
    expect("the day the revisit falls: Vahva, kertaa pian", c2["state"] == "strongdue" and c2["due"], c2)
    c3 = cells(D(log), "2026-11-21")["fy9-a|math"]
    expect("the day before: still Vahva (over the night the state changes)", c3["state"] == "strong", c3)
    r = recommend(D(log), "2026-11-22")
    first = next((x for x in r["recs"] if x["cell"] == "fy9-a|math"), None)
    expect("a due cell's task is recommended with 'Kertaus: edellisestä kerrasta N pv'", first and first["reason"]["key"] == "stale" and first["reason"]["days"] == 10, r["recs"])

    # 7 everything strong
    log = []
    for t in INDEX["tasks"]:
        if t["id"] == "fy9-a-s1": continue
        for k, day in enumerate(("2026-11-01", "2026-11-02", "2026-11-03")): log.append(row(day, t["id"], hour=f"1{k}:00"))
    r = recommend(D(log), "2026-11-05")
    expect("everything strong, nothing due, every task but one done this week: only the untouched task is offered", ids(r) == ["fy9-a-s1"], r["recs"])
    r = recommend(D(log), "2026-11-20")
    expect("a fortnight later (all strong, revisits due 2026-11-13): the due cells' tasks come back, three at most", 1 <= len(r["recs"]) <= 3 and any(x["reason"]["key"] == "stale" for x in r["recs"]), r["recs"])

    # 8 a tie goes by the course's order, then the page's
    r = recommend(D([row("2026-11-22", "fy9-c#c1")]), "2026-11-23")
    expect("equal scores: the earlier unit first, one task per cell, two per unit", ids(r) == ["fy9-a#c1", "fy9-a#n1", "fy9-b#n1"], ids(r))
    r1 = recommend(D([row("2026-11-20", "fy9-b#c1", result="no")]), "2026-11-23"); r2 = recommend(D([row("2026-11-20", "fy9-b#c1", result="no")]), "2026-11-23")
    expect("the recommendation is deterministic", r1 == r2)

    # 9 the minutes left
    r = recommend(D([row("2026-11-20", "fy9-b#c1", result="no")]), "2026-11-23", {"budget": 3})
    expect("with 3 minutes left only tasks of 3 minutes or less", r["recs"] and all(x["task"]["min"] <= 3 for x in r["recs"]), r["recs"])
    r = recommend(D([row("2026-11-20", "fy9-b#c1", result="no")]), "2026-11-23", {"budget": 0})
    expect("with no minutes left nothing is recommended", r["recs"] == [], r["recs"])

    # 10 no stuck topic: many tasks of one weak cell
    log = [row("2026-11-22", "fy9-a#n1", result="no")]
    r = recommend(D(log), "2026-11-23")
    expect("a weak topic does not fill the list: no two tasks of one cell", len({x["cell"] for x in r["recs"]}) == len(r["recs"]) and sum(x["cell"] == "fy9-a|math" for x in r["recs"]) <= 1, r["recs"])

    # 11 the student's own day (Pacific/Auckland is a day ahead of UTC at 23:30 UTC)
    ctx2 = b.new_context(timezone_id="Pacific/Auckland"); pg2 = ctx2.new_page(); pg2.goto(BASE + "FY9-valmentaja.html")
    day = pg2.evaluate("([i, d]) => window.flCoach.evidence(d.log, i).map((e) => e.day)", [INDEX, D([row("2026-11-20", "fy9-a#n1", hour="23:30")])])
    expect("a row at 23:30 UTC is the student's next day in New Zealand", day and day[0] == "2026-11-21", day)
    ctx2.close()

    # 12 old rows folded into the cells: the state is the same
    log = [row(f"2026-{m:02d}-{d:02d}", t) for m, d in ((9, 1), (9, 5), (9, 9)) for t in ("fy9-a#n1", "fy9-a#n2")]
    log += [row("2026-11-20", "fy9-a#n3"), row("2026-11-21", "fy9-b#c1")]
    before = cells(D(log), "2026-11-23")
    folded = pg.evaluate("""([i, d]) => { d.log = d.log.concat(Array.from({length: 2100}, (_, k) => ['2026-11-22T10:00Z', 'fy9-c#c1', 'a', 'ok', 0, 0, null, 'p'])); window.flCoach.compact(d, i); return d; }""", [INDEX, D(log)])
    expect("more than 2000 rows are folded: the log is cut to 1500 and the oldest evidence is kept in cells", len(folded["log"]) == 1500 and "fy9-a|math" in folded["cells"] and len(folded["cells"]["fy9-a|math"]["ev"]) <= 6, {k: (len(v) if hasattr(v, "__len__") else v) for k, v in folded.items()})
    after = cells(folded, "2026-11-23")
    expect("the state of a cell is the same after folding", after["fy9-a|math"]["state"] == before["fy9-a|math"]["state"] and abs(after["fy9-a|math"]["M"] - before["fy9-a|math"]["M"]) < 1e-9, (before["fy9-a|math"], after["fy9-a|math"]))

    # a task whose rows show no result: a written solution marked done carries none
    c = cells(D([row("2026-11-20", "fy9-a-s1", "s", None)]), "2026-11-23")["fy9-a|math"]
    expect("a written solution marked done (no result) is no evidence", c["state"] == "none", c)

    # ---- PR 4b: the goal and the courses taken ----
    ctx3 = b.new_context(timezone_id="Europe/Helsinki"); pg3 = ctx3.new_page(); pg3.goto(BASE + "FY9-valmentaja.html")
    rec2 = lambda d, o=None: pg3.evaluate("([i, d, t, o]) => window.flCoach.recommend(i, d, t, o)", [INDEX2, d, "2026-11-23", o])
    log2 = [row("2026-11-20", "fy9-a#n1", result="no"), row("2026-11-21", "fy9-b#c1", result="no")]
    base = rec2(D(log2)); kinds = lambda r: [x["task"]["kind"] for x in r["recs"]]
    expect("PR 4b: no goal and no course: the recommendation is the one of PR 4 (no setting changes it)", base == rec2(D(log2), {"goal": None, "courses": []}) and len(base["recs"]) == 3, ids(base))
    le, mc, ba = (rec2(D(log2), {"goal": g}) for g in ("LE", "MC", "BA"))
    expect("L-E: at least two of the three are long, explaining or reading tasks, at most one is a plain choice or number", sum(k in ("long", "explain", "interpret") for k in kinds(le)) >= 2 and sum(k in ("choice", "numeric") for k in kinds(le)) <= 1, kinds(le))
    expect("B-A: no long task while short ones are left, and at least two short tasks the page checks", kinds(ba).count("long") == 0 and sum(k in ("choice", "numeric") for k in kinds(ba)) >= 2, kinds(ba))
    expect("M-C: about half and half, at most two long and at most two short, both present", 1 <= kinds(mc).count("long") <= 2 and 1 <= sum(k != "long" for k in kinds(mc)) <= 2, kinds(mc))
    expect("the three goals give three different mixes", len({tuple(ids(x)) for x in (le, mc, ba)}) == 3, [ids(x) for x in (le, mc, ba)])
    expect("a goal keeps the limits of PR 4: three at most, one per cell, two per unit, the same each time", all(len(x["recs"]) <= 3 and len({y["cell"] for y in x["recs"]}) == len(x["recs"]) and all(sum(y["task"]["unit"] == u for y in x["recs"]) <= 2 for u in ("fy9-a", "fy9-b", "fy9-x")) for x in (le, mc, ba)) and le == rec2(D(log2), {"goal": "LE"}))
    c2 = rec2(D(log2), {"courses": [2]})
    expect("a course not ticked: its unit is in no recommendation, a unit of no course stays", c2["recs"] and not any(x["task"]["unit"] == "fy9-a" for x in c2["recs"]) and not any(k.startswith("fy9-a|") for k in c2["cells"]) and any(k.startswith("fy9-b|") for k in c2["cells"]) and any(k.startswith("fy9-x|") for k in c2["cells"]), ids(c2))
    c1 = rec2(D(log2), {"courses": [1], "goal": "LE"})
    expect("with course 1 ticked only fy9-a and fy9-x are offered, with any goal", c1["recs"] and all(x["task"]["unit"] in ("fy9-a", "fy9-x") for x in c1["recs"]), ids(c1))
    expect("evidence of a course that is not ticked still means there is evidence (no diagnostic offered)", not rec2(D([row("2026-11-20", "fy9-a#n1")]), {"courses": [2]})["diag"])
    expect("the settings store: read, write, remove", pg3.evaluate("""() => { const f = window.flCoach, k = f.SET_KEY;
        f.writeSet({ goal: 'MC', courses: [3, 1] }); const a = f.readSet(); f.writeSet({ goal: null, courses: [] }); return k === 'ruukkilabra:fy9-tavoite' && JSON.stringify(a) === '{"goal":"MC","courses":[3,1]}'.replace('[3,1]', '[1,3]') && localStorage.getItem(k) === null; }"""))
    expect("a damaged or foreign setting is ignored", pg3.evaluate("""() => { const f = window.flCoach, k = f.SET_KEY, out = [];
        for (const v of ['{no', '{"v":2,"goal":"LE"}', '{"v":1,"goal":"XX","courses":[0,9,"a",2,2]}']) { localStorage.setItem(k, v); out.push(JSON.stringify(f.readSet())); } localStorage.removeItem(k); return out.join('|'); }""") == '{"goal":null,"courses":[]}|{"goal":null,"courses":[]}|{"goal":null,"courses":[2]}')
    # ---- 69.3: difficulty ladders and one task at a time (pure functions of the log; nothing is stored) ----
    def tk(i, u, tier, minutes=2):
        t = task(i, u, "numeric", ["math"], minutes)
        if tier is not None: t["tier"] = tier
        return t
    LAD = {"units": [unit("fy9-a", 1), unit("fy9-b", 2), unit("fy9-c", 3)], "tasks":
           [tk(f"fy9-a#r{k}", "fy9-a", 1) for k in range(1, 8)] + [tk(f"fy9-a#p{k}", "fy9-a", 2, 4) for k in range(1, 7)] + [tk("fy9-a-y1", "fy9-a", 3, 30), tk("fy9-a#none", "fy9-a", None),
            tk("fy9-b#p1", "fy9-b", 2, 4), tk("fy9-b#p2", "fy9-b", 2, 4), tk("fy9-c#r1", "fy9-c", 1)]}
    lad = lambda log, u="fy9-a": ev("([i, l, u]) => window.flCoach.ladder(l, i, u)", LAD, log, u)
    rt = lambda ids, **kw: [row("2026-11-20", i, **kw) for i in ids]
    L = lad([])
    expect("an empty log: three tiers, no dots, Rutiini is the current one", [x["tier"] for x in L["tiers"]] == [1, 2, 3] and all(x["right"] == 0 and x["dots"] == 0 for x in L["tiers"]) and L["cur"] == 1, L)
    expect("a task with no tier field counts as Perus (the tier-2 total is 7: p1-p6 and the one with no field)", {x["tier"]: x["total"] for x in L["tiers"]} == {1: 7, 2: 7, 3: 1}, L["tiers"])
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 5)]))
    expect("four right at the first attempt: four dots, the tier is still the current one, no lock", L["tiers"][0]["dots"] == 4 and L["cur"] == 1 and L["tiers"][0]["next"]["id"] == "fy9-a#r5", L["tiers"][0])
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 6)]))
    expect("five right at the first attempt: the next tier is the current one", L["tiers"][0]["dots"] == 5 and L["cur"] == 2, L)
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 5)]) + rt(["fy9-a#r5"], result="no") + rt(["fy9-a#r6"], first=0))
    expect("a wrong first attempt and a later right attempt do not count (only the first attempt)", L["tiers"][0]["right"] == 4 and L["cur"] == 1, L["tiers"][0])
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 5)]) + rt(["fy9-a#r5"], way="s", result=1.0) + rt(["fy9-b#p1", "fy9-c#r1"]))
    expect("an own assessment and the rows of other topics do not count towards the rung", L["tiers"][0]["right"] == 4 and L["cur"] == 1, L["tiers"][0])
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 5)]) + rt(["fy9-a#r5"], hints=1))
    expect("a right first attempt after a hint is a right first attempt", L["tiers"][0]["right"] == 5, L["tiers"][0])
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 8)] + [f"fy9-a#p{k}" for k in range(1, 6)]))
    expect("five right in Rutiini and in Perus: YO-tyyli is the current tier; the dots stay at five with seven right", L["cur"] == 3 and L["tiers"][0]["dots"] == 5 and L["tiers"][0]["right"] == 7 and L["tiers"][1]["dots"] == 5, L)
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 8)] + [f"fy9-a#p{k}" for k in range(1, 7)] + ["fy9-a-y1"]))
    expect("the top tier stays current when every rung is full; an easier tier can still be opened (its next task is a link)", L["cur"] == 3 and all(x["next"]["href"] for x in L["tiers"]), L["cur"])
    L = lad([], "fy9-b")
    expect("a topic with no Rutiini tasks has no Rutiini card and starts at Perus", [x["tier"] for x in L["tiers"]] == [2] and L["cur"] == 2, L)
    L = lad(rt([f"fy9-a#r{k}" for k in range(1, 8)]))
    expect("the next task of a full tier is the first one not tried, else the first one not right", L["tiers"][0]["next"]["id"] in {f"fy9-a#r{k}" for k in range(1, 8)} and L["tiers"][1]["next"]["id"] == "fy9-a#none", L["tiers"])   # the shortest first: the task with no tier field (2 min) comes before p1 (4 min)
    nx = lambda d, today, o=None: ev("([i, d, t, o]) => window.flCoach.nextOne(i, d, t, o)", LAD, d, today, o)
    N = nx(D([]), "2026-11-23")
    expect("one at a time with an empty log: the diagnostic is offered, no task", N["diag"] and N["rec"] is None and N["done"] == 0, N)
    log = rt(["fy9-a#r1", "fy9-b#p1"])
    N = nx(D(log), "2026-11-23")
    r0 = ev("([i, d, t]) => window.flCoach.recommend(i, d, t, {})", LAD, D(log), "2026-11-23")
    expect("one at a time gives the first recommendation, with its reason", N["rec"] and N["rec"]["id"] == r0["recs"][0]["id"] and N["rec"]["reason"]["key"], N)
    # the ladder decides the tier: two topics whose only recommendable tasks are a tier above the current rung get a task of the current tier
    LAD2 = {"units": [unit("fy9-a", 1)], "tasks": [tk("fy9-a#h1", "fy9-a", 3, 30), tk("fy9-a#r1", "fy9-a", 1), tk("fy9-a#r2", "fy9-a", 1), tk("fy9-a#p1", "fy9-a", 2, 4)]}
    nx2 = lambda d, today, o=None: ev("([i, d, t, o]) => window.flCoach.nextOne(i, d, t, o)", LAD2, d, today, o)
    n2 = nx2(D([row("2026-11-20", "fy9-a#r1", result="no")]), "2026-11-23")
    expect("the card never offers a tier above the topic's current rung while an untried task of the current tier is left", n2["rec"] and n2["rec"]["task"].get("tier") == 1 and n2["rec"]["id"] == "fy9-a#r2", n2)
    n3 = nx2(D([row("2026-11-20", "fy9-a#r1", result="no")]), "2026-11-23", {"skip": ["fy9-a#r2"]})
    expect("Ohita on the last untried task of the tier lets the recommendation stand (nothing is forced)", n3["rec"] is not None and n3["rec"]["id"] != "fy9-a#r2", n3)
    sk = nx(D(log), "2026-11-23", {"skip": [N["rec"]["id"]]})
    expect("Ohita: the skipped task is not offered again and the next best is", sk["rec"] and sk["rec"]["id"] != N["rec"]["id"], sk)
    allids = [t_["id"] for t_ in LAD["tasks"]]
    expect("when every task is skipped there is none left (the view hides)", nx(D(log), "2026-11-23", {"skip": allids})["rec"] is None)
    expect("the count of today's tasks counts first attempts of the student's own day and nothing else", nx(D(rt(["fy9-a#r1", "fy9-a#r2"]) + rt(["fy9-a#r3"], first=0) + [row("2026-11-19", "fy9-a#r4")]), "2026-11-20")["done"] == 2)
    expect("the ladder and the one-at-a-time functions write nothing", ev("() => { const k = 'ruukkilabra:fy9-valmentaja'; return localStorage.getItem(k) === null; }") is True)

    # ---- work queue 110: "Kolme tärkeintä ensin": golden logs for the choice, each reason, each state and the links ----
    def nt(u, k, tier=2, minutes=4, **kw): return task(f"{u}#n{k}", u, "numeric", ["math"], minutes, tier=tier, **kw)
    def ct(u, k, tier=2): return task(f"{u}#c{k}", u, "choice", ["concept"], 2, tier=tier)
    FOC = {"units": [unit("fy9-a", 1, 1), unit("fy9-b", 2, 2), unit("fy9-c", 3), unit("fy9-d", 4)], "tasks":
           [task("fy9-koe#testi-1", "fy9-a", "numeric", ["math"], 4, tier=1), nt("fy9-a", 1), nt("fy9-a", 2), nt("fy9-a", 3, 1), nt("fy9-a", 4, followups=[]), nt("fy9-a", 5, 3), task("fy9-a-s1", "fy9-a", "long", {"math": 6}, 30, tier=3),
            ct("fy9-b", 1), ct("fy9-b", 2), ct("fy9-b", 3), ct("fy9-b", 4, 1),
            task("fy9-c-s1", "fy9-c", "long", {"communication": 5}, 30), task("fy9-c-s2", "fy9-c", "long", {"communication": 5}, 30), task("fy9-c-s3", "fy9-c", "long", {"communication": 5}, 30), task("fy9-c-s4", "fy9-c", "long", {"communication": 5}, 30),
            nt("fy9-d", 1), nt("fy9-d", 2), nt("fy9-d", 3)]}
    fo = lambda d, o=None, today="2026-11-23", ix=None: ev("([i, d, t, o]) => window.flCoach.focus(i, d, t, o)", ix or FOC, d, today, o)["top"]
    wr = lambda ids_, day="2026-11-20", **kw: [row(day, i, result="no", **kw) for i in ids_]
    A, B_ = ["fy9-a#n1", "fy9-a#n2"], ["fy9-b#c1", "fy9-b#c2", "fy9-b#c3"]
    expect("focus: an empty log lists nothing", fo(D([])) == [])
    expect("focus: one miss does not list a skill", fo(D(wr(A[:1]))) == [])
    t = fo(D(wr(A)))
    expect("focus: two first attempts wrong list the skill, reason wrong 2/2", [x["cell"] for x in t] == ["fy9-a|math"] and t[0]["reason"] == {"key": "wrong", "n": 2, "m": 2}, t)
    expect("focus: links: easiest tier first, no diagnostic task, nothing touched in 7 days, the third only within 12 minutes", [x["id"] for x in t[0]["tasks"]] == ["fy9-a#n3", "fy9-a#n4", "fy9-a#n5"] and t[0]["min"] == 12, t)
    expect("focus: a week later the tried tasks can be linked again", "fy9-a#n1" in [x["id"] for x in fo(D(wr(A)), today="2026-11-28", ix={**FOC, "tasks": FOC["tasks"][:3]})[0]["tasks"]])
    fu = {**FOC, "tasks": [dict(x, followups=["fy9-a#n5"]) if x["id"] == "fy9-a#n1" else x for x in FOC["tasks"]]}
    expect("focus: the follow-up of a missed task is the first link", fo(D(wr(A)), ix=fu)[0]["tasks"][0]["id"] == "fy9-a#n5")
    t = fo(D(wr(A) + wr(B_) + [row("2026-11-20", "fy9-c-s1", "s", 0.3), row("2026-11-20", "fy9-c-s2", "s", 0.3)]))
    expect("focus: at most three, one per unit, the most misses first, then the course's order", [x["cell"] for x in t] == ["fy9-b|concept", "fy9-a|math", "fy9-c|communication"], [x["cell"] for x in t])
    expect("focus: own points under half: reason low", t[2]["reason"] == {"key": "low", "n": 2}, t[2]["reason"])
    expect("focus: two long tasks give two links (a third would pass 12 minutes)", len(t[2]["tasks"]) == 2 and t[2]["min"] == 60, t[2])
    expect("focus: four weak skills: three are listed", len(fo(D(wr(A) + wr(B_) + wr(["fy9-d#n1", "fy9-d#n2"]) + [row("2026-11-20", i, "s", 0.3) for i in ("fy9-c-s1", "fy9-c-s2")]))) == 3)
    t = fo(D(wr(["fy9-a#n1"], mistake=1) + wr(["fy9-a#n1"], mistake=1, first=0, hour="11:00")))
    expect("focus: the same mistake twice lists the skill even with one miss, reason same", [x["reason"] for x in t] == [{"key": "same", "n": 2, "task": "fy9-a#n1"}], t)
    d = D(wr(A)); d["steps"] = {"fy9-a#n1": ["muunnokset"], "fy9-a#n2": ["muunnokset"]}
    expect("focus: the step the student marked on two tasks: reason step", fo(d)[0]["reason"] == {"key": "step", "step": "muunnokset", "n": 2})
    d["steps"] = {"fy9-a#n1": ["muunnokset"]}
    expect("focus: a step marked once is no reason", fo(d)[0]["reason"]["key"] == "wrong")
    t = fo(D([row("2026-11-20", i, result="close") for i in A]))
    expect("focus: two near misses: Kehittyy, listed with no goal, reason help", t and t[0]["reason"] == {"key": "help", "n": 2, "m": 2}, t)
    hi = [row("2026-11-20", i, hints=1) for i in A]
    expect("focus: right only after a hint counts as a miss", fo(D(hi))[0]["reason"]["key"] == "help")
    grow = D([row("2026-11-20", i, "s", 0.6) for i in ("fy9-c-s1", "fy9-c-s2", "fy9-c-s3", "fy9-c-s4")])
    expect("focus: a developing skill: listed for L-E and no goal; M-C takes it as enough outside concepts, maths and graphs; B-A always", [len(fo(grow, {"goal": g}, "2026-11-28")) for g in (None, "LE", "MC", "BA")] == [1, 1, 0, 0], [len(fo(grow, {"goal": g}, "2026-11-28")) for g in (None, "LE", "MC", "BA")])
    expect("focus: B-A keeps a skill marked Harjoittele", len(fo(D(wr(A)), {"goal": "BA"})) == 1)
    expect("focus: B-A links no long task while short ones are left", all(x["kind"] != "long" for x in fo(D(wr(A)), {"goal": "BA"})[0]["tasks"]))
    expect("focus: a course not ticked is not listed", [x["cell"] for x in fo(D(wr(A) + wr(B_)), {"courses": [1]})] == ["fy9-a|math"])
    expect("focus: a skill with nothing to link is left out", fo(D(wr(A)), ix={**FOC, "tasks": FOC["tasks"][1:3]}) == [])
    old = {"v": 1, "log": wr(A), "cells": {"fy9-a|math": {"next": "2026-11-25", "step": 1, "ev": [["2026-10-01", 0, 1, 1]]}}}
    expect("focus: a log with folded cells and no steps field works", [x["cell"] for x in fo(old)] == ["fy9-a|math"])
    expect("focus: deterministic and writes nothing", fo(D(wr(A))) == fo(D(wr(A))) and ev("() => localStorage.getItem('ruukkilabra:fy9-valmentaja') === null"))

    ctx3.close()
    ctx.close()

    # ---- the pages ----
    for lang in ("fi", "en", "fi-easy"):
        base = BASE + ("" if lang == "fi" else lang + "/")
        if not (SITE / ("" if lang == "fi" else lang) / "FY9-valmentaja.html").is_file(): expect(f"{lang}: the coach page is built", False); continue
        for w, h in ((360, 800), (1280, 900)):
            c = b.new_context(viewport={"width": w, "height": h}, timezone_id="Europe/Helsinki"); p = c.new_page()
            reqs = []
            p.on("request", lambda r: reqs.append(r.url))
            p.goto(base + "FY9-valmentaja.html")
            T = p.evaluate("() => JSON.parse(document.getElementById('fy9-coach').dataset.t)")
            idx = p.evaluate("() => JSON.parse(document.getElementById('fy9-index').textContent)")
            # PR 7b: the link scrolls the diagnostic into view under the sticky navigation (a closed box opens by the hash)
            q = c.new_page(); q.goto(base + "FY9-valmentaja.html")
            q.locator("#coach-one a.coach-go").click(); q.wait_for_url("**/fy9-koe.html#testi-ohje"); q.wait_for_timeout(700)
            r = q.evaluate("""() => { const e = document.getElementById('testi-ohje'), r = e.getBoundingClientRect();
                const nav = Math.max(0, ...[...document.querySelectorAll('body *')].filter(x => ['sticky', 'fixed'].includes(getComputedStyle(x).position) && x.getBoundingClientRect().top <= 5).map(x => x.getBoundingClientRect().bottom));
                return {top: r.top, h: r.height, nav, tasks: [...document.querySelectorAll('[id^="testi-"]')].filter(x => /^testi-\\d+$/.test(x.id)).length} }""")
            expect(f"{lang} {w}px: the diagnostic link lands on its instruction below the sticky navigation, 24 tasks on the page", r["h"] > 0 and r["nav"] <= r["top"] < h / 2 and r["tasks"] == 24, r)
            q.close()
            if w == 360:
                expect(f"{lang}: no data: the diagnostic is offered, no recommendation, no competency list, no Tyhjennä",
                       p.locator("#coach-one a.coach-go").count() == 1 and p.locator("#coach-one a").first.get_attribute("href") == DIAG_HREF and p.locator("li.coach-rec").count() == 0
                       and not p.locator("#coach-areas").is_visible() and p.locator(".coach-clear").count() == 0)
                views(p, "know")
                expect(f"{lang}: no data: the heat map is there, every cell Ei vielä näyttöä, and nothing is stored by looking at it",
                       p.locator("#coach-heat").is_visible() and p.locator("#coach-heat button.hm").count() > 0 and p.locator("#coach-heat button.hm:not(.s-none)").count() == 0
                       and p.evaluate("(k) => localStorage.getItem(k)", KEY) is None)
                expect(f"{lang}: free practice is always linked", p.locator('a[href="yo-sekoitin.html"]').count() >= 1 and p.locator(f'a[href="FY9.html"]').count() >= 1)
                expect(f"{lang}: the page makes no request but to itself and its own files", all(u.startswith(BASE) for u in reqs), [u for u in reqs if not u.startswith(BASE)])
                q = b.new_context(java_script_enabled=False).new_page(); q.goto(base + "FY9-valmentaja.html")
                expect(f"{lang}: without a script the page says so and still links to the mixer and the course", "JavaScript" in q.locator("noscript").inner_text() and q.locator('a[href="yo-sekoitin.html"]').count() == 1, q.content()[:200])
                q.context.close()
            # a log of real tasks: three days, a mix of right and wrong
            auto = [t for t in idx["tasks"] if t["check"] == "auto"][:40]
            log = [row(f"2026-11-{10 + k % 6:02d}", t["id"], result=("ok", "no", "ok", "close")[k % 4], mistake=0 if k % 4 == 1 else None) for k, t in enumerate(auto)]
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": log}])
            p.reload()
            expect(f"{lang} {w}px: with a log that lists skills there is one main button and no second card", p.locator("li.coach-rec").count() == 0 and p.locator("#coach-one a.coach-go").count() == 1
                   and p.locator("#coach-one .coach-one-head").count() == 0 and 1 <= p.locator(".coach-focus-rows>li").count() <= 3, p.locator("#coach-one").inner_text()[:200])
            views(p, "know")
            rows = p.locator("#coach-sum li")
            words = {T["sum_none"], T["state_practise"], T["state_growing"], T["state_strong"]}
            expect(f"{lang} {w}px: the summary is one list by topic with ONE state each (Ei vielä, Harjoittele, Kehittyy or Vahva), no mark, no topic twice, and the practice exam is no topic",
                   1 <= rows.count() <= 6 and all(rows.nth(i).locator(".coach-st").inner_text() in words for i in range(rows.count()))
                   and len(set(rows.all_inner_texts())) == rows.count() and not p.locator("#coach-sum h2").count() and "harjoituskoe" not in p.locator("#coach-sum").inner_text().lower(), p.locator("#coach-sum").inner_text()[:200])
            expect(f"{lang} {w}px: Harjoittele in the summary is a link to a task of that topic", all(rows.nth(i).locator("a.coach-st").get_attribute("href") for i in range(rows.count()) if rows.nth(i).locator("a.coach-st").count()))
            views(p, "know")
            comps = p.locator("div.coach-comp")
            expect(f"{lang} {w}px: the competency list has the six areas, flat (no box inside the box), each with its units, a word and a mark", comps.count() == 6 and p.locator("#coach-areas details").count() == 0, comps.count())
            body = p.locator("#coach-areas").inner_text()
            expect(f"{lang} {w}px: no percentage and no grade anywhere on the page", "%" not in p.locator("main").inner_text() and not re.search(r"\b\d+\s*/\s*\d+\b", p.locator(".coach-table").first.inner_text()), body[:200])
            expect(f"{lang} {w}px: the basis of a state says it is from this device", T["note"] in body)
            over = p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth")
            small = p.evaluate("() => [...document.querySelectorAll('main a, main button, main summary')].filter((e) => e.checkVisibility() && e.getBoundingClientRect().height < 40 && !e.closest('p') && !e.closest('td')).map((e) => e.textContent.trim().slice(0, 30))")
            expect(f"{lang} {w}px: no horizontal overflow and every control 40 px or more", over <= 1 and not small, (over, small))
            # 69.2: the heat map: units by the six competencies, the cells of flCoach.cells; a mark and a word, never colour alone; one tab stop; a pack per cell
            views(p, "know")
            hb = p.locator("#coach-heat button.hm")
            nrows = p.locator("#coach-heat tbody tr").count()
            expect(f"{lang} {w}px: the heat map has a row for every unit of the index and six competency columns", nrows == len(idx["units"]) and p.locator("#coach-heat thead th").count() == 6 and nrows == 16, nrows)
            st_now = p.evaluate("([i, l]) => window.flCoach.cells(l, i, window.flCoach.today(), null)", [idx, log])
            t1 = next(t for t in idx["tasks"] if t["check"] == "auto" and t["kind"] in ("choice", "numeric") and len(t["comp"] if isinstance(t["comp"], list) else list(t["comp"])) == 1)
            kk = t1["unit"] + "|" + (t1["comp"][0] if isinstance(t1["comp"], list) else list(t1["comp"])[0])
            one_state = lambda res: p.evaluate("([i, l, k]) => window.flCoach.cells(l, i, window.flCoach.today(), null)[k].state", [idx, [row("2026-11-20", t1["id"], result=res)], kk])
            expect(f"{lang} {w}px: one wrong first attempt puts the cell at Harjoittele; one right one stays Näyttöä vähän (76.5-B)", one_state("no") == "practise" and one_state("ok") == "few", (one_state("no"), one_state("ok")))
            wrong = [x for x in p.evaluate("() => [...document.querySelectorAll('#coach-heat button.hm')].map((e) => [e.dataset.k, [...e.classList], e.getAttribute('aria-label'), e.querySelector('.hm-mark').textContent])")
                     if ("s-" + st_now[x[0]]["state"]) not in x[1] or not x[3].strip() or T["state_" + st_now[x[0]]["state"]] not in x[2] or not re.search(r"\d", x[2])]
            expect(f"{lang} {w}px: every cell shows the state of the competency model as a class, a mark and a name that holds the state word and the number of tasks", hb.count() > 0 and not wrong, wrong[:2])
            hm_small = p.evaluate("() => [...document.querySelectorAll('#coach-heat button.hm')].filter((e) => e.getBoundingClientRect().height < 44 || e.getBoundingClientRect().width < 34).length")
            expect(f"{lang} {w}px: every heat map cell is 44 px high and at least 34 px wide", hm_small == 0, hm_small)
            expect(f"{lang} {w}px: the grid is one tab stop and the arrow keys move inside it", p.locator("#coach-heat button.hm[tabindex='0']").count() == 1, p.locator("#coach-heat button.hm[tabindex='0']").count())
            hb.first.focus(); p.keyboard.press("ArrowRight")
            moved = p.evaluate("() => { const e = document.activeElement; return e.matches('button.hm') ? [e.dataset.r, e.dataset.c] : null; }")
            expect(f"{lang} {w}px: ArrowRight moves to the next cell", moved is not None and moved[1] == str(int(hb.first.get_attribute("data-c")) + 1) and moved[0] == hb.first.get_attribute("data-r"), moved)
            before = p.evaluate("(k) => localStorage.getItem(k)", KEY); nreq = len(reqs)
            tgt = p.locator("#coach-heat button.hm").nth(hb.count() // 2); k = tgt.get_attribute("data-k"); tgt.click()
            pk = p.locator("#coach-heat .coach-packbox")
            u_id, comp = k.split("|")
            mine = [t for t in idx["tasks"] if t["unit"] == u_id and comp in (t["comp"] if isinstance(t["comp"], list) else list(t["comp"]))]
            nums = [int(m) for m in re.findall(r"· (\d+)", pk.locator("h4").all_inner_texts().__str__())]
            expect(f"{lang} {w}px: a cell opens its pack: the unit's tasks of that competency by tier, with the counts, a link to each and Avaa paketti",
                   pk.is_visible() and pk.locator("ol a.coach-task").count() == len(mine) and (not nums or sum(nums) == len(mine) or all(x < len(mine) for x in nums)) and pk.locator("a.coach-go").inner_text() == T["open_pack"]
                   and pk.locator("a.coach-go").get_attribute("href") in {t["href"] for t in mine}, (k, len(mine)))
            expect(f"{lang} {w}px: the pack lists the tiers in the order Rutiini, Perus, YO-tyyli and only the tiers it has",
                   [x.split(" · ")[0] for x in pk.locator("h4").all_inner_texts()] == [T["tier_" + str(n)] for n in (1, 2, 3) if any((t.get("tier") or 2) == n for t in mine)], pk.locator("h4").all_inner_texts())
            expect(f"{lang} {w}px: looking at a pack stores nothing and makes no request; the opened cell is marked", p.evaluate("(k) => localStorage.getItem(k)", KEY) == before and len(reqs) == nreq and tgt.get_attribute("aria-pressed") == "true", (len(reqs), nreq))
            expect(f"{lang} {w}px: every heat map header keeps its name for a screen reader, at the narrow width too, and every tab points at its panel (76.5-G)",
                   all('"' in p.locator(".coach-heat-table th").nth(i).aria_snapshot() for i in range(p.locator(".coach-heat-table th").count()))
                   and p.evaluate("() => [...document.querySelectorAll('[role=tab]')].every((t) => document.getElementById(t.getAttribute('aria-controls')))"))
            expect(f"{lang} {w}px: the heat map and its pack do not overflow the page", p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth") <= 1)
            # 69.3: the ladder of a topic and the one-at-a-time card
            # a log with one miss only: no skill is listed, so the one card with Ohita stays (work queue 110)
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": log[1:2]}]); p.reload()
            views(p, "train")
            one = p.locator("#coach-one")
            expect(f"{lang} {w}px: the one card shows the recommendation: the topic and tier, the time, the title, one reason, a quiet Ohita and one main button '{T['one_start']}'",
                   one.is_visible() and one.locator("h2").inner_text() == T["one_h"] and "min" in one.locator(".coach-one-head .coach-min").inner_text()
                   and one.locator(".coach-one-label").inner_text().count(" · ") >= 1 and one.locator("h3").inner_text() and one.locator(".coach-why").inner_text()
                   and one.locator("button.coach-skip").inner_text() == T["skip"] and one.locator("a.coach-go").inner_text() == T["one_start"], one.inner_text()[:200])
            first_task = one.locator("a.coach-go").get_attribute("href"); before = p.evaluate("(k) => localStorage.getItem(k)", KEY); nreq2 = len(reqs)
            expect(f"{lang} {w}px: the card's task is a task of the index and exists on its page", any(t["href"] == first_task for t in idx["tasks"]) and f'id="{first_task.split("#")[1]}"' in (SITE / ("" if lang == "fi" else lang) / first_task.split("#")[0]).read_text(errors="ignore"), first_task)
            one.locator("button.coach-skip").click()
            expect(f"{lang} {w}px: Ohita shows another task, stores nothing, makes no request, and the focus stays on the card's controls",
                   one.locator("a.coach-go").get_attribute("href") != first_task and p.evaluate("(k) => localStorage.getItem(k)", KEY) == before and len(reqs) == nreq2 and p.evaluate("() => document.activeElement.closest('#coach-one') !== null"), one.inner_text()[:120])
            p.reload(); expect(f"{lang} {w}px: a skip is not remembered (it is the page's memory only)", p.locator("#coach-one a.coach-go").get_attribute("href") == first_task)
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": log}]); p.reload()
            before = p.evaluate("(k) => localStorage.getItem(k)", KEY)
            views(p, "know")
            lad_ = p.locator("#coach-ladder .coach-ladder")
            expect(f"{lang} {w}px: the ladder has a topic choice and a card for every tier the topic has, in the order Rutiini, Perus, YO-tyyli, with the dots as text and one current",
                   lad_.is_visible() and lad_.locator("select").count() == 1 and lad_.locator("select option").count() == len(idx["units"])
                   and 1 <= lad_.locator("li.coach-rung").count() <= 3 and lad_.locator("li.coach-rung h3").all_inner_texts() == [T["tier_" + str(n)] for n in (1, 2, 3) if T["tier_" + str(n)] in lad_.locator("li.coach-rung h3").all_inner_texts()]
                   and lad_.locator("li.coach-rung[aria-current]").count() == 1 and all(re.fullmatch(r"\d/5 .+", x) for x in lad_.locator(".coach-rung-n").all_inner_texts()), lad_.inner_text()[:200])
            expect(f"{lang} {w}px: nothing is locked: every tier card has a link to a task of that tier", all(lad_.locator("li.coach-rung").nth(i).locator("a.coach-go").get_attribute("href") for i in range(lad_.locator("li.coach-rung").count())))
            lad_.locator("select").select_option(index=3)
            sel_unit = lad_.locator("select").input_value()
            expect(f"{lang} {w}px: another topic redraws its tiers and stores nothing",
                   p.evaluate("(k) => localStorage.getItem(k)", KEY) == before and all(any(t["id"] and t["unit"] == sel_unit and t["href"] == lad_.locator("li.coach-rung").nth(i).locator("a.coach-go").get_attribute("href") for t in idx["tasks"]) for i in range(lad_.locator("li.coach-rung").count())))
            tiny = p.evaluate("() => [...document.querySelectorAll('#coach-one button, #coach-one a, #coach-ladder, .coach-ladder select, .coach-ladder a')].filter((e) => e.checkVisibility() && (e.getBoundingClientRect().height < 44)).map((e) => e.textContent.trim().slice(0, 20))")
            expect(f"{lang} {w}px: the card's and the ladder's controls are 44 px high and nothing overflows", not tiny and p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth") <= 1, tiny)
            if w == 360:
                cols = p.evaluate("() => getComputedStyle(document.querySelector('.coach-ladder-list')).gridTemplateColumns.split(' ').length")
                expect(f"{lang} {w}px: on a phone the three tiers stand one under the other", cols == 1, cols)
            if lang == "fi" and w == 360: p.screenshot(path="/tmp/coach-360.png", full_page=True)
            if lang == "fi" and w == 1280: p.screenshot(path="/tmp/coach-1280.png", full_page=True)
            # work queue 110: the three skills on the real index, in this language
            auto1 = {t["id"]: t for t in idx["tasks"]}
            three = wr(["fy9-voimat#lt-4", "fy9-voimat#lt-6", "fy9-voimat#tarkistus-1"]) + wr(["fy9-energia#pelletti", "fy9-energia#hissi"], mistake=1) + wr(["fy9-energia#pelletti"], mistake=1, first=0, hour="11:00") + wr(["fy9-tasavirta#keitin", "fy9-tasavirta#kaynnistys"])
            fd = {"v": 1, "log": three, "steps": {"fy9-tasavirta#keitin": ["muunnokset"], "fy9-tasavirta#kaynnistys": ["muunnokset"]}}
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, fd]); p.goto(base + "FY9-valmentaja.html")
            fc = p.locator("#coach-one .coach-focus"); det = fc.locator("details")
            expect(f"{lang} {w}px: three skills, the first open, the heading names them", det.count() == 3 and det.nth(0).get_attribute("open") is not None and det.nth(1).get_attribute("open") is None and fc.locator("h2").inner_text() == T["focus_h3"], fc.inner_text()[:300])
            whys = fc.locator(".coach-focus-why").all_inner_texts()
            pat = lambda k: re.sub(r"\\\{(n|m|task|step)\\\}", ".+", re.escape(T[k]))
            expect(f"{lang} {w}px: each reason is one of the fixed sentences, no unfilled field", all(any(re.fullmatch(pat(k), x) for k in ("focus_same", "focus_same2", "focus_step", "focus_wrong", "focus_low", "focus_help")) and "{" not in x for x in whys)
                   and any(re.fullmatch(pat("focus_same"), x) or re.fullmatch(pat("focus_same2"), x) for x in whys) and any(re.fullmatch(pat("focus_step"), x) for x in whys), whys)
            names = fc.locator(".coach-focus-tasks a").all_text_contents()
            expect(f"{lang} {w}px: no task name in the list starts with the starting level's prefix, and each starts with a capital", names and all(not re.match(r"^(Lähtötaso|Starting (level|point))\s*\d", x) and x[0] == x[0].upper() for x in names), names)
            hrefs = [det.nth(i).locator(".coach-focus-tasks a").first.get_attribute("href") for i in range(3)]
            go = fc.locator("a.coach-go")
            expect(f"{lang} {w}px: one main button '{T['one_start']}', in the first skill, to its first task", go.count() == 1 and go.inner_text() == T["one_start"] and det.nth(0).locator("a.coach-go").count() == 1 and go.get_attribute("href") == hrefs[0], hrefs)
            expect(f"{lang} {w}px: the list is named for a screen reader by its own heading and each row's summary by the skill and its reason",
                   p.locator("#coach-one").get_attribute("aria-labelledby") == "coach-focus-h" and not p.locator("#coach-one-h").is_visible() and whys[1].rstrip(".") in det.nth(1).locator("summary").aria_snapshot(), det.nth(1).locator("summary").aria_snapshot())
            det.nth(1).locator("summary").focus(); p.keyboard.press("Enter")
            opened = det.nth(1).get_attribute("open") is not None
            p.keyboard.press("Space")
            expect(f"{lang} {w}px: a row opens with Enter and closes with Space, and Tab goes on to the next control", opened and det.nth(1).get_attribute("open") is None and (p.keyboard.press("Tab") or p.evaluate("() => document.activeElement.closest('#coach-one') !== null")), opened)
            det.nth(1).locator("summary").click()
            sizes = p.evaluate("() => [...document.querySelectorAll('#coach-one a, #coach-one summary, .coach-more a')].filter((e) => e.checkVisibility() && !e.closest('p') && e.getBoundingClientRect().height < 40).map((e) => e.textContent.slice(0, 30))")
            expect(f"{lang} {w}px: the list's controls are 40 px or more and nothing overflows", not sizes and p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth") <= 1, sizes)
            deco = p.evaluate("() => [...document.querySelectorAll('.coach-one.is-focus~.coach-more>li>a')].map((a) => [getComputedStyle(a).textDecorationLine, getComputedStyle(a).color !== getComputedStyle(document.body).color])")
            expect(f"{lang} {w}px: the free practice and mix links look like links (underline and link colour)", deco and all(d == "underline" and c for d, c in deco), deco)
            expect(f"{lang} {w}px: a clear gap between the main button and the line below", p.evaluate("() => { const g = document.querySelector('#coach-one a.coach-go'), li = g.closest('.coach-focus-rows>li'); return li.getBoundingClientRect().bottom - g.getBoundingClientRect().bottom; }") >= 16)
            again = lambda h: wr(["fy9-energia#pelletti"], mistake=1, first=0, hour=h)
            for k, log_ in ((2, wr(["fy9-energia#pelletti"], mistake=1) + again("11:00")), (3, wr(["fy9-energia#pelletti"], mistake=1) + again("11:00") + again("12:00"))):
                p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": log_}]); p.goto(base + "FY9-valmentaja.html")
                got = p.locator("#coach-one .coach-focus-why").all_inner_texts()
                want = T["focus_same2"] if k == 2 else T["focus_same"].replace("{n}", str(k))
                expect(f"{lang} {w}px: the repeated-mistake sentence for {k} times", any(re.fullmatch(re.escape(want).replace(re.escape("{task}"), ".+"), x) for x in got), got)
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, fd]); p.goto(base + "FY9-valmentaja.html")
            det.nth(1).locator("summary").click()
            p.locator(".coach-more #coach-mini summary").click()
            expect(f"{lang} {w}px: the mock exams still open from the row of links", p.locator("#coach-mini .coach-mini-item").first.is_visible() and p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth") <= 1)
            if lang == "fi" or w == 360: p.screenshot(path=f"/tmp/focus-{lang}-{w}.png", full_page=True)
            p.goto(base + "FY9.html")
            expect(f"{lang} {w}px: the course page's main button goes to the first task of the list", p.locator("#fy9-main").get_attribute("href") == hrefs[0], (p.locator("#fy9-main").get_attribute("href"), hrefs[0]))
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": wr(["fy9-voimat#lt-4", "fy9-voimat#lt-6"])}]); p.goto(base + "FY9-valmentaja.html")
            expect(f"{lang} {w}px: one skill: its own heading, and the coach's one recommendation stays as a row", fc.locator("h2").inner_text() == T["focus_h1"] and det.count() == 1 and fc.locator(".coach-focus-next a").count() == 1 and p.locator("#coach-one a.coach-go").count() == 1, fc.inner_text())
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": wr(["fy9-voimat#lt-4", "fy9-voimat#lt-6", "fy9-liike#lt-1", "fy9-liike#lt-2"])}]); p.reload()
            expect(f"{lang} {w}px: two skills: its own heading", fc.locator("h2").inner_text() == T["focus_h2"] and det.count() == 2, fc.inner_text())
            p.evaluate("([k, t]) => localStorage.setItem(k, JSON.stringify({v: 1, goal: 'MC', courses: []}))", ["ruukkilabra:fy9-tavoite", None]); p.reload()
            expect(f"{lang} {w}px: the goal line says what the goal does and leads to the settings", T["focus_goal_MC"] in fc.locator(".coach-focus-goal").inner_text() and fc.locator(".coach-focus-goal a").get_attribute("href") == "#asetukset")
            p.evaluate("() => localStorage.removeItem('ruukkilabra:fy9-tavoite')")
            p.evaluate("(k) => localStorage.removeItem(k)", KEY); p.reload()
            expect(f"{lang} {w}px: no data: the diagnostic card with the heading and one line", p.locator("#coach-one h2.coach-focus-h").inner_text() == T["focus_h3"] and p.locator("#coach-one .coach-focus-goal").inner_text() == T["focus_empty"] and p.locator("#coach-one a.coach-go").count() == 1)
            p.evaluate("([k, d]) => localStorage.setItem(k, JSON.stringify(d))", [KEY, {"v": 1, "log": log}])
            # PR 4b: the settings on the page
            SK = "ruukkilabra:fy9-tavoite"
            p.evaluate("(k) => localStorage.removeItem(k)", SK); p.goto(base + "FY9-valmentaja.html#asetukset")
            expect(f"{lang} {w}px: the settings are a view of their own (four goals, eight courses), with no data too", p.locator("#coach-set").is_visible() and p.locator("#coach-set input[type=radio]").count() == 4 and p.locator("#coach-set input[type=checkbox]").count() == 8)
            sm = p.evaluate("() => [...document.querySelectorAll('#coach-set label')].filter((e) => e.getBoundingClientRect().height < 40).length")
            expect(f"{lang} {w}px: every setting is 40 px or higher and nothing overflows", sm == 0 and p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth") <= 1, sm)
            p.locator("#coach-set label", has_text=T["goal_MC"]).click()
            p.locator("#coach-set label", has_text="FY4").click(); p.locator("#coach-set label", has_text="FY1").click()
            expect(f"{lang} {w}px: a goal and courses are saved at once, only to this device's one key", json.loads(p.evaluate("(k) => localStorage.getItem(k)", SK)) == {"v": 1, "goal": "MC", "courses": [1, 4]})
            p.reload()
            expect(f"{lang} {w}px: they come back after a reload", p.locator("#coach-set input[type=radio]:checked").get_attribute("value") == "MC" and p.locator("#coach-set input[type=checkbox]:checked").count() == 2)
            expect(f"{lang} {w}px: no grade, no percentage and no prediction in the settings", "%" not in p.locator("#coach-set").inner_text() and not re.search(r"arvosana|grade|prediction|ennuste", p.locator("#coach-set").inner_text(), re.I))
            hidden = [u["id"] for u in idx["units"] if u.get("course") and u["course"] not in (1, 4)]
            p.goto(base + "FY9-valmentaja.html"); views(p, "know")
            shown = p.locator(".coach-table").first.inner_text()
            expect(f"{lang} {w}px: the table has the units of the courses ticked and the exam units, and no unit of another course", hidden and all(next(u for u in idx["units"] if u["id"] == h)["title"] not in shown for h in hidden) and any(u["title"] in shown for u in idx["units"] if u.get("course") in (1, 4)), shown[:200])
            p.evaluate("(k) => localStorage.removeItem(k)", SK)
            # the row on the course page
            p.goto(base + "FY9.html")
            row_el = p.locator("#fy9-coach-row")
            expect(f"{lang} {w}px: the course page shows the row with the number of tasks and minutes, and a button to the coach", row_el.is_visible() and re.search(r"\d", row_el.inner_text()) and row_el.locator("a").get_attribute("href") == "FY9-valmentaja.html#lukusuunnitelma", row_el.inner_text())
            tile = p.locator(".fy9-links a[href='FY9-valmentaja.html']")
            expect(f"{lang} {w}px: the link to the coach is on the course page, once (68.1)", tile.count() == 1 and tile.inner_text().strip() == json.loads((ROOT / "lang" / f"{lang}.json").read_text())["coach"]["title"], tile.count())
            over = p.evaluate("() => document.scrollingElement.scrollWidth - document.scrollingElement.clientWidth")
            expect(f"{lang} {w}px: the course page does not overflow", over <= 1, over)
            if lang == "fi" and w == 360: p.screenshot(path="/tmp/fy9-360-after.png", full_page=False)
            if lang == "fi" and w == 1280: p.screenshot(path="/tmp/fy9-1280-after.png", full_page=False)
            # Tyhjennä
            if w == 360:
                p.goto(base + "FY9-valmentaja.html#asetukset"); p.on("dialog", lambda dlg: dlg.dismiss())
                p.locator(".coach-clear").click()
                expect(f"{lang}: Tyhjennä asks first: cancelling keeps the data", p.evaluate("(k) => localStorage.getItem(k) !== null", KEY))
                p.remove_listener("dialog", p.listeners("dialog")[0]) if hasattr(p, "listeners") else None
                p2 = c.new_page(); p2.on("dialog", lambda dlg: dlg.accept()); p2.goto(base + "FY9-valmentaja.html#asetukset")
                other = "ruukkilabra:vastaukset:fy9-voimat"
                p2.evaluate("(k) => localStorage.setItem(k, '{\"a\":1}')", other)
                p2.evaluate("(k) => localStorage.setItem(k, '{\"v\":1,\"goal\":\"LE\",\"courses\":[2]}')", "ruukkilabra:fy9-tavoite")
                with p2.expect_navigation(): p2.locator(".coach-clear").click()
                expect(f"{lang}: confirming removes the coach's key and nothing else; the diagnostic is offered again",
                       p2.evaluate("(k) => localStorage.getItem(k)", KEY) is None and p2.evaluate("(k) => localStorage.getItem(k)", "ruukkilabra:fy9-tavoite") is None and p2.evaluate("(k) => localStorage.getItem(k)", other) is not None and p2.locator("#coach-one a.coach-go").count() == 1)
                p2.close()
            c.close()
    # blocked storage
    c = b.new_context(); c.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
    p = c.new_page(); errs = []; p.on("pageerror", lambda e: errs.append(str(e))); p.goto(BASE + "FY9-valmentaja.html")
    expect("blocked storage: the page works, says the data cannot be saved and offers the diagnostic", p.locator("#coach-data .notice").count() == 1 and p.locator("#coach-one a.coach-go").count() == 1 and not errs, errs)
    p.goto(BASE + "FY9.html")
    expect("blocked storage: the course page has no row and no error", not p.locator("#fy9-coach-row").is_visible())
    c.close()
    # a damaged log: the page works and Tyhjennä repairs
    c = b.new_context(); p = c.new_page(); p.goto(BASE + "FY9-valmentaja.html")
    p.evaluate("(k) => localStorage.setItem(k, '{not json')", KEY); p.reload()
    expect("a damaged log: the diagnostic is offered and Tyhjennä is there to repair it", p.locator("#coach-one a.coach-go").count() == 1 and p.locator(".coach-clear").count() == 1)
    expect("a damaged log is never rewritten by the page", p.evaluate("(k) => localStorage.getItem(k)", KEY) == "{not json")
    c.close()
    b.close()
print("FAILED" if fails else "all ok")
sys.exit(1 if fails else 0)
