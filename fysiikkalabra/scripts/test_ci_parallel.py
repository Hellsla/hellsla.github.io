"""Tests of scripts/ci_parallel.py: the plan, the shards, a unit's verdict and the gate. No browser.

  python scripts/test_ci_parallel.py

The gate is what the required check `qa` rests on, so these tests show that it fails when a page was not tested, was
tested twice, failed, when a job's report is missing or when the jobs disagree on the pages, and that the lists of a
full run are the ones test_sims.py, check_layout.py and the old inquiry loop of the workflow walk.

The checkout is read through a view without preview/ (work queue 103.4): a preview/ left over from an older build would
otherwise be taken as the built pages of a simulation run (ci_parallel.universe prefers it)."""
import json, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ci_parallel as cp
REAL_ROOT = cp.ROOT
_view = tempfile.TemporaryDirectory()
ROOT = pathlib.Path(_view.name)                  # the checkout without preview/; scripts/ copied, so a subprocess's ROOT is this folder too
for entry in REAL_ROOT.iterdir():
    if entry.name not in ("preview", "scripts"): (ROOT / entry.name).symlink_to(entry)
shutil.copytree(HERE, ROOT / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
_universe = cp.universe
cp.universe = lambda kind, root=ROOT: _universe(kind, root)

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


# the plan
full, few, many, none = cp.plan("full"), cp.plan("fy3-4 fy1-1"), cp.plan(" ".join(f"p-{i}" for i in range(60))), cp.plan("")
check("a full run has every width in LAYOUT_SHARDS jobs, shards 0/n … n-1/n", [(j["widths"], j["shard"]) for j in full["layout"]] == [(w, f"{i}/{cp.LAYOUT_SHARDS}") for w in cp.WIDTHS.split() for i in range(cp.LAYOUT_SHARDS)])
check("a full run's inquiry shards are 0/n … n-1/n", full["inquiry"] == [f"{i}/{cp.INQUIRY_SHARDS}" for i in range(cp.INQUIRY_SHARDS)])
check("job names of a matrix are unique", len({j["name"] for j in full["layout"]}) == len(full["layout"]))
check("the widths are the eight of NOTES.md §8", cp.WIDTHS.split() == "360 390 640 768 1024 1280 1440 1920".split())
check("a full run's simulation shards are 0/n … n-1/n", full["sims"] == [f"{i}/{cp.SIMS_SHARDS}" for i in range(cp.SIMS_SHARDS)])
check("a few pages: one job per check, all eight widths in it", few == {"sims": ["0/1"], "layout": [{"name": "all widths", "widths": cp.WIDTHS, "shard": "0/1"}], "inquiry": ["0/1"], "simtext": ["0/1"]})
check("many pages: every width still planned", sorted(w for j in many["layout"] for w in j["widths"].split()) == sorted(cp.WIDTHS.split()) and len(many["sims"]) == 5 and many["inquiry"] == ["0/1"])   # sixty ids that are no lesson: no inquiry unit, one job (83.6)
# work queue 83.6: the inquiry jobs follow the number of units the run tests (4 per job, at most INQUIRY_SHARDS), and every unit is in exactly one of them
real = cp.universe("inquiry")
check("the checkout has inquiry units", len(real) > 100, str(len(real)))
smoke = " ".join(sorted(real)[::11][:10])   # ten lessons, as a shared pull request's sample
p10 = cp.plan(smoke)["inquiry"]
check("ten units: five inquiry jobs of at most INQUIRY_UNITS (2) units, one round of the two workers", p10 == [f"{i}/5" for i in range(5)] and max(len(cp.select(real, smoke, s)[1]) for s in p10) <= cp.INQUIRY_UNITS, str(p10))
check("a full run: INQUIRY_SHARDS jobs, none over 15 units", cp.INQUIRY_SHARDS >= 8 and full["inquiry"] == [f"{i}/{cp.INQUIRY_SHARDS}" for i in range(cp.INQUIRY_SHARDS)] and max(len(cp.select(real, "full", s)[1]) for s in full["inquiry"]) <= 15)
for k in (0, 1, 4, 5, 9, 12, 33, 200):
    ids = sorted(real)[:k] if k <= len(real) else sorted(real) + [f"x-{i}" for i in range(k - len(real))]
    cp_universe, cp.universe = cp.universe, (lambda kind, root=ROOT, _ids=ids: {i: [] for i in _ids} if kind == "inquiry" else cp_universe(kind, root))
    try: n = cp.inquiry_shards(" ".join(ids) if ids else "none-1"); sh = [f"{i}/{n}" for i in range(n)]; got = [u for s in sh for u in cp.select({i: [] for i in ids}, " ".join(ids) or "none-1", s)[1]]
    finally: cp.universe = cp_universe
    check(f"{k} inquiry units: {n} jobs, each unit in exactly one, none over {cp.INQUIRY_UNITS} unless capped", sorted(got) == sorted(ids) and 1 <= n <= cp.INQUIRY_SHARDS and (n == cp.INQUIRY_SHARDS or max(len(cp.select({i: [] for i in ids}, " ".join(ids) or "none-1", s)[1]) for s in sh) <= cp.INQUIRY_UNITS), str((n, len(got))))
check("workers: half the cores; the inquiry tests three on four cores, never a worker per core", [cp.default_workers(k, 4) for k in ("sims", "layout", "simtext", "inquiry")] == [2, 2, 2, 3] and [cp.default_workers("inquiry", c) for c in (1, 2, 3, 8)] == [1, 1, 2, 3])
check("no page: no browser job", none == {"sims": [], "layout": [], "inquiry": [], "simtext": []})
check("a full run's picture-text shards are 0/n … n-1/n", full["simtext"] == [f"{i}/{cp.SIMTEXT_SHARDS}" for i in range(cp.SIMTEXT_SHARDS)] and many["simtext"] == ["0/1"])
check("picture-text: the verdict lines are PASS|FAIL <page>", cp.verdict("simtext", ["preview/fy4-1"], None, 0, "PASS preview/fy4-1 23 labels\n")[0] and not cp.verdict("simtext", ["preview/fy4-1"], None, 1, "FAIL preview/fy4-1\n")[0])

# work queue 83 (B 437): the shards are balanced by the measured seconds (ci_shard.py, scripts/ci_durations.json) and stay a partition
import ci_shard
us = [f"u{i:02d}" for i in range(40)]
rr = lambda n, i: us[i::n]
check("no durations: a part is every n-th unit of the sorted list, as before", all(ci_shard.pick("x", us, f"{i}/{n}", {}) == rr(n, i) for n in (1, 2, 3, 7) for i in range(n)))
known = {"x": {u: (50 if k < 3 else 1 + k % 5) for k, u in enumerate(us)}}   # three units weigh 50, the rest 1-5
for n in (1, 2, 3, 5, 8, 40, 60):
    parts = [ci_shard.pick("x", us, f"{i}/{n}", known) for i in range(n)]
    check(f"durations, {n} parts: every unit exactly once", sorted(u for p in parts for u in p) == us and sum(map(len, parts)) == len(us))
w = ci_shard.weights("x", us, known)
load = lambda n: [sum(w[u] for u in ci_shard.pick("x", us, f"{i}/{n}", known)) for i in range(n)]
rrload = lambda n: [sum(w[u] for u in rr(n, i)) for i in range(n)]
check("durations: the heaviest part is no heavier than the round robin's, and within one unit of the mean when the units allow", max(load(4)) <= max(rrload(4)) and max(load(3)) <= sum(w.values()) / 3 + max(w.values()), f"{load(3)} {rrload(3)}")
check("a unit the file does not know weighs the median of the known ones, and nothing known weighs 1", ci_shard.weights("x", ["a", "u00", "u05"], {"x": {"u00": 10.0, "u05": 20.0}}) == {"a": 15.0, "u00": 10.0, "u05": 20.0} and ci_shard.weights("x", ["a"], {}) == {"a": 1.0})
check("the same input gives the same parts (deterministic, ties by id)", ci_shard.pick("x", us, "1/3", known) == ci_shard.pick("x", list(reversed(us)), "1/3", known))
check("a part is listed longest first", all(w[a] >= w[b] for p in [ci_shard.pick("x", us, "0/3", known)] for a, b in zip(p, p[1:])))
for bad in ("3/3", "-1/2", "1/0", "x", "1"):
    try: ci_shard.parse(bad); ok = False
    except SystemExit: ok = True
    check(f"--shard {bad} is refused", ok)
real_t = ci_shard.table()
check("scripts/ci_durations.json knows every inquiry unit of the checkout and gives them a partition in real shards", all(u in real_t.get("inquiry", {}) for u in real), "inquiry units missing from the file")
parts20 = [cp.select(real, "full", f"{i}/20", "inquiry")[1] for i in range(20)]
check("20 real inquiry shards cover every unit once", sorted(u for p in parts20 for u in p) == sorted(real))
# the scripts divided with --shard: every template file, test part and page unit of theirs is in exactly one part, for 1-6 parts, and the file knows them
import rutiini as RU
tpl = [f.relative_to(RU.RUTIINIT).as_posix() for f in RU.template_files()]
inq_parts = re.findall(r"^# ci-shard: (\w+)$", (HERE / "test_inquiry.py").read_text(), re.M)
tarkka_units = re.search(r'^UNITS = (\[.*\])$', (HERE / "test_tarkka.py").read_text(), re.M)
check("test_inquiry.py has the parts classic, main, predict and end", inq_parts == ["classic", "main", "predict", "end"], str(inq_parts))
suites = {"rutiini": tpl + ["_rest"], "inquiry-suite": ["defs"] + [x for x in inq_parts if x != "end"], "tarkka": json.loads(tarkka_units.group(1)) if tarkka_units else []}
check("test_tarkka.py lists its units", suites["tarkka"] == ["data", "fy8-8", "fy7-13"], str(suites["tarkka"]))
for kind, ids in suites.items():
    check(f"{kind}: ci_durations.json has seconds for every unit ({len(ids)})", all(u in ci_shard.table().get(kind, {}) for u in ids), str([u for u in ids if u not in ci_shard.table().get(kind, {})]))
    for n in range(1, 7):
        got = [u for i in range(n) for u in ci_shard.pick(kind, ids, f"{i}/{n}")]
        check(f"{kind}: {n} parts cover every unit exactly once", sorted(got) == sorted(ids), f"{len(got)} of {len(ids)}")
check("rutiini.py check --shard: every template file in exactly one of 2 parts", sorted(f.name for i in range(2) for f in RU.shard_files(RU.template_files(), f"{i}/2")) == sorted(f.name for f in RU.template_files()))
import ci_durations
rep = [{"kind": "sims", "shard": "0/2", "units": [{"id": "a", "seconds": 10.0}, {"id": "b", "seconds": 30.0}]}, {"kind": "sims", "shard": "1/2", "units": [{"id": "c", "seconds": 40.0}, {"id": "d", "seconds": 60.0}, {"id": "e", "seconds": 5.0, "alone": True}]}]
m = ci_durations.measure(rep)["sims"]
check("ci_durations: a slow runner's units are brought to an average runner's seconds, a unit run again alone is left out", set(m) == {"a", "b", "c", "d"} and abs(m["a"] / m["b"] - 1 / 3) < 0.01 and abs(m["c"] / m["d"] - 2 / 3) < 0.01 and m["a"] < m["c"] < m["d"] < m["b"], str(m))

# the shards: every unit exactly once, for any number of shards
units = {f"fy{c}-{i}": [] for c in range(1, 9) for i in range(1, 17)}
for n in (1, 2, 3, 4, 7):
    got = [u for i in range(n) for u in cp.select(units, "full", f"{i}/{n}")[1]]
    check(f"{n} shards cover every unit once", sorted(got) == sorted(units))
    sizes = [len(cp.select(units, "full", f"{i}/{n}")[1]) for i in range(n)]
    check(f"{n} shards are even", max(sizes) - min(sizes) <= 1, str(sizes))
check("a page list is the scripts' own filter: unknown ids are no units", cp.select(units, "fy1-1 fy9-99 fy3-2", "0/1")[0] == ["fy1-1", "fy3-2"])

# the universe of a full run is the scripts' own walk
src_s, src_l = (HERE / "test_sims.py").read_text(), (HERE / "check_layout.py").read_text()
walk = 'sorted(OUT.glob("*.html")) + [f for lang in i18n.languages()[1:] + ["ke"] + [f"{l}/ke" for l in i18n.languages()[1:]] for f in sorted((OUT / lang).glob("*.html"))]'
check("test_sims.py and check_layout.py still walk the pages as ci_parallel.py lists them", walk in src_s and walk in src_l)
check("test_sims.py still tests the pages with id=\"sim-root\" and prints PASS/FAIL <folder>/<page>",
      """if 'id="sim-root"' not in page_file.read_text(): continue""" in src_s and """print("PASS" if ok else "FAIL", f"{OUT.name}/{page_file.relative_to(OUT).with_suffix('').as_posix()}\"""" in src_s)
check("check_layout.py still tests the pages with a hyphen and prints OK/FAIL <folder>/<page> at <w> px",
      'if lid == "index" or "-" not in lid: continue' in src_l and """tag = f"{OUT.name}/{page_file.relative_to(OUT).with_suffix('').as_posix()} at {width} px\"""" in src_l)
check("test_sims.py still marks an assertion it did not judge with the words the second run looks for", cp.SLOW in src_s)
lay = cp.universe("layout")
site = [f for f in cp.page_files(ROOT / "site") if f.stem != "index" and "-" in f.stem]
check("layout: every lesson page of site/ in every language is in a unit", sum(len(v) for v in lay.values()) == len(site) and len(site) > 300, f"{sum(len(v) for v in lay.values())} of {len(site)}")
inq = cp.universe("inquiry")
want = sorted(f.parent.name for f in (ROOT / "content/fi").glob("*/*/inquiry.json") if f.parts[-3] != "units")
check("inquiry: every content/fi/<COURSE>/<id>/inquiry.json outside units/", sorted(inq) == want and len(want) > 100, f"{len(inq)} of {len(want)}")
sims = cp.universe("sims")
check("sims: units are the pages with a simulation", len(sims) > 80 and all(k.count("/") >= 1 for v in sims.values() for k in v))

# a unit's verdict
V = cp.verdict
check("sims: exit 0 and a line per page passes", V("sims", ["preview/fy1-1", "preview/en/fy1-1"], None, 0, "PASS preview/fy1-1 2 assertions\nPASS preview/en/fy1-1 x\n")[0])
check("sims: a failing exit status fails", not V("sims", ["preview/fy1-1"], None, 1, "FAIL preview/fy1-1 2 assertions\n     x\n")[0])
check("sims: a page without its line fails although the script exits 0", not V("sims", ["preview/fy1-1", "preview/en/fy1-1"], None, 0, "PASS preview/fy1-1 2 assertions\n")[0])
check("sims: fy1-1 is not answered by fy1-10's line", not V("sims", ["preview/fy1-1"], None, 0, "PASS preview/fy1-10 2 assertions\n")[0])
check("layout: a line per page at the width passes", V("layout", ["site/fy1-1", "site/en/fy1-1"], 360, 0, "OK   site/fy1-1 at 360 px\nOK   site/en/fy1-1 at 360 px\n")[0])
check("layout: a line at another width does not count", not V("layout", ["site/fy1-1"], 360, 0, "OK   site/fy1-1 at 390 px\n")[0])
check("layout: a finding fails", not V("layout", ["site/fy1-1"], 360, 1, "FAIL site/fy1-1 at 360 px\n  overflow   12 px  [open]  x\n")[0])
check("inquiry: the summary line with no failure passes", V("inquiry", [], None, 0, "\n97 passed, 0 failed\n")[0])
check("inquiry: no summary line fails", not V("inquiry", [], None, 0, "fy3-4: no inquiry.json\n")[0])
check("inquiry: a failure fails", not V("inquiry", [], None, 1, "FAIL x\n\n96 passed, 1 failed\n")[0])
check("inquiry: nothing checked fails", not V("inquiry", [], None, 0, "\n0 passed, 0 failed\n")[0])


# the gate
def unit(i, w=None, ok=True, alone=False): return {"id": i, "width": w, "rc": 0 if ok else 1, "ok": ok, "seconds": 1.0, "problems": [], "pages": 3, "slow": 0, "alone": alone, "hung": False}


def reports(pages="a-1 a-2 a-3"):
    uni = sorted(pages.split()); p = cp.plan(pages)
    out = {}
    for kind in ("sims", "simtext", "inquiry"):
        for k, sh in enumerate(p[kind]):
            out[f"{kind}-{k}"] = {"kind": kind, "shard": sh, "pages": pages, "widths": [], "universe": uni, "units": [unit(i) for i in uni[k::len(p[kind])]], "wall": 5}
    for k, j in enumerate(p["layout"]):
        ws = [int(w) for w in j["widths"].split()]; i0, n = (int(x) for x in j["shard"].split("/"))
        out[f"layout-{k}"] = {"kind": "layout", "shard": j["shard"], "pages": pages, "widths": ws, "universe": uni, "units": [unit(i, w) for w in ws for i in uni[i0::n]], "wall": 5}
    return out


def gate(reps, pages="a-1 a-2 a-3"):
    with tempfile.TemporaryDirectory() as d:
        for name, r in reps.items(): (pathlib.Path(d) / name).mkdir(); (pathlib.Path(d) / name / f"{name}.json").write_text(json.dumps(r))
        r = subprocess.run([sys.executable, ROOT / "scripts" / "ci_parallel.py", "gate", d, "--pages", pages], capture_output=True, text=True, env={k: v for k, v in __import__("os").environ.items() if k != "GITHUB_STEP_SUMMARY"})
        return r.returncode, r.stdout + r.stderr


rc, text = gate(reports()); check("gate: complete reports pass", rc == 0, text[-300:])
check("gate: the summary counts 3 units and 9 page checks per check and width", re.search(r"\| layout 360 px \| 1 \| 3 \| 9 \| 0 \|", text) is not None, text[:400])
r = reports(); r["sims-0"]["units"].pop(); rc, text = gate(r); check("gate: a page no job tested fails", rc == 1 and "not tested: a-3" in text, text[-300:])
r = reports(); r["sims-0"]["units"].append(unit("a-1")); rc, text = gate(r); check("gate: a page tested twice fails", rc == 1 and "twice: a-1" in text)
r = reports(); r["layout-0"]["units"] = [u for u in r["layout-0"]["units"] if not (u["id"] == "a-2" and u["width"] == 1024)]; rc, text = gate(r)
check("gate: a page missing at one width fails, and names the width", rc == 1 and "layout 1024 px" in text and "not tested: a-2" in text)
r = reports(); r["inquiry-0"]["units"][1]["ok"] = False; rc, text = gate(r); check("gate: a failed unit fails", rc == 1 and "inquiry: failed: a-2" in text)
r = reports(); r["sims-0"]["units"].append(unit("a-2", ok=False, alone=True)); rc, text = gate(r); check("gate: a unit that failed when run again alone fails", rc == 1 and "sims: failed: a-2" in text)
r = reports(); del r["inquiry-0"]; rc, text = gate(r); check("gate: a missing report fails", rc == 1 and "inquiry: reports of shards []" in text)
r = reports(); del r["layout-0"]; rc, text = gate(r); check("gate: a missing layout report fails at every width", rc == 1 and text.count("reports of shards []") == 8)
r = reports(); r["sims-0"]["units"][0].update(ok=False, rc=124, hung=True); rc, text = gate(r); check("gate: a unit that hung and was not run again fails", rc == 1 and "sims: failed: a-1" in text, text[-300:])
r = reports(); r["sims-0"]["units"][0].update(ok=False, rc=124, hung=True); r["sims-0"]["units"].append(unit("a-1", alone=True)); rc, text = gate(r)
check("gate: a unit that hung and passed when run again passes, and the summary names it", rc == 0 and "note: sims: no verdict at first (hung), run again alone: a-1" in text, text[-300:])
r = reports(); r["sims-0"]["units"][0].update(ok=False, rc=124, hung=True); r["sims-0"]["units"].append(dict(unit("a-1", ok=False, alone=True), hung=True)); rc, text = gate(r)
check("gate: a unit that hung twice fails", rc == 1 and "sims: failed: a-1" in text)
r = reports(); r["sims-0"]["units"][0].update(ok=False, rc=124, hung=True); r["sims-0"]["units"].append(unit("a-1", ok=False, alone=True)); rc, text = gate(r)
check("gate: a unit that hung and failed when run again fails", rc == 1 and "sims: failed: a-1" in text)
rc, text = gate({}); check("gate: no report at all fails", rc == 1)
rc, text = gate({}, pages=""); check("gate: no page changed and no report passes", rc == 0 and "nothing to test" in text, text[-200:])
rc, text = gate(reports(), pages=""); check("gate: a report although nothing was planned fails", rc == 1)
rc, text = gate(reports(), pages="a-1 a-2 a-3 a-4"); check("gate: reports of another page list fail", rc == 1 and "another page list" in text)
big = " ".join(f"p-{i:02}" for i in range(60))
rc, text = gate(reports(big), big); check("gate: five simulation shards, two inquiry shards and a layout job per width pass", rc == 0, text[-300:])
r = reports(big); del r["sims-1"]; rc, text = gate(r, big); check("gate: a missing shard fails", rc == 1 and "sims: reports of shards ['0/5', '2/5', '3/5', '4/5']" in text, text[-300:])
r = reports(big); r["sims-1"]["universe"] = r["sims-1"]["universe"][:-1]; rc, text = gate(r, big); check("gate: jobs that list different pages fail", rc == 1 and "different pages" in text)
r = reports("full"); rc, text = gate(r, "full"); check("gate: a full run whose list is not the checkout's fails", rc == 1 and "the checkout has" in text)
huge = " ".join(f"p-{i:03}" for i in range(300))
rc, text = gate(reports(huge), huge); check("gate: two layout shards per width pass", rc == 0 and len(cp.plan(huge)["layout"]) == 16, text[-300:])
r = reports(huge); del r["layout-5"]; rc, text = gate(r, huge); check("gate: a missing layout shard of one width fails", rc == 1 and "layout 640 px: reports of shards ['0/2']" in text, text[-300:])

# which pages a pull request tests (scripts/ci_scope.py): the workflow file lies outside fysiikkalabra/
import ci_scope


def scoped(names, workflow=()):
    """ci_scope.scope() of a pull request that changed these files of fysiikkalabra/ and these of .github/. A `site/...` name stands for a
    page the two renders differ in (ci_scope.built_names is faked); a committed site/ diff is not read (work queue 0g PR 2)."""
    real, real_built = ci_scope.git, ci_scope.built_names
    def fake(*a):
        if a[0] == "rev-parse": return "/repo\n"
        if a[0] == "diff" and "--relative" in a: return "\n".join(names)   # includes site/ names: scope() must ignore them
        if a[0] == "diff": return "\n".join(workflow)
        return real(*a)
    ci_scope.git, ci_scope.built_names = fake, lambda b, h: [n for n in names if n.startswith("site/")]
    try: return ci_scope.scope("origin/main", ("base", "head"))
    finally: ci_scope.git, ci_scope.built_names = real, real_built


WF = ".github/workflows/fysiikkalabra-ci.yml"
# teacher 2026-11-11: a shared change tests the fixed sample, never the whole site (that is the weekly and the manual run)
SM = set(ci_scope.SMOKE)
k, w = scoped([], [WF]); check("scope: the workflow file alone is not skipped: it tests the whole site (83.8a)", k == "full", f"{k} {sorted(w)}")
k, w = scoped(["content/fi/FY3/fy3-1/lesson.md"], [WF]); check("scope: the workflow file with a lesson tests the whole site (83.8a)", k == "full", f"{k} {sorted(w)}")
k, w = scoped(["templates/site.css"] + [f"site/{p}.html" for p in ("fy1-2", "fy4-3", "fy6-5", "index")]); check("scope: a style sheet change tests the whole site (83.8a), not page by page", k == "full", f"{k} {sorted(w)}")
k, w = scoped(["templates/sim-embed.js", "assets/sims/fy4/fy4-1/sim.js", "site/fy6-5.html"]); check("scope: a shared file with one simulation tests the whole site (83.8a)", k == "full", f"{k} {sorted(w)}")
check("scope: the sample fits one job per check", 0 < len(ci_scope.SMOKE) <= 12 and len(SM) == len(ci_scope.SMOKE))
check("scope: the review system's own files test no page", scoped(["scripts/reviews.py", "scripts/test_reviews.py", "docs/presentation-only.tsv"]) == ("pages", {}), str(scoped(["scripts/reviews.py"])))
k, w = scoped(["scripts/reviews.py", "assets/sims/fy4/fy4-1/sim.js", "site/sims/fy4/fy4-1/sim.js", "site/fy4-1.html"]); check("scope: a review rule with one simulation tests that lesson only", k == "pages" and set(w) == {"fy4-1"}, f"{k} {sorted(w)}")
check("scope: the file that decides what publishes is still a full run", scoped(["docs/visual-baseline.tsv"])[0] == "full")
k, w = scoped(["site/fy4-3.html", "site/en/fy4-3.html"]); check("scope: without a shared change a re-rendered page is tested", k == "pages" and set(w) == {"fy4-3"}, f"{k} {sorted(w)}")
check("scope: a document alone tests no page", scoped(["docs/audits/2026-11-10-vaiheiden-kayttoliittyma.md"]) == ("pages", {}), str(scoped(["docs/audits/2026-11-10-vaiheiden-kayttoliittyma.md"])))
check("scope: nothing changed tests no page", scoped([]) == ("pages", {}))
k, w = scoped(["content/fi/FY3/fy3-1/lesson.md"]); check("scope: a lesson's text tests that lesson only", k == "pages" and list(w) == ["fy3-1"], f"{k} {w}")
k, w = scoped(["scripts/build.py"]); check("scope: a script shared by every page tests the whole site (83.8a)", k == "full", f"{k} {sorted(w)}")

# work queue 24: a koe or Sovella picture is used by that course's koe and Sovella pages, not by "no lesson" (full)
k, w = scoped(["assets/pics/fy4/fy4-koe-fy4-k1-fbd.webp"]); check("scope: an exam picture tests that exam page only", k == "pages" and set(w) == {"FY4-koe"}, f"{k} {w}")
k, w = scoped(["assets/pics/fy4/fy4-sovella-fy4-s3-collision.webp", "site/pics/fy4/fy4-sovella-fy4-s3-collision.webp"]); check("scope: a Sovella picture tests that Sovella page only", k == "pages" and set(w) == {"FY4-sovella"}, f"{k} {w}")
k, w = scoped(["lessons/FY4/ASETTELU.tsv"]); check("scope: a layout file names the exam and Sovella pages by their page ids", {"FY4-koe", "FY4-sovella"} <= set(w) and not {"fy4-koe", "fy4-sovella"} & set(w), f"{k} {sorted(w)}")

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
