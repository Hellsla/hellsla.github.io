"""Tests of the FY9 task bank (scripts/pankki.py and its place in scripts/valmentaja.py, work queue 69.1). Usage: python scripts/test_pankki.py
No network, no browser. The project is not touched: the bank is written into a temporary folder that pankki.ROOT points at.
Part 1 the task rules, part 2 the translation rules, part 3 the fingerprint and the gate, part 4 the picture share, part 5 the index
(tier, src, the bank's rows, only a reviewed bank in the build) and the report."""
import copy, json, pathlib, shutil, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import i18n, pankki as P, practice, valmentaja as V
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:500]}"))
    if not cond: failures.append(name)


REAL_ROOT = P.ROOT
T = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-pankki-"))
P.ROOT = T
COMPS = set(practice.framework()["competencies"])
UNIT = "fy9-liike"
FY9 = set(V.fy9_units())
LESSON = "fy3-4"


def task(n, **kw):
    t = {"id": f"p-{n}", "tier": 1, "kind": "numeric", "comp": ["math"], "min": 2, "review": [LESSON], "nimi": f"Nopeus {n}",
         "kysymys": "Auto kulkee $100\\,\\text{m}$ ajassa $10\\,\\text{s}$. Laske nopeus.", "answer": 10.0, "unit": "m/s", "tolerance": 0.02,
         "ratkaisu": ["Annettu: $s$ ja $t$.", "$v = s/t = 10\\,\\text{m/s}$."]}
    t.update(kw)
    return t


def choice(n, **kw):
    return task(n, kind="choice", comp=["concept"], answer=None, unit=None, tolerance=None,
                choices=[{"text": "a", "correct": True, "feedback": "oikein"}, {"text": "b", "feedback": "ei"}, {"text": "c", "feedback": "ei"}], **kw)


def clean(t):
    return {k: v for k, v in t.items() if v is not None}


def write(lang, tasks, unit=UNIT):
    f = P.texts_file(unit, lang); f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"v": 1, "tehtavat": [clean(t) for t in tasks]}, ensure_ascii=False, indent=1), encoding="utf-8")


def probs(unit=UNIT): return P.problems(unit, COMPS, FY9)


GOOD = [task(1, figure="fy3-4/paine-kuva"), choice(2), task(3, tier=2, min=4), choice(4)]
for l in P.LANGS: write(l, GOOD)

# ---- part 1: the task rules ---------------------------------------------------------------------------------------------------------
expect("a good bank has no problem", probs() == [], probs())
expect("a bank of a unit that is not in FY9 is refused", any("not a FY9 unit" in e for e in P.problems("fy3-4", COMPS, FY9)))


def bad(name, edit, needle):
    ts = copy.deepcopy(GOOD); edit(ts)
    write("fi", ts)
    e = probs()
    expect(name, any(needle in x for x in e), e)
    write("fi", GOOD)


bad("an id that is not p-<number>", lambda ts: ts[0].update(id="x-1"), "id is p-<number>")
bad("a duplicate id", lambda ts: ts[1].update(id="p-1"), "duplicate id p-1")
bad("a tier outside 1-2", lambda ts: ts[0].update(tier=3), "tier is one of")
bad("a tier 1 task over two minutes", lambda ts: ts[0].update(min=3), "min is an integer 1-2 for tier 1")
bad("a kind that is not choice or numeric", lambda ts: ts[0].update(kind="explain"), "kind is one of")
bad("an unknown competency", lambda ts: ts[0].update(comp=["physics"]), "comp is a list")
bad("a review chapter that does not exist", lambda ts: ts[0].update(review=["fy99-1"]), "review is a list of lesson ids")
bad("no question", lambda ts: ts[0].update(kysymys=" "), "kysymys is required")
bad("a one-step solution", lambda ts: ts[0].update(ratkaisu=["v = 10"]), "ratkaisu is a list of at least two")
bad("an unknown field", lambda ts: ts[0].update(colour="red"), "unknown field")
bad("a figure that is not an id", lambda ts: ts[0].update(figure="<svg></svg>"), "figure is a figcat id")
bad("a numeric task without a tolerance", lambda ts: ts[0].update(tolerance=0), "tolerance is a number above 0")
bad("a numeric task without a unit", lambda ts: ts[0].update(unit=""), "unit is required")
bad("a choice with two correct options", lambda ts: ts[1]["choices"][1].update(correct=True), "exactly one choice is correct")
bad("a choice with two options", lambda ts: ts[1].update(choices=ts[1]["choices"][:2]), "3-5 options")
bad("a choice with an answer", lambda ts: ts[1].update(answer=1), "belongs to a numeric task")

