"""The jobs of .github/workflows/fysiikkalabra-ci.yml: no check is dropped or run twice when the checks are divided between jobs (work queue 83.2), and the critical path of a full run (83.4).

  python scripts/test_ci_jobs.py
  python scripts/test_ci_jobs.py --list [workflow.yml]     the commands of the checks-* jobs and figrow, one per line (how ci_checks_83_1.txt was made)

The checks are divided between the jobs `checks-1`, `checks-2` … and `figrow`, by how long each takes (the header of the workflow). A division is only
safe if every check still runs exactly once, so this test reads the workflow as text (no YAML package: CI's Python has none) and takes
  - a command: a `run:` of a checks job split at ` && ` (a trailing `   # comment` removed); a multi-line `run: |` stays one command
  - the former list: scripts/ci_checks_83_1.txt, the commands of the checks jobs of the workflow before 83.2 (the five jobs and figrow)
and fails when
  - a command of the former list is in no job (a check was lost; delete its line from the list only when the check is removed on purpose)
  - a command is in two jobs (a check runs twice), except the ones that are repeated on purpose: the grading page, which each job that
    opens the built pages makes for itself, and the manifest check of what a job downloaded
  - `qa` does not need every checks job and figrow (a job nobody waits for gates nothing), or a checks job is not limited to a full run
  - `plan` holds more than the scope, `qa` does not wait for every job, or a browser job waits for more than plan (83.4)
  - (83.4b) a job other than build-site, build-site-b, build-preview and build-base runs `build.py`; a job that opens `site/` or `preview/` does not wait for its build job,
    does not download it or does not verify the manifest before its first check; the second render (`build-site-b`) and qa's comparison of the two manifests are missing
  - the `paths` of a push to main start a run for a push of documentation only (the pattern list agrees with DOCS_ONLY of ci_scope.py for the files below)
New checks need no change here: a command that is not in the list is only checked for running once."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WF = HERE.parents[1] / ".github/workflows/fysiikkalabra-ci.yml"
FORMER = HERE / "ci_checks_83_1.txt"
# work queue 83.4b: no checks job builds any more (build-site, build-preview and build-base do, once); each job that opens the built pages downloads them and verifies the manifest first
ON_PURPOSE = {"python scripts/palautus_tasks.py", "python scripts/ci_built.py verify site", "python scripts/ci_built.py verify preview", "python scripts/ci_built.py verify site preview"}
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
        m = re.match(r"^    needs: (?:\[(.*)\]|(\S+))\s*$", l)
        if m: return [x.strip() for x in (m.group(1) or m.group(2)).split(",")]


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
check("no command runs in two jobs (except the grading page and the manifest check)", not twice, "; ".join(f"{c[:70]} in {ns}" for c, ns in twice.items()))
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
    check(f"{n} waits for the mode job", "mode" in (needs_of(J[n]) or []))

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
P, B = "\n".join(J["plan"]), "\n".join(J["build-base"])
check("build-base: a push to main picks the last passed run of main as its base (not github.event.before)", "--pick-base HEAD" in B and "status=success" in B and "github.event.before" not in B)
check("build-base: only successful runs that are not pull requests count", 'select(.event != "pull_request")' in B)
check("build-base: no passed run found is no base, and plan then says a full run", '[ -n "$base" ] && git cat-file' in B and 'if [ -z "$base" ]; then pages=full' in P)
check("plan: a push passes --main to ci_scope.py, a pull request does not", re.search(r'= push \] && main="--main"', P) is not None and '$main --built' in P)
check("build-base: the job may read the run list (actions: read)", any("permissions:" in l and "actions: read" in l for l in J["build-base"]))
check("build-base: the base is a commit hash (the plan job's checkout may see a later origin/main)", 'git rev-parse "$base^{commit}"' in B and "base: ${{ steps.base.outputs.base }}" in B)

# work queue 83.4b (B 437): the site, preview/ and the base commit's site are built once, by their own jobs; everything else downloads them and checks the manifest
BUILD_JOBS = ("build-site", "build-site-b", "build-preview", "build-base")
for n in BUILD_JOBS: check(f"{n} is a job", n in J)
for n in J:
    cs = commands(J[n])
    check(f"{n}: runs build.py only if it is a build job (83.4b)", n in BUILD_JOBS or not any("scripts/build.py" in c for c in cs), str([c for c in cs if "scripts/build.py" in c]))
for n in BUILD_JOBS:
    check(f"{n} waits for mode only", needs_of(J[n]) == ["mode"], str(needs_of(J[n])))
    check(f"{n} runs no test and no grading page", not any(w in "\n".join(commands(J[n])) for w in ("palautus_tasks", "test_", "check_layout")))
    check(f"{n}: its artifacts keep one day", "retention-days: 1" in "\n".join(J[n]) and "retention-days: 14" not in "\n".join(J[n]))
BS, BP, BB, BSB = ("\n".join(J[n]) for n in ("build-site", "build-preview", "build-base", "build-site-b"))
check("build-site: builds the site, lists it and uploads site/ with its manifest as built-site (hidden files included)", "python scripts/build.py\n" in BS and "ci_built.py write site" in BS and "name: built-site" in BS and "fysiikkalabra/site\n" in BS and "ci-built/site.manifest" in BS and "include-hidden-files: true" in BS)
check("build-site: uploads its manifest alone as manifest-build-site (qa compares it)", "name: manifest-build-site," in BS)
check("build-preview: builds every lesson (--all), lists preview/ and uploads it as built-preview, in a full run only", "python scripts/build.py --all" in BP and "ci_built.py write preview" in BP and "name: built-preview" in BP and "include-hidden-files: true" in BP and any("mode == 'full'" in l for l in J["build-preview"] if l.startswith("    if:")))
check("build-base: builds the base commit's site in a work tree and uploads it as built-base only if it built", "git worktree add --detach /tmp/base-tree" in BB and "name: built-base" in BB and "if: steps.build.outputs.built == 'true'" in BB and "built: ${{ steps.build.outputs.built }}" in BB)
check("build-base: the manifest is written with the head checkout's script (the base commit may not have it)", 'python "$GITHUB_WORKSPACE/fysiikkalabra/scripts/ci_built.py" write site --root /tmp/base-tree/fysiikkalabra' in BB)
check("build-site-b: builds the site again and uploads only its manifest (manifest-build-site-b), in a full run only", "python scripts/build.py && python scripts/ci_built.py write site" in BSB and "name: manifest-build-site-b" in BSB and "name: built-site" not in BSB and any("mode == 'full'" in l for l in J["build-site-b"] if l.startswith("    if:")))
check("plan: needs mode, build-site and build-base, builds nothing and verifies both downloads", set(needs_of(J["plan"]) or []) == {"mode", "build-site", "build-base"} and "scripts/build.py" not in P and "name: built-site" in P and "name: built-base" in P and "ci_built.py verify site\n" in P + "\n" and "ci_built.py verify site --root /tmp/base-built" in P)
check("plan: the scope reads the downloaded base render", "--built /tmp/base-built/site site" in P and "/tmp/base-tree" not in P)
S = "\n".join(J["site"])
check("site: downloads build-site's render (it builds nothing), makes the grading page and uploads it as `site` on main (the deploy needs the whole site)", "name: built-site" in S and "scripts/build.py" not in S and "ci_built.py verify site" in S and "'site-preview' || 'site'" in S and "path: fysiikkalabra/site" in S)
check("site: makes the grading page before the upload", "palautus_tasks.py" in S and S.index("palautus_tasks.py") < S.index("upload-artifact"))
check("site: needs mode and build-site, runs unless a draft", set(needs_of(J["site"]) or []) == {"mode", "build-site"} and any("mode != 'draft'" in l for l in J["site"] if l.startswith("    if:")))

# work queue 83.4: plan ends with the scope (a job's outputs wait for its whole job), nothing else is in the way
check("plan: no grading page, upload or browser install (they are in `site`)", not any(w in P for w in ("palautus_tasks", "upload-artifact", "playwright install")))
check("plan: the scope step is the last that sets an output, and it reads the base build's result", 'id: scope' in P and "needs.build-base.outputs.built" in P.split("id: scope")[1])

# 83.4b: who opens what. site/ readers wait for build-site, download it and verify it before their first check; preview/ readers the same with build-preview
SITE_READERS = {"checks-2", "checks-3", "checks-5", "checks-6", "checks-7", "checks-10", "checks-14", "checks-16", "figrow", "layout"}
PREVIEW_READERS = {"checks-2", "checks-3", "checks-5", "checks-6", "checks-7", "checks-10", "checks-14", "checks-16", "sims", "simtext"}
for n in sorted(SITE_READERS | PREVIEW_READERS):
    cs, L = commands(J[n]), "\n".join(J[n])
    for need, art, readers in (("build-site", "built-site", SITE_READERS), ("build-preview", "built-preview", PREVIEW_READERS)):
        if n in readers:
            check(f"{n} waits for {need}", need in (needs_of(J[n]) or []), str(needs_of(J[n])))
            check(f"{n} downloads {art} into fysiikkalabra/", f"with: {{ name: {art}, path: fysiikkalabra }}" in L)
        else:
            check(f"{n} does not wait for or download {art} (it does not open that folder)", f"name: {art}" not in L and need not in (needs_of(J[n]) or []))
    want = ("site", "preview") if n in SITE_READERS and n in PREVIEW_READERS else ("site",) if n in SITE_READERS else ("preview",)
    verify = "python scripts/ci_built.py verify " + " ".join(want)
    check(f"{n} verifies the manifest of {' and '.join(want)}", verify in cs, str(cs[:3]))
    tests = [i for i, c in enumerate(cs) if not c.startswith(("python scripts/ci_built.py", "git ")) and c != "python scripts/palautus_tasks.py"]
    check(f"{n}: the manifest check comes before the first check", verify in cs and (not tests or cs.index(verify) < tests[0]), str(cs[:4]))
    check(f"{n}: the download comes before the manifest check", "name: built-" in L and L.index("name: built-") < L.index(verify))
for n in ("checks-1", "checks-4", "checks-8", "checks-9", "checks-11", "checks-12", "checks-13", "checks-17", "inquiry", "mode", "light"):
    check(f"{n} neither waits for a build job nor downloads one (it opens no built folder)", not any(b in (needs_of(J[n]) or []) for b in BUILD_JOBS) and "name: built-" not in "\n".join(J[n]))
check("checks-15 is gone: the determinism check is build-site-b and qa's manifest comparison (the former check is not lost)", "checks-15" not in J)
every = set(J) - {"qa"}
check("qa waits for every other job", set(qa) == every, f"missing: {sorted(every - set(qa))}; extra: {sorted(set(qa) - every)}")
check("inquiry waits for mode and plan only (its workers build their pages)", (needs_of(J["inquiry"]) or []) == ["mode", "plan"], str(needs_of(J["inquiry"])))
for n in ("sims", "simtext", "layout"):
    extra = "build-site" if n == "layout" else "build-preview"
    check(f"{n} waits for mode, plan and {extra} (and nothing else)", (needs_of(J[n]) or []) == ["mode", "plan", extra], str(needs_of(J[n])))
# work queue 83.6: the inquiry job's workers build their pages in work trees of HEAD, so the job builds nothing in its own checkout; test_oikotiet.py moved to checks-10 and, work queue 83.7, back to checks-7 (checks-10 took 37 minutes with it)
I = commands(J["inquiry"])
check("inquiry: no whole-site build in the job (the work trees build their pages)", "python scripts/build.py --all" not in I and "python scripts/build.py" not in I, str(I))
check("inquiry: the matrix is the plan's inquiry shards and the runner command takes the shard", "fromJSON(needs.plan.outputs.inquiry)" in "\n".join(J["inquiry"]) and any("ci_parallel.py inquiry" in c and '--shard "${{ matrix.shard }}"' in c for c in I), str(I))
check("test_oikotiet.py runs once, in checks-7 (83.6 moved it to checks-10, which then took 37 minutes; 83.7 moved it back)", [n for n, cs in jobs.items() if "python scripts/test_oikotiet.py" in cs] == ["checks-7"])
Q = "\n".join(J["qa"])
check("qa: the site artifact is read only after plan and site passed", "needs.plan.result == 'success' && needs.site.result == 'success'" in Q)
check("qa: a documentation run needs mode, light, build-site, build-base, plan and site to pass", '("mode", "plan", "site", "light", "build-site", "build-base")' in Q)
check("qa: compares the manifests of the two renders (ci_built.py same) in a full run, after the gate", "ci_built.py same" in Q and "manifest-build-site/site.manifest" in Q and "manifest-build-site-b/site.manifest" in Q and 'pattern: "manifest-*"' in Q and Q.index("ci_parallel.py gate") < Q.index("ci_built.py same") and "steps.mode.outputs.mode == 'full'" in Q)
check("the nightly runs every night and the weekly cron is gone", re.search(r'schedule: \[\{ cron: "\d+ \d+ \* \* \*" \}\]', text) is not None and "* * 0" not in text.split("workflow_dispatch")[0])
check("mode: a push, the schedule and a manual run are full", 'mode=full; echo "full run' in "\n".join(J["mode"]) and 'if [ "$EVENT" = pull_request ]' in "\n".join(J["mode"]))
D = (HERE.parents[1] / ".github/workflows/ruukkilabra-deploy.yml").read_text()
check("deploy: publishes the `site` artifact of the run's own head_sha after a passed run (a scoped run's site is whole)", "workflow_run.head_sha" in D and "name: site" in D and "conclusion == 'success'" in D and "event != 'pull_request'" in D)
check("the deploy workflow never cancels a deploy that is running", "cancel-in-progress: false" in (HERE.parents[1] / ".github/workflows/ruukkilabra-deploy.yml").read_text())

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
