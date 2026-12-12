"""Tests of ci_scope.py's light runs (work queue 83.1, teacher 2026-12-12): the mode of a pull request (draft, docs, full) and the local shared
changes. Throw-away git repositories; no browser, no build.

  python scripts/test_ci_scope.py
"""
import os, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ci_scope as cs

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


def git(repo, *a):
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True)


def put(repo, rel, text="x\n"):
    f = pathlib.Path(repo) / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text)


def mode_of(files=(), links=(), remove=(), draft=False):
    """Mode of a branch that adds `files` ({path: text}), symlinks (path -> target) and removes `remove`, on a repository with some history."""
    with tempfile.TemporaryDirectory() as tmp:
        git(tmp, "init", "-q", "-b", "main")
        put(tmp, "fysiikkalabra/docs/old.md"); put(tmp, "fysiikkalabra/scripts/a.py"); put(tmp, "fysiikkalabra/docs/a.tsv")
        git(tmp, "add", "-A"); git(tmp, "commit", "-qm", "base")
        git(tmp, "checkout", "-qb", "pr")
        for rel, text in dict(files).items(): put(tmp, rel, text)
        for rel, target in dict(links).items():
            f = pathlib.Path(tmp) / rel; f.parent.mkdir(parents=True, exist_ok=True); os.symlink(target, f)
        for rel in remove: (pathlib.Path(tmp) / rel).unlink()
        git(tmp, "add", "-A")
        if subprocess.run(["git", "-C", tmp, "status", "--porcelain"], capture_output=True, text=True).stdout.strip(): git(tmp, "commit", "-qm", "pr")
        return cs.mode("main", draft, tmp)[0]


D = "fysiikkalabra/docs/"
check("docs: one Markdown file", mode_of({D + "new.md": "a"}) == "docs")
check("docs: Markdown, an image and HTML in subfolders", mode_of({D + "audits/x/README.md": "a", D + "audits/x/k.png": "p", D + "audits/y/m.html": "<p>", D + "audits/x/v.svg": "<svg/>"}) == "docs")
check("docs: a Markdown file changed and one removed", mode_of({D + "old.md": "changed"}) == "docs" and mode_of(remove=[D + "old.md"]) == "docs")
check("mixed: Markdown and a script is full", mode_of({D + "new.md": "a", "fysiikkalabra/scripts/a.py": "b"}) == "full")
check("mixed: Markdown and a content file is full", mode_of({D + "new.md": "a", "fysiikkalabra/content/fi/FY1/fy1-1/lesson.md": "b"}) == "full")
check("a TSV or JSON under docs/ is full (checks read them)", mode_of({D + "a.tsv": "b"}) == "full" and mode_of({D + "n.json": "{}"}) == "full")
check("a docs/ Python file is full", mode_of({D + "audits/x.py": "a"}) == "full")
check("a file outside docs/ is full", mode_of({"fysiikkalabra/NOTES.md": "a"}) == "full")
check("a docs/ folder of the repository root or elsewhere is full", mode_of({"docs/new.md": "a"}) == "full" and mode_of({"fysiikkalabra/content/docs/new.md": "a"}) == "full")
check("the workflow file is full", mode_of({".github/workflows/fysiikkalabra-ci.yml": "a"}) == "full")
check("a docs folder the checks read stays full", all(mode_of({D + d + "/x.md": "a"}) == "full" for d in ("painos", "lops2019", "figures", "clipped-formulas", "assessment", "coverage")))
check("docs: a name that only looks like the folder is full", mode_of({"fysiikkalabra/docs-extra/new.md": "a"}) == "full" and mode_of({"fysiikkalabra/xdocs/new.md": "a"}) == "full")
check("empty diff is full", mode_of() == "full")
check("a symlink named like a Markdown file is full", mode_of(links={D + "link.md": "../scripts/a.py"}) == "full")
check("a symlink among real docs files is full", mode_of({D + "new.md": "a"}, links={D + "link.md": "../scripts/a.py"}) == "full")
check("a draft is draft whatever it changes", mode_of({D + "new.md": "a"}, draft=True) == "draft" and mode_of({"fysiikkalabra/scripts/a.py": "b"}, draft=True) == "draft")
check("a git failure is full", cs.mode("no-such-ref", False, tempfile.gettempdir())[0] == "full")
check("an extension only in the middle is full", mode_of({D + "new.md.py": "a"}) == "full" and mode_of({D + "newmd": "a"}) == "full")
ok, _ = cs.docs_only([(D + "a.md", "100644", "100644", "M"), (D + "b.png", "000000", "100644", "A")])
check("docs_only on entries", ok)
check("docs_only: a submodule is not docs", not cs.docs_only([(D + "a.md", "100644", "160000", "M")])[0])
check("docs_only: nothing is not docs", not cs.docs_only([])[0])

