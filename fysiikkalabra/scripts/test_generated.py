"""Tests of the generated reports as CI's own build (work queue 0h PR 1, shadow). Usage: python scripts/test_generated.py

Runs in a temporary project root whose big folders are links to the real ones; docs/figures, docs/assessment and
docs/coverage are real, empty folders of its own, so nothing of the real project is touched. Checks:
1. figcat.load() is a cache: a missing catalog is built and written (no half-written file is left), a fresh one is read
   without a build, an input newer than the file makes it rebuild (a stale cache is never read), find --refresh rebuilds.
2. figcat build --gate builds twice in two processes, reads and writes no tracked file; with --out it writes the copy.
3. assessment.py and coverage.py --gate write and compare nothing in docs/, and --out DIR writes the reports there.
4. coverage.py --gate keeps the force-diagram gate: a planned skill that no task practises fails.
5. nothing outside figcat.py reads docs/figures/catalog.json directly (the cache is read through figcat.load())."""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile, time
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


T = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-generated-"))
for f in SRC.iterdir():
    if f.name in ("docs", "curriculum.json") or f.name.startswith("."): continue
    if f.name in ("lessons", "content", "scripts", "templates", "lang", "assets", "palautus"): (T / f.name).symlink_to(f)
    elif f.is_file(): shutil.copy(f, T / f.name)
shutil.copy(SRC / "curriculum.json", T / "curriculum.json")
(T / "docs").mkdir()
for f in (SRC / "docs").iterdir():
    if f.name not in ("figures", "assessment", "coverage"): (T / "docs" / f.name).symlink_to(f)
(T / "docs/figures").mkdir()
for f in (SRC / "docs/figures").iterdir():
    if f.name != "catalog.json": (T / "docs/figures" / f.name).symlink_to(f)
ENV = {**os.environ, "FYSIIKKALABRA_ROOT": str(T)}
S = T / "scripts"
CAT = T / "docs/figures/catalog.json"


def run(*args, timeout=900):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, cwd=T, env=ENV, timeout=timeout)
    return r.returncode, r.stdout + r.stderr


def tree():
    return sorted(str(p.relative_to(T / "docs")) for d in ("figures", "assessment", "coverage") for p in (T / "docs" / d).rglob("*") if p.is_file() and not p.is_symlink())


# 1. the cache
code, out = run(S / "figcat.py", "find", "--refresh", "x-no-such-figure")
expect("find builds a missing catalog and writes it", code == 0 and CAT.is_file() and not list(CAT.parent.glob("*.tmp")), out)
built = CAT.read_text()
expect("the written catalog is the build, one figure per line", built.count("\n") > 1000 and json.loads(built)["figures"])
t0 = time.time(); code, out = run(S / "figcat.py", "find", "x-no-such-figure"); fast = time.time() - t0
expect("a fresh catalog is read without a build (under 5 s; a build takes about 20 s)", code == 0 and fast < 5, f"{fast:.1f} s")
os.utime(CAT, (time.time() - 7200, time.time() - 7200))   # the catalog is two hours old, inputs are newer
t0 = time.time(); code, out = run(S / "figcat.py", "find", "x-no-such-figure"); slow = time.time() - t0
expect("a catalog older than an input is rebuilt", code == 0 and slow > fast and CAT.stat().st_mtime > time.time() - 600 and CAT.read_text() == built, f"{slow:.1f} s")
CAT.write_text('{"about":"stale","lessons":{},"figures":[]}\n'); os.utime(CAT, (time.time() + 60, time.time() + 60))
code, out = run(S / "figcat.py", "find", "--refresh", "x-no-such-figure")
expect("find --refresh rebuilds even a catalog that looks fresh", code == 0 and CAT.read_text() == built, out)
before = tree()

# 2. figcat build --gate
CAT.unlink()
code, out = run(S / "figcat.py", "build", "--gate", "--out", T / "out/catalog.json")
expect("build --gate builds twice in two processes and passes", code == 0 and "deterministic" in out, out)
expect("build --gate writes no tracked catalog, only --out", not CAT.exists() and (T / "out/catalog.json").read_text() == built, out)

# 3. assessment and coverage --gate
for tool, folder in (("assessment.py", "assessment"), ("coverage.py", "coverage")):
    code, out = run(S / tool, "--all", "--gate", "--out", T / "out" / folder)
    reports = sorted(p.name for p in (T / "out" / folder).glob("*.md"))
    expect(f"{tool} --gate builds every report and writes it to --out", code == 0 and len(reports) >= 8 and "STALE" not in out, out)
    expect(f"{tool} --gate writes nothing under docs/{folder}/", not (T / "docs" / folder).exists(), out)
    code, out = run(S / tool, "--all", "--check")
    expect(f"{tool} --check is unchanged: with no committed report it still fails", code == 1 and "STALE" in out, out)
    committed = {p.name: p.read_text() for p in (SRC / "docs" / folder).glob("*.md")}
    expect(f"{tool}: the gate's reports are the committed ones", all((T / "out" / folder / n).read_text() == t for n, t in committed.items()), "differs")
expect("no stray files outside the cache", tree() == [], tree())

# 4. the force-diagram gate
cur = json.loads((T / "curriculum.json").read_text())
done = False
for c in [v for v in cur.values() if isinstance(v, dict)]:
    for l in c.get("lessons", []):
        if l.get("fbd") and not done: l["fbd"] = l["fbd"] + ["zz-not-practised"]; done = True
if done:
    (T / "curriculum.json").write_text(json.dumps(cur, ensure_ascii=False))
    code, out = run(S / "coverage.py", "--all", "--gate")
    expect("coverage.py --gate fails on a planned force-diagram skill that no task practises", code == 1 and "MISSING" in out, out[-400:])
else:
    expect("a lesson with a planned force-diagram skill exists in curriculum.json", False, list(cur)[:5])

# 5. nobody else reads the catalog file
readers = [str(p.relative_to(SRC)) for p in list((SRC / "scripts").glob("*.py")) + list((SRC / "docs").rglob("*.py"))
           if p.name not in ("figcat.py", "test_figcat.py", "test_generated.py") and re.search(r"catalog\.json", p.read_text(errors="ignore")) and re.search(r"(read_text|open|json\.load)\(", re.sub(r"#.*", "", "\n".join(l for l in p.read_text(errors="ignore").splitlines() if "catalog.json" in l)))]
expect("no script outside figcat.py reads docs/figures/catalog.json itself", not readers, readers)

shutil.rmtree(T, ignore_errors=True)
print("\nFAILED: " + ", ".join(failures) if failures else "\nall passed"); sys.exit(1 if failures else 0)