# ---- part 2: the translations --------------------------------------------------------------------------------------------------------
en = copy.deepcopy(GOOD); en[0]["nimi"] = "Speed"
write("en", en)
expect("a translation may change the texts", probs() == [], probs())


def bad_tr(name, edit, needle):
    ts = copy.deepcopy(GOOD); edit(ts)
    write("en", ts)
    e = probs()
    expect(name, any(needle in x for x in e), e)
    write("en", GOOD)


bad_tr("a translation with another answer", lambda ts: ts[0].update(answer=11.0), "answer differs")
bad_tr("a translation with another tier", lambda ts: ts[2].update(tier=1, min=2), "tier differs")
bad_tr("a translation with another figure", lambda ts: ts[0].pop("figure"), "figure differs")
bad_tr("a translation without a task", lambda ts: ts.pop(), "differ from the Finnish file")
bad_tr("a translation with another correct option", lambda ts: (ts[1]["choices"][0].pop("correct"), ts[1]["choices"][1].update(correct=True)), "correct option differs")
bad_tr("a translation with another number of solution steps", lambda ts: ts[0]["ratkaisu"].append("x"), "number of mistakes or solution steps")

# ---- part 3: the fingerprint and the gate ---------------------------------------------------------------------------------------------
h0 = P.content_hash(UNIT)
expect("the fingerprint is stable", P.content_hash(UNIT) == h0)
write("fi", [task(1, figure="fy3-4/paine-kuva"), choice(2), task(3, tier=2, min=4), choice(4, tier=2, min=3)])
expect("a change to the Finnish file changes it", P.content_hash(UNIT) != h0)
write("fi", GOOD)
write("en", [task(1, figure="fy3-4/paine-kuva"), choice(2), task(3, tier=2, min=4), choice(4, nimi="x")])
expect("a change to a translation changes it", P.content_hash(UNIT) != h0)
write("en", GOOD)
expect("the fingerprint is back when the files are", P.content_hash(UNIT) == h0)
s = P.status(UNIT)
expect("a bank with no report is a draft", s["state"] == "draft" and set(s["reports"].values()) == {"missing"}, s)
rv = P.review_dir(UNIT) / "review"; rv.mkdir(parents=True)
for n in ("science", "pedagogy", "visual"): (rv / f"{n}.md").write_text(f"VERDICT: PASS\nCONTENT-HASH: {h0}\n", encoding="utf-8")
expect("three PASS for the fingerprint make it reviewed", P.status(UNIT)["state"] == "reviewed", P.status(UNIT))
write("fi", [task(1, figure="fy3-4/paine-kuva"), choice(2), task(3, tier=2, min=4), choice(4, nimi="uusi")])
expect("a change after the reviews makes every report stale", P.status(UNIT)["state"] == "draft" and set(P.status(UNIT)["reports"].values()) == {"stale"}, P.status(UNIT))
write("fi", GOOD)
(P.texts_file(UNIT, "fi-easy")).unlink()
expect("a bank without a language file is never reviewed", P.status(UNIT)["state"] == "draft")
write("fi-easy", GOOD)
expect("the reports are well formed", P.report_problems() == [], P.report_problems())

# ---- part 4: the picture share --------------------------------------------------------------------------------------------------------
rows = lambda *fig: [{"unit": "u", "new": 1, "fig": f} for f in fig]
expect("no new task is no share to check", P.share_problems([]) == [])
expect("a task without the new mark is not counted", P.share_problems([{"unit": "u"}]) == [])
expect("one picture in four is enough", P.share_problems(rows(1, 0, 0, 0)) == [])
expect("one picture in five is not", any("20%" in e for e in P.share_problems(rows(1, 0, 0, 0, 0))), P.share_problems(rows(1, 0, 0, 0, 0)))
mixed = rows(1, 1, 1, 1, 1, 1, 1, 1) + [{"unit": "v", "new": 1, "fig": 0}] * 3
e = P.share_problems(mixed)
expect("a unit under the share fails although the whole set holds it", e and all("v:" in x for x in e) and len(e) == 1, e)

