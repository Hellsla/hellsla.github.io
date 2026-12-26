"""Mode `reuse` of fysiikkalabra-ci (work queue 83.8a; teacher 2026-12-14 "joo", B 431, and "hyväksyn sen mutta ajo automaattisesti yöllä", B 432).

  python scripts/ci_reuse.py decide --event <event> --tree <tree sha> --repo <owner/name>   prints `true` or `false` (the reason on stderr)
  python scripts/ci_reuse.py record --tree <tree sha> --sha <commit> --run-id <id> --out <dir>   writes <dir>/tested.json
  python scripts/ci_reuse.py verdict                    reads NEEDS (toJSON(needs)), PAGES and MODE from the environment; prints what is wrong, exit 1 if anything

Why. A pull request that changes anything shared (scripts/, templates/, site files, configuration, the workflow) now tests the WHOLE site in its own run
(ci_scope.py: `full`), before it merges. The push of that very tree to main would repeat the same run (1 100-1 600 runner-minutes). So:
  - the `qa` job of a pull request run that passed, tested every page (`pages=full`) and ran every job (mode `full`) uploads the artifact `tested-<tree>`
    (<tree> = `git rev-parse HEAD^{tree}`: the tree of the merge commit GitHub tested) with `tested.json`;
  - the `mode` job of a push to main looks for `tested-<tree of the pushed commit>`. An artifact that exists, has not expired, was made by a run of THIS repository's
    own pull request that concluded `success` on this workflow, and whose tested.json says the same tree, full pages, full mode, is the proof: the pushed
    tree is exactly the tree that was tested. The mode is then `reuse`: the run does `mode`, `plan` (it builds the site; no comparison build), `site` (the
    `site` artifact the deploy publishes, built from this commit as always) and `qa`, and nothing else. Anything else, and every doubt, is `full` as before;
  - the nightly run (01:30 UTC, `schedule`) and a manual run (`workflow_dispatch`) are NEVER `reuse`: they test the whole site of main itself, and a red
    nightly run is a red main (CLAUDE.md rule 1 and 6);
  - `qa` computes the decision again, from the same data (a `reuse` that the `mode` job claimed but `qa` cannot confirm fails), and in a `reuse` run it wants
    `mode`, `plan` and `site` to have passed and every other job to be skipped. The deploy publishes only a run whose conclusion is `success` and takes the
    `site` artifact of that run, so a `reuse` run publishes a site only when its own `site` job built one and `qa` passed.
Nothing here is cached between runs: a different tree (main moved on, a merge changed the result, a squash made another tree) is never `reuse`.
"""
import json, os, re, subprocess, sys, tempfile, pathlib

WORKFLOW = ".github/workflows/fysiikkalabra-ci.yml"
PREFIX = "tested-"
TREE = re.compile(r"[0-9a-f]{40}")
BROWSER = ("sims", "simtext", "inquiry", "layout")


def artifact_name(tree):
    return PREFIX + tree


def record(tree, sha, run_id):
    """The content of tested.json: what a passed, whole-site pull request run says it tested."""
    return {"v": 1, "tree": tree, "sha": sha, "run_id": str(run_id), "event": "pull_request", "mode": "full", "pages": "full"}


def record_ok(rec, tree):
    return isinstance(rec, dict) and rec.get("v") == 1 and rec.get("tree") == tree and rec.get("event") == "pull_request" and rec.get("mode") == "full" and rec.get("pages") == "full"


