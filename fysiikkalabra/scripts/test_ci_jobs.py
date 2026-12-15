"""The jobs of .github/workflows/fysiikkalabra-ci.yml: no check is dropped or run twice when the checks are divided between jobs (work queue 83.2), and the critical path of a full run (83.4).

  python scripts/test_ci_jobs.py
  python scripts/test_ci_jobs.py --list [workflow.yml]     the commands of the checks-* jobs and figrow, one per line (how ci_checks_83_1.txt was made)

The checks are divided between the jobs `checks-1`, `checks-2` … and `figrow`, by how long each takes (the header of the workflow). A division is only
safe if every check still runs exactly once, so this test reads the workflow as text (no YAML package: CI's Python has none) and takes
  - a command: a `run:` of a checks job split at ` && ` (a trailing `   # comment` removed); a multi-line `run: |` stays one command
  - the former list: scripts/ci_checks_83_1.txt, the commands of the checks jobs of the workflow before 83.2 (the five jobs and figrow)
and fails when
  - a command of the former list is in no job (a check was lost; delete its line from the list only when the check is removed on purpose)
  - a command is in two jobs (a check runs twice), except the ones that are repeated on purpose: the build and the grading page, which each job that
    opens the built pages makes for itself
  - `qa` does not need every checks job and figrow (a job nobody waits for gates nothing), or a checks job is not limited to a full run
  - `plan` holds more than the scope, the base build does not run beside the head build, `qa` does not wait for every job, or a browser job waits for more than plan (83.4)
  - the `paths` of a push to main start a run for a push of documentation only (the pattern list agrees with DOCS_ONLY of ci_scope.py for the files below)
New checks need no change here: a command that is not in the list is only checked for running once."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WF = HERE.parents[1] / ".github/workflows/fysiikkalabra-ci.yml"
FORMER = HERE / "ci_checks_83_1.txt"
ON_PURPOSE = {"python scripts/build.py --all", "python scripts/build.py", "python scripts/palautus_tasks.py"}   # every job that opens the built pages builds them
INFRA = ("git config ", "python --version", "python -m pip ", "pip ")

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


def jobs_of(text):
    """{job name: [its lines]} of the top-level `jobs:` of a workflow."""
    lines, out, cur, inside = text.split("\n"), {}, None, False
    for l in lines:
        if l.startswith("jobs:"): inside = True; continue
        if inside and re.match(r"^\S", l) and l.strip(): inside = False
        if not inside: continue
        m = re.match(r"^  ([A-Za-z0-9_-]+):", l)
        if m: cur = m.group(1); out[cur] = []
        if cur: out[cur].append(l)
    return out


def commands(job_lines):
    """The commands of a job's `run:` steps, in order (see the docstring)."""
    out, i = [], 0
    while i < len(job_lines):
        m = re.match(r"^( *(?:- )?)run: ?(.*)$", job_lines[i])
        if not m: i += 1; continue
        indent, rest = len(m.group(1)), m.group(2)
        if rest.startswith(("|", ">")):
            body = []; i += 1
            while i < len(job_lines) and (not job_lines[i].strip() or len(job_lines[i]) - len(job_lines[i].lstrip()) > indent): body.append(job_lines[i].strip()); i += 1
            out.append(" ".join(x for x in body if x))
            continue
        rest = re.sub(r"\s{2,}#.*$", "", rest).strip()
        out += [c.strip() for c in rest.split(" && ")]
        i += 1
    return [c for c in out if c and not c.startswith(INFRA)]


WRAP = re.compile(r"^python scripts/ci_ran\.py (\d+) -- (.+)$")


def unwrap(c):
    """`python scripts/ci_ran.py 400 -- python scripts/test_x.py` is the command `python scripts/test_x.py` (work queue 83.7: it must have run checks)."""
    m = WRAP.match(c)
    return m.group(2) if m else c


def checks_jobs(text, raw=False):
    return {n: [c if raw else unwrap(c) for c in commands(l)] for n, l in jobs_of(text).items() if re.fullmatch(r"checks-\d+|figrow", n)}


def needs_of(job_lines):
    for l in job_lines:
        m = re.match(r"^    needs: \[(.*)\]\s*$", l)
        if m: return [x.strip() for x in m.group(1).split(",")]


