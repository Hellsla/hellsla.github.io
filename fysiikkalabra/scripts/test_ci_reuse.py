"""Tests of scripts/ci_reuse.py: when a push to main is `reuse` (work queue 83.8a; teacher 2026-12-14, B 431/B 432) and what qa wants of the jobs in each mode.
No network: the artifact list, the run and the record are fakes.

  python scripts/test_ci_reuse.py
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ci_reuse as cr

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


T, U, REPO = "a" * 40, "b" * 40, 77
NAME = cr.artifact_name(T)
ART = {"name": NAME, "expired": False, "workflow_run": {"id": 5, "repository_id": REPO, "head_repository_id": REPO}}
RUN = {"id": 5, "event": "pull_request", "conclusion": "success", "path": ".github/workflows/fysiikkalabra-ci.yml", "head_repository": {"id": REPO}}
REC = cr.record(T, "c" * 40, 5)


def go(event="push", tree=T, art=None, run=None, rec=None, repo=REPO, listing=None):
    arts = [{**ART, **(art or {})}] if listing is None else listing
    r = {**RUN, **(run or {})}
    def lst(name): return [a for a in arts if True]
    return cr.decide(event, tree, repo, lst, lambda i: r, lambda a: REC if rec is None else rec)[0]


check("the same tree, a passed whole-site pull request run: reuse", go() is True)
check("the artifact name carries the tree", NAME == "tested-" + T)
for ev in ("schedule", "workflow_dispatch", "pull_request", ""):
    check(f"the {ev or 'unknown'} event is never reused (the nightly and a manual run test main itself)", go(event=ev) is False)
check("no tree is no reuse", go(tree="") is False and go(tree="abc") is False and go(tree=None) is False)
check("no artifact is no reuse (main moved on, another merge method, the artifact expired)", go(listing=[]) is False)
check("an expired artifact is not proof", go(art={"expired": True}) is False)
check("an artifact of another name is not proof", go(art={"name": cr.artifact_name(U)}) is False)
check("an artifact of a run of another repository (a fork's pull request) is not proof", go(art={"workflow_run": {"id": 5, "repository_id": REPO, "head_repository_id": 99}}) is False)
check("a run that did not conclude success is not proof (a failed or cancelled run)", go(run={"conclusion": "failure"}) is False and go(run={"conclusion": "cancelled"}) is False and go(run={"conclusion": None}) is False)
check("a run that is not a pull request run is not proof (a push run's artifact of that name)", go(run={"event": "push"}) is False)
check("a run of another workflow is not proof", go(run={"path": ".github/workflows/other.yml"}) is False)
check("a run whose head repository is another is not proof", go(run={"head_repository": {"id": 99}}) is False)
for k, v in (("tree", U), ("pages", "SMOKE"), ("mode", "docs"), ("event", "push"), ("v", 2)):
    check(f"a record whose {k} differs is not proof", go(rec={**REC, k: v}) is False)
check("an unreadable record is not proof", go(rec={}) is False and go(rec="x") is False)


def boom(*a): raise RuntimeError("api")


check("an API failure is a full run", cr.decide("push", T, REPO, boom, lambda i: RUN, lambda a: REC)[0] is False)
check("a failing run lookup or record download is a full run", cr.decide("push", T, REPO, lambda n: [ART], boom, lambda a: REC)[0] is False and cr.decide("push", T, REPO, lambda n: [ART], lambda i: RUN, boom)[0] is False)
check("the first artifact that fails does not hide a later one that proves it", cr.decide("push", T, REPO, lambda n: [{**ART, "expired": True}, {**ART, "workflow_run": {**ART["workflow_run"], "id": 6}}], lambda i: {**RUN, "id": i}, lambda a: REC)[0] is True)
check("record(): what the pull request run writes is what decide() accepts", cr.record_ok(cr.record(T, "s", 1), T) and not cr.record_ok(cr.record(T, "s", 1), U))

# qa's verdict
OK = lambda **kw: {k: {"result": v} for k, v in kw.items()}
ALL = ("mode", "light", "build-site-b", "build-preview", "plan", "site", "checks-1", "checks-2", "figrow", "sims", "simtext", "inquiry", "layout")


def needs(kind, **over):
    ran = {"full": [j for j in ALL if j != "light"], "docs": ["mode", "plan", "site", "light"], "reuse": ["mode", "plan", "site"]}[kind]
    d = {j: ("success" if j in ran else "skipped") for j in ALL}; d.update(over)
    return {j: {"result": r} for j, r in d.items()}


check("verdict: a full run where every job passed", cr.verdict(needs("full"), False, "full") == [])
check("verdict: a full run where a check failed or was skipped fails", cr.verdict(needs("full", **{"checks-1": "failure"}), False, "full") != [] and cr.verdict(needs("full", **{"checks-2": "skipped"}), False, "full") != [])
check("verdict: a full run with no page to test may skip the browser jobs", cr.verdict(needs("full", sims="skipped", layout="skipped", inquiry="skipped", simtext="skipped"), True, "full") == [])
check("verdict: ...but not when the plan failed", cr.verdict(needs("full", plan="failure", sims="skipped"), True, "full") != [])
check("verdict: a docs run: only mode, plan, site and light", cr.verdict(needs("docs"), True, "docs") == [] and cr.verdict(needs("docs", **{"checks-1": "success"}), True, "docs") != [])
check("verdict: a reuse run passes when mode, plan and site passed and everything else was skipped", cr.verdict(needs("reuse"), False, "reuse") == [])
check("verdict: a reuse run whose site job did not pass fails (the deploy would have no site)", cr.verdict(needs("reuse", site="failure"), False, "reuse") != [] and cr.verdict(needs("reuse", site="skipped"), False, "reuse") != [] and cr.verdict(needs("reuse", site="cancelled"), False, "reuse") != [])
check("verdict: a reuse run whose plan or mode job did not pass fails", cr.verdict(needs("reuse", plan="failure"), False, "reuse") != [] and cr.verdict(needs("reuse", **{"mode": "failure"}), False, "reuse") != [])
check("verdict: a reuse run in which a check or a browser job ran fails (not what reuse means)", cr.verdict(needs("reuse", **{"checks-1": "success"}), False, "reuse") != [] and cr.verdict(needs("reuse", sims="success"), False, "reuse") != [])
check("verdict: a reuse run in which a job failed fails", cr.verdict(needs("reuse", layout="failure"), False, "reuse") != [])
for ev in ("schedule", "workflow_dispatch"):
    check(f"verdict: a {ev} run wants the nightly jobs passed", cr.verdict(needs("full", vastauskentat="success"), False, "full", ev) == [] and cr.verdict(needs("full", vastauskentat="skipped"), False, "full", ev) != [] and cr.verdict(needs("full", vastauskentat="failure"), False, "full", ev) != [])
check("verdict: a pull request or a push skips the nightly jobs", all(cr.verdict(needs("full", vastauskentat="skipped"), False, "full", ev) == [] for ev in ("pull_request", "push")))
check("verdict: no mode or a draft cannot pass", cr.verdict(needs("full"), False, "") != [] and cr.verdict(needs("full"), False, "draft") != [])

print(f"test_ci_reuse: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