def decide(event, tree, repo_id, list_artifacts, get_run, load_record):
    """(reuse?, why). Only a push to main can reuse, and only a tree that a passed whole-site pull request run of this repository tested.
    list_artifacts(name) -> [artifact dicts, newest first]; get_run(run id) -> run dict; load_record(artifact) -> tested.json as a dict or None. Any doubt is False."""
    if event != "push": return False, f"a {event} run is never reused: it tests the whole site itself"
    if not isinstance(tree, str) or not TREE.fullmatch(tree): return False, f"no tree to compare ({tree!r})"
    name = artifact_name(tree)
    try: found = list_artifacts(name)
    except Exception as e: return False, f"the artifact list failed ({e.__class__.__name__}): full run"
    for a in found or []:
        try:
            if a.get("name") != name or a.get("expired"): continue
            wr = a.get("workflow_run") or {}
            if str(wr.get("head_repository_id")) != str(repo_id) or str(wr.get("repository_id")) != str(repo_id): continue
            run = get_run(wr.get("id"))
            if run.get("event") != "pull_request" or run.get("conclusion") != "success": continue
            if not str(run.get("path", "")).startswith(WORKFLOW): continue
            if str((run.get("head_repository") or {}).get("id")) != str(repo_id): continue
            if not record_ok(load_record(a), tree): continue
            return True, f"tree {tree[:12]} was tested whole by the passed pull request run {run.get('id')} ({run.get('html_url', '')})"
        except Exception: continue
    return False, f"no passed whole-site pull request run tested tree {tree[:12]}: full run as before"


NIGHTLY = ("vastauskentat",)   # run by the nightly and a manual run only (work queue 117.2)


def verdict(needs, no_pages, mode, event="pull_request"):
    """The lines that say what is wrong with the results of the jobs qa waits for (empty: every job did what this mode wants).
    needs: {job: {"result": ...}}; no_pages: the plan names no page to test; mode: full, docs or reuse."""
    if mode not in ("full", "docs", "reuse"): return ["no mode: qa cannot pass"]
    bad = []
    for k, v in needs.items():
        r = v["result"]
        if mode in ("docs", "reuse"):
            ran = ("mode", "plan", "site", "light") if mode == "docs" else ("mode", "plan", "site")
            want = "success" if k in ran else "skipped"
        elif k == "light": want = "skipped"
        elif k in NIGHTLY: want = "success" if event in ("schedule", "workflow_dispatch") else "skipped"
        elif k in BROWSER and no_pages and needs["plan"]["result"] == "success": want = "success|skipped"
        else: want = "success"
        if r not in want.split("|"): bad.append(f"{k}: {r} (wanted {want})")
    return bad


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout


def decide_live(event, tree, repo):
    repo_id = json.loads(gh("api", f"repos/{repo}")).get("id")

    def list_artifacts(name):
        return json.loads(gh("api", f"repos/{repo}/actions/artifacts?name={name}&per_page=30")).get("artifacts", [])

    def get_run(run_id):
        if not re.fullmatch(r"\d+", str(run_id)): raise ValueError("run id")
        return json.loads(gh("api", f"repos/{repo}/actions/runs/{run_id}"))

    def load_record(a):
        with tempfile.TemporaryDirectory() as d:
            gh("run", "download", str(a["workflow_run"]["id"]), "-R", repo, "-n", a["name"], "-D", d)
            return json.loads((pathlib.Path(d) / "tested.json").read_text())

    return decide(event, tree, repo_id, list_artifacts, get_run, load_record)


def arg(argv, flag, default=""):
    return argv[argv.index(flag) + 1] if flag in argv and argv.index(flag) + 1 < len(argv) else default


if __name__ == "__main__":
    argv = sys.argv[1:]
    cmd = argv[0] if argv else ""
    if cmd == "decide":
        try: ok, why = decide_live(arg(argv, "--event"), arg(argv, "--tree"), arg(argv, "--repo"))
        except Exception as e: ok, why = False, f"decision failed ({e.__class__.__name__}): full run"
        print("true" if ok else "false"); print(f"reuse={ok}: {why}", file=sys.stderr)
    elif cmd == "record":
        tree = arg(argv, "--tree")
        if not TREE.fullmatch(tree): sys.exit(f"not a tree: {tree!r}")
        out = pathlib.Path(arg(argv, "--out", ".")); out.mkdir(parents=True, exist_ok=True)
        (out / "tested.json").write_text(json.dumps(record(tree, arg(argv, "--sha"), arg(argv, "--run-id")), indent=1) + "\n")
    elif cmd == "verdict":
        bad = verdict(json.loads(os.environ["NEEDS"]), os.environ.get("PAGES", "") == "", os.environ.get("MODE", ""), os.environ.get("EVENT", "pull_request"))
        print("\n".join(bad) or f"every job passed ({os.environ.get('MODE')} run)")
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)