text = WF.read_text()
if "--list" in sys.argv:
    src = pathlib.Path(sys.argv[sys.argv.index("--list") + 1]).read_text() if len(sys.argv) > sys.argv.index("--list") + 1 else text
    for c in sorted({c for cs in checks_jobs(src).values() for c in cs} - ON_PURPOSE): print(c)
    sys.exit(0)

jobs, J = checks_jobs(text), jobs_of(text)
check("the workflow has checks jobs", len(jobs) >= 6, str(sorted(jobs)))
former = [l.rstrip("\n") for l in FORMER.read_text().split("\n") if l.strip()]
where = {}
for n, cs in jobs.items():
    for c in cs: where.setdefault(c, []).append(n)
lost = [c for c in former if c not in where]
check("every command of the former checks jobs is still in a job", not lost, "lost: " + "; ".join(c[:90] for c in lost))
twice = {c: ns for c, ns in where.items() if len(ns) > 1 and c not in ON_PURPOSE}
check("no command runs in two jobs (except the build and the grading page)", not twice, "; ".join(f"{c[:70]} in {ns}" for c, ns in twice.items()))
for n, cs in jobs.items():
    if n != "figrow": check(f"{n} has a check of its own", any(c not in ON_PURPOSE for c in cs), str(cs))
dup_in_job = {n: [c for c in set(cs) if cs.count(c) > 1 and c not in ON_PURPOSE] for n, cs in jobs.items()}
check("no job repeats a command", not any(dup_in_job.values()), str(dup_in_job))

# work queue 83.7 (B 426, B 437): a guarded check must run something. docs/ci-min-tests.tsv lists the commands that go through scripts/ci_ran.py MIN
GUARDED = {}
for l in (HERE.parent / "docs" / "ci-min-tests.tsv").read_text().split("\n")[1:]:
    if l.strip(): GUARDED[l.split("\t")[0]] = int(l.split("\t")[1])
check("the guarded table is not empty", bool(GUARDED))
raw = {c for cs in checks_jobs(text, raw=True).values() for c in cs}
for cmd, need in GUARDED.items():
    check(f"guarded: {cmd} runs through ci_ran.py with at least {need} checks", f"python scripts/ci_ran.py {need} -- {cmd}" in raw, f"not in the workflow as `python scripts/ci_ran.py {need} -- {cmd}`")
    check(f"guarded: {cmd} is in a job", cmd in where, cmd)
check("guarded: no other ci_ran.py call than the table's", all(unwrap(c) in GUARDED for c in raw if c.startswith("python scripts/ci_ran.py")), str([c for c in raw if c.startswith("python scripts/ci_ran.py") and unwrap(c) not in GUARDED]))

qa = needs_of(J["qa"]) or []
check("qa needs every checks job and figrow", set(jobs) <= set(qa), f"missing: {sorted(set(jobs) - set(qa))}")
for n in jobs:
    check(f"{n} runs only in a full run", any("needs.mode.outputs.mode == 'full'" in l for l in J[n] if l.startswith("    if:")))
    check(f"{n} waits for the mode job", any(l.startswith("    needs: mode") for l in J[n]))

# the paths of a push to main: documentation only starts no run
m = re.search(r"^  push:\n(?:.*\n)*?    paths:(.*\n(?:      - .*\n|      #.*\n)+)", text, re.M)
check("the push has a paths list", m is not None)
pats = re.findall(r'^      - "([^"]+)"', m.group(1), re.M) if m else []


def glob_re(g):
    out, i = "", 0
    while i < len(g):
        if g.startswith("**", i): out += ".*"; i += 2
        elif g[i] == "*": out += "[^/]*"; i += 1
        elif g[i] == "?": out += "[^/]"; i += 1
        else: out += re.escape(g[i]); i += 1
    return re.compile(out)


def starts_run(path):
    """GitHub's rule: the last pattern that matches decides, a leading ! excludes; a push starts a run when any of its files is included."""
    inc = False
    for p in pats:
        if glob_re(p[1:] if p.startswith("!") else p).fullmatch(path): inc = not p.startswith("!")
    return inc