# ---- part 5: the index and the report -------------------------------------------------------------------------------------------------
for n in ("science", "pedagogy", "visual"): (rv / f"{n}.md").unlink()
items = V.side().get("items", {})
real = V.tasks_of(UNIT, "fi", items)
expect("every existing task has a tier and the source hand", all(t["tier"] in (1, 2, 3) and t["src"] == "hand" for t in real))
expect("the default tier: choice 1, number 2, long 3", all(t["tier"] == {"choice": 1, "numeric": 2, "interpret": 2, "explain": 2, "long": 3}[t["kind"]] for t in real if t["id"] not in items))
expect("a task with no bank is as before: no bank task, no new mark", not any(t.get("new") for t in real))
expect("a draft bank is not in the index", not any(t.get("new") for t in V.tasks_of(UNIT, "fi", items)))
d = [t for t in V.tasks_of(UNIT, "fi", items, True) if t.get("new")]
expect("a draft bank is read by check and report", len(d) == 4 and [t["id"] for t in d] == [f"{UNIT}#p-{i}" for i in (1, 2, 3, 4)], d)
expect("a bank row has the index fields", all(set(t) >= set(("id", "unit", "kind", "stage", "check", "comp", "min", "tier", "src", "href", "part", "title", "review")) and t["check"] == "auto" for t in d))
expect("a bank row has a picture mark only when it has a figure", [bool(t.get("fig")) for t in d] == [True, False, False, False])
expect("the options of a choice are counted", d[1]["options"] == 3 and "options" not in d[0])
h = P.content_hash(UNIT)
for n in ("science", "pedagogy", "visual"): (rv / f"{n}.md").write_text(f"VERDICT: PASS\nCONTENT-HASH: {h}\n", encoding="utf-8")
pub = {u: set(["fi", "en", "fi-easy"]) for u in FY9}
P.PAGES = False
fi = V.build("fi", pub)
expect("a reviewed bank is not in the index while its page is not built (PAGES False): no link to a missing page", not any(t.get("new") for t in fi["tasks"]))
P.PAGES = True
fi = V.build("fi", pub)
b = [t for t in fi["tasks"] if t.get("new")]
expect("a reviewed bank is in the index", len(b) == 4 and {t["unit"] for t in b} == {UNIT}, b)
expect("the index of a translation has the same bank ids", [t["id"] for t in V.build("en", pub)["tasks"] if t.get("new")] == [t["id"] for t in b])
expect("an item override changes a bank task's tier", [t["tier"] for t in V.tasks_of(UNIT, "fi", {f"{UNIT}#p-2": {"tier": 2}}, True) if t.get("new")][1] == 2)
expect("the index stays small", len(V.dumps(fi).encode()) < 400_000)
rep = V.report()
expect("the report has the tier table and the picture share", "tier 1 / 2 / 3 per unit" in rep and "new tasks with a picture" in rep and "1/4 (25%)" in rep, rep[-600:])
shutil.rmtree(T, ignore_errors=True)
P.ROOT = REAL_ROOT

# ---- the real project ---------------------------------------------------------------------------------------------------------------------
expect("the real project's check passes", V.check() == [], V.check())
src = (HERE / "pankki.py").read_text()
expect("the bank code never touches the network", "urllib" not in src and "requests" not in src and "socket" not in src)