# local shared changes
imp = ["import test_other\nprint(1)"]
check("a plain test is local", cs.local_test("scripts/test_zzz.py", "print(1)", "print(0)", imp))
check("a new test (no base text) is local", cs.local_test("scripts/test_zzz.py", "print(1)", "", imp))
check("a test that opens a browser is not local", not cs.local_test("scripts/test_zzz.py", "from playwright.sync_api import sync_playwright", "", imp))
check("a test that WAS a browser test is not local", not cs.local_test("scripts/test_zzz.py", "print(1)", "import playwright", imp))
check("a test that builds the site is not local", not cs.local_test("scripts/test_zzz.py", "subprocess.run(['python', 'scripts/build.py'])", "", imp))
check("a test another script imports or runs is not local", not cs.local_test("scripts/test_zzz.py", "print(1)", "", ["import test_zzz"]) and not cs.local_test("scripts/test_zzz.py", "print(1)", "", ["run('scripts/test_zzz.py')"]))
check("a script that is not a test is not local", not cs.local_test("scripts/zzz.py", "print(1)", "", imp) and not cs.local_test("scripts/test_zzz.js", "1", "", imp) and not cs.local_test("scripts/sub/test_zzz.py", "1", "", imp))
check("lang: added keys only", cs.additions_only({"a": "1", "b": {"c": "2"}}, {"a": "1", "b": {"c": "2", "d": "3"}, "e": "4"}))
check("lang: a changed value is not an addition", not cs.additions_only({"a": "1"}, {"a": "2"}))
check("lang: a removed key is not an addition", not cs.additions_only({"a": "1", "b": "2"}, {"a": "1"}))
check("lang: a changed list is not an addition", not cs.additions_only({"a": [1, 2]}, {"a": [1, 2, 3]}))
check("lang: a dictionary turned into a text is not an addition", not cs.additions_only({"a": {"b": "1"}}, {"a": "x"}) and not cs.additions_only({"a": "x"}, {"a": {"b": "1"}}))
check("lang: identical", cs.additions_only({"a": {"b": 1}}, {"a": {"b": 1}}))
check("the light sample is not empty and is in SMOKE or lessons", len(cs.SMOKE_LIGHT) >= 1 and set(cs.SMOKE_LIGHT) <= set(cs.SMOKE))

# scope() of a throw-away repository: what a local shared change tests
import json, jaksot
cs.courses.deps = lambda: {}; cs.set_deps = lambda: {}; jaksot.sim_uses = lambda: {}
BASE_FILES = {"fysiikkalabra/lang/fi.json": json.dumps({"a": "1", "nav": {"x": "y"}, "sims": {}}), "fysiikkalabra/tyokalut/old.html": "<p>",
              "fysiikkalabra/scripts/test_plain.py": "print(1)\n", "fysiikkalabra/scripts/test_web.py": "import playwright\n", "fysiikkalabra/scripts/other.py": "print(2)\n",
              "fysiikkalabra/scripts/test_used.py": "print(3)\n", "fysiikkalabra/scripts/runner.py": "import test_used\n"}


def scope_of(changes):
    with tempfile.TemporaryDirectory() as tmp:
        git(tmp, "init", "-q", "-b", "main")
        for rel, text in BASE_FILES.items(): put(tmp, rel, text)
        git(tmp, "add", "-A"); git(tmp, "commit", "-qm", "base"); git(tmp, "checkout", "-qb", "pr")
        for rel, text in changes.items(): put(tmp, rel, text)
        git(tmp, "add", "-A"); git(tmp, "commit", "-qm", "pr")
        old = cs.ROOT; cs.ROOT = pathlib.Path(tmp) / "fysiikkalabra"
        try: return cs.scope("main", (tmp, tmp))
        finally: cs.ROOT = old


def lang(**extra):
    d = {"a": "1", "nav": {"x": "y"}, "sims": {}}; d.update(extra); return json.dumps(d)


L = "fysiikkalabra/"
for name, ch in (("a changed plain test", {L + "scripts/test_plain.py": "print(9)\n"}), ("a new plain test", {L + "scripts/test_new.py": "print(9)\n"}),
                 ("a new tyokalut file", {L + "tyokalut/new.html": "<p>"}), ("a new file in a tyokalut folder", {L + "tyokalut/lib/new.js": "1"}),
                 ("added lang keys", {L + "lang/fi.json": lang(b="2")})):
    kind, pg = scope_of(ch)
    check(f"local shared: {name} tests the light sample only", kind == "pages" and set(pg) == set(cs.SMOKE_LIGHT), f"{kind} {sorted(pg) if kind == 'pages' else pg}")
for name, ch in (("a browser test", {L + "scripts/test_web.py": "import playwright\nprint(1)\n"}), ("a test another script imports", {L + "scripts/test_used.py": "print(4)\n"}),
                 ("a script", {L + "scripts/other.py": "print(5)\n"}), ("a changed tyokalut file", {L + "tyokalut/old.html": "<p>changed"}),
                 ("a changed lang key", {L + "lang/fi.json": json.dumps({"a": "2", "nav": {"x": "y"}, "sims": {}})}), ("a removed lang key", {L + "lang/fi.json": json.dumps({"nav": {"x": "y"}, "sims": {}})}),
                 ("a test and a script", {L + "scripts/test_plain.py": "print(9)\n", L + "scripts/other.py": "print(5)\n"})):
    kind, pg = scope_of(ch)
    check(f"shared as before: {name} tests the whole smoke sample", kind == "pages" and set(pg) == set(cs.SMOKE), f"{kind} {sorted(pg) if kind == 'pages' else pg}")
kind, pg = scope_of({L + "docs/new.md": "a"})
check("docs only: no page", kind == "pages" and pg == {}, f"{kind} {pg}")

print(f"test_ci_scope: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