import ci_scope
SAMPLES = ["fysiikkalabra/docs/tyojono.md", "fysiikkalabra/docs/audits/2026-12-13/a.md", "fysiikkalabra/docs/audits/x/figure.png", "fysiikkalabra/docs/audits/x/a.jpg", "fysiikkalabra/docs/audits/x/a.jpeg",
           "fysiikkalabra/docs/audits/x/a.gif", "fysiikkalabra/docs/audits/x/a.webp", "fysiikkalabra/docs/audits/x/a.svg", "fysiikkalabra/docs/audits/x/index.html", "fysiikkalabra/docs/a/b/c/d.md",
           "fysiikkalabra/docs/painos/2027/jaadytys.json", "fysiikkalabra/docs/painos/README.md", "fysiikkalabra/docs/lops2019/a.md", "fysiikkalabra/docs/figures/catalog.md", "fysiikkalabra/docs/figures/a.png",
           "fysiikkalabra/docs/clipped-formulas/a.md", "fysiikkalabra/docs/assessment/a.html", "fysiikkalabra/docs/coverage/a.md", "fysiikkalabra/docs/visual-baseline.tsv", "fysiikkalabra/docs/presentation-only.tsv",
           "fysiikkalabra/docs/site-removals.tsv", "fysiikkalabra/docs/x.json", "fysiikkalabra/docs/audits/x/data.csv", "fysiikkalabra/docs/audits/x/a.MD", "fysiikkalabra/scripts/build.py",
           "fysiikkalabra/content/fi/FY3/fy3-1/lesson.md", "fysiikkalabra/README.md", "fysiikkalabra/CLAUDE.md", "fysiikkalabra/templates/site.css", "fysiikkalabra/docsx/a.md", "fysiikkalabra/docs.md"]
for f in SAMPLES:
    docs = bool(ci_scope.DOCS_ONLY.fullmatch(f))
    check(f"push paths: {f} {'starts no run' if docs else 'starts a run'}, as DOCS_ONLY says", starts_run(f) == (not docs), f"starts_run={starts_run(f)} DOCS_ONLY={docs}")
check("push paths: the workflow file starts a run", starts_run(".github/workflows/fysiikkalabra-ci.yml"))
check("push paths: a deploy workflow change starts no run (as before)", not starts_run(".github/workflows/ruukkilabra-deploy.yml"))

# the concurrency: a pull request's older run is cancelled, no other run is
cc = re.search(r"^concurrency:\n  group: (.*)\n  cancel-in-progress: (.*)\n", text, re.M)
check("concurrency: cancel only a pull request's run", cc is not None and "github.event_name == 'pull_request'" in cc.group(2) and "||" not in cc.group(2) and "true" not in cc.group(2).lower().replace("pull_request", ""), str(cc and cc.groups()))
check("concurrency: the group of a push is the branch, of a pull request its number, of the nightly and a manual run their event (83.3)", cc is not None and "github.event.pull_request.number || (github.event_name == 'push' && github.ref) || github.event_name" in cc.group(1), str(cc and cc.group(1)))

# work queue 83.3: the push to main compares with the last passed run, the nightly is full, the deploy publishes a whole site
P = "\n".join(J["plan"])
check("plan: a push to main picks the last passed run of main as its base (not github.event.before)", "--pick-base HEAD" in P and "status=success" in P and "github.event.before" not in P)
check("plan: only successful runs that are not pull requests count", 'select(.event != "pull_request")' in P)
check("plan: no passed run found is a full run", '[ -n "$base" ] && git cat-file' in P and 'if [ -z "$base" ]; then pages=full' in P)
check("plan: a push passes --main to ci_scope.py, a pull request does not", re.search(r'= push \] && main="--main"', P) is not None and '$main --built' in P)
check("plan: the job may read the run list (actions: read)", any("permissions:" in l and "actions: read" in l for l in J["plan"]))
check("plan: builds the head site (the scope reads it)", "python scripts/build.py >" in P)
S = "\n".join(J["site"])
check("site: builds the whole site and uploads it as `site` on main (the deploy needs the whole site)", "python scripts/build.py" in S and "'site-preview' || 'site'" in S and "path: fysiikkalabra/site" in S)
check("site: makes the grading page before the upload", "palautus_tasks.py" in S and S.index("palautus_tasks.py") < S.index("upload-artifact"))