# ---- part 6: the pages <unit>-pankki.html (work queue 69.7) ----------------------------------------------------------------------------
expect("the pages are on: the coach's index takes a reviewed bank", P.PAGES is True)
import re
SITE = REAL_ROOT / ("site" if (REAL_ROOT / "site" / "fy9-voimat.html").is_file() else "preview")
if (SITE / "fy9-voimat.html").is_file():
    for lang in V.languages():
        base = SITE if lang == i18n.SOURCE else SITE / lang
        pub = [t for t in V.build(lang)["tasks"] if t.get("new")]
        want = {u for u in P.units_with_bank() if P.status(u)["state"] == "reviewed" and u in {x["id"] for x in V.build(lang)["units"]}}
        have = {f.name[:-len("-pankki.html")] for f in base.glob("fy9-*-pankki.html")}
        expect(f"{lang}: a page for every reviewed bank of a published unit and for no other", have == want, (sorted(have), sorted(want)))
        dead = []
        for t in pub:                      # no dead link: the href of every bank task lands on its card, and the card's key is the index's key
            page, _, frag = t["href"].partition("#")
            f = base / page
            if not f.is_file() or f'id="{frag}"' not in f.read_text(encoding="utf-8"): dead.append(t["href"])
        expect(f"{lang}: every bank task of the index has its page and anchor", not dead and len(pub) == sum(len(P.load(u, lang)["tehtavat"]) for u in want), dead[:5])
        for u in sorted(want):
            html = (base / f"{u}-pankki.html").read_text(encoding="utf-8")
            n = len(P.load(u, lang)["tehtavat"])
            expect(f"{lang}/{u}: the page holds the bank's {n} cards, each with its own anchor", len(re.findall(r'<div class="activity act-(?:choice|numeric) task-card', html)) == n)
            expect(f"{lang}/{u}: no draft notice, the coach script and the unit's own link", 'class="notice"' not in html and "valmentaja.js" in html and f'href="{u}.html"' in html)
else:
    print("skip  the built pages are not there (python scripts/build.py first)")

# ---- part 6: the material marks of the side file (work queue 73.2, scripts/aineisto.py) ---------------------------------------------
import aineisto as A
bk = {"fy9-liike#p-1": task(1, figure="fy3-4/x"), "fy9-liike#p-2": task(2), "fy9-liike#p-3": task(3)}
ex = [("fy3-4/level1", {"id": "fy3-4-L1-01"})]
pr = lambda side, b=bk, e=ex: A.problems(side, b, e)
expect("aineisto: the grandfathered and the marked tasks pass", pr({"_vanhat": ["fy9-liike#p-2"], "fy9-liike#p-1": ["figure"], "fy9-liike#p-3": []}) == [])
expect("aineisto: a new task with no mark fails", any("p-3" in m and "needs its mark" in m for m in pr({"_vanhat": ["fy9-liike#p-2"], "fy9-liike#p-1": ["graph"]})))
expect("aineisto: a missing file fails while a bank exists, not without one", pr(None) != [] and A.problems(None, {}, ex) == [])
expect("aineisto: an unknown type, a duplicate and a non-list fail", len(pr({"_vanhat": list(bk), "fy9-liike#p-1": ["video"], "fy3-4-L1-01": ["table", "table"], "fy9-liike#p-2": "table"})) == 3)
expect("aineisto: a stale key and a stale _vanhat entry fail", len(pr({"_vanhat": list(bk) + ["fy9-liike#p-9"], "fy3-9-L1-01": ["table"]})) == 2)
expect("aineisto: a task with a figure must mark figure or graph", any("figure" in m for m in pr({"_vanhat": list(bk), "fy9-liike#p-1": ["table"]})))
expect("aineisto: an exercise's mark is accepted", pr({"_vanhat": list(bk), "fy3-4-L1-01": ["table", "text"]}) == [])
expect("aineisto: `material` inside exercises.json or a bank task fails", len(pr({"_vanhat": list(bk)}, e=[("w", {"id": "e", "material": ["table"]})])) == 1 and len(pr({"_vanhat": list(bk)}, b={**bk, "fy9-liike#p-2": task(2, material=["table"])})) == 1)
expect("aineisto: the real repository passes", A.check(REAL_ROOT) == [], A.check(REAL_ROOT)[:3])
expect("aineisto: luvut reads the file as the marks of its exercises", __import__("luvut").materials_of({"id": "e1"}, {"e1": ["text", "figure"]}) == {"text", "graph"})

print("\n" + ("FAILED: " + ", ".join(failures) if failures else "all passed"))
sys.exit(1 if failures else 0)