# work queue 83.4: plan ends with the scope (a job's outputs wait for its whole job), the base build runs beside the head build, nothing else is in the way
check("plan: no grading page, upload or browser install after the scope (they are in `site`)", not any(w in P for w in ("palautus_tasks", "upload-artifact", "playwright install")))
bi = P.find("/tmp/base-tree/fysiikkalabra && ")
check("plan: the base build runs in the background (`&`) and plan waits for it after the head build", bi >= 0 and ") &\n" in P[bi:bi + 400] and P.index("wait \"$base_pid\"") > P.index("/tmp/build-head.log"))
check("plan: the scope step is the last that sets an output, and it reads the finished base build", 'id: scope' in P and "/tmp/build-base-ok.txt" in P.split("id: scope")[1])
check("site: needs only mode, runs unless a draft, so it runs beside plan", any(l.startswith("    needs: mode") for l in J["site"]) and any("mode != 'draft'" in l for l in J["site"] if l.startswith("    if:")))
every = set(J) - {"qa"}
check("qa waits for every other job", set(qa) == every, f"missing: {sorted(every - set(qa))}; extra: {sorted(set(qa) - every)}")
for n in ("sims", "simtext", "inquiry", "layout"):
    check(f"{n} waits for mode and plan only (it builds its own pages)", (needs_of(J[n]) or []) == ["mode", "plan"], str(needs_of(J[n])))
# work queue 83.6: the inquiry job's workers build their pages in work trees of HEAD, so the job builds nothing in its own checkout; test_oikotiet.py moved to checks-10 and, work queue 83.7, back to checks-7 (checks-10 took 37 minutes with it)
I = commands(J["inquiry"])
check("inquiry: no whole-site build in the job (the work trees build their pages)", "python scripts/build.py --all" not in I and "python scripts/build.py" not in I, str(I))
check("inquiry: the matrix is the plan's inquiry shards and the runner command takes the shard", "fromJSON(needs.plan.outputs.inquiry)" in "\n".join(J["inquiry"]) and any("ci_parallel.py inquiry" in c and '--shard "${{ matrix.shard }}"' in c for c in I), str(I))
check("test_oikotiet.py runs once, in checks-7 (83.6 moved it to checks-10, which then took 37 minutes; 83.7 moved it back)", [n for n, cs in jobs.items() if "python scripts/test_oikotiet.py" in cs] == ["checks-7"])
Q = "\n".join(J["qa"])
check("qa: the site artifact is read only after plan and site passed", "needs.plan.result == 'success' && needs.site.result == 'success'" in Q)
check("qa: a documentation run needs mode, plan, site and light to pass", '("mode", "plan", "site", "light")' in Q)
check("the nightly runs every night and the weekly cron is gone", re.search(r'schedule: \[\{ cron: "\d+ \d+ \* \* \*" \}\]', text) is not None and "* * 0" not in text.split("workflow_dispatch")[0])
check("mode: a push, the schedule and a manual run are full", 'mode=full; echo "full run' in "\n".join(J["mode"]) and 'if [ "$EVENT" = pull_request ]' in "\n".join(J["mode"]))
D = (HERE.parents[1] / ".github/workflows/ruukkilabra-deploy.yml").read_text()
check("deploy: publishes the `site` artifact of the run's own head_sha after a passed run (a scoped run's site is whole)", "workflow_run.head_sha" in D and "name: site" in D and "conclusion == 'success'" in D and "event != 'pull_request'" in D)
check("the deploy workflow never cancels a deploy that is running", "cancel-in-progress: false" in (HERE.parents[1] / ".github/workflows/ruukkilabra-deploy.yml").read_text())

# work queue 83.9: every checkout that takes the history leaves the file contents out (`filter: "blob:none"`, 24 s against 110-140 s measured); only the jobs below read no history
SHALLOW = {"checks-9", "checks-17"}
FULL = {"checks-13"}   # reviews.py verify reads thousands of old files: blobless fetched them one by one and the job timed out (83.9)
for n, l in J.items():
    body = "\n".join(l)
    co = re.findall(r"uses: actions/checkout@v4(?:[^\n]*)\n(?:\s+with: (\{[^\n]*\}))?", body)
    if not co: continue
    withs = co[0]
    deep = "fetch-depth: 0" in withs
    check(f"{n}: a checkout with history is blobless (83.9)", (not deep) or n in FULL or 'filter: "blob:none"' in withs, withs)
    check(f"{n}: history only where the job reads it (83.9)", deep != (n in SHALLOW), withs)

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
