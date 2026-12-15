"""The shared build artifact's manifest (work queue 83.4b, B 437): scripts/ci_built.py writes it, verifies a downloaded folder against it and compares two renders.
  python scripts/test_ci_built.py"""
import pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
B = HERE / "ci_built.py"
fails = 0


def run(*args):
    p = subprocess.run([sys.executable, str(B), *map(str, args)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}")); fails += not ok


def make(root, files):
    for rel, text in files.items():
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    a, b = t / "a", t / "b"
    pages = {"site/fy1-1.html": "one", "site/en/fy1-1.html": "two", "site/.nojekyll": "", "site/sims/x/sim.js": "js", "preview/fy1-1.html": "p"}
    make(a, pages)
    c, o = run("write", "site", "preview", "--root", a)
    expect("write: a manifest of each folder, hidden files included", c == 0 and (a / "ci-built/site.manifest").read_text().count("\n") == 4 and ".nojekyll" in (a / "ci-built/site.manifest").read_text(), o)
    c, o = run("verify", "site", "preview", "--root", a)
    expect("verify: the folder as built passes", c == 0, o)
    # the artifact as a consumer gets it: the same files in another place
    make(b, pages); (b / "ci-built").mkdir(); (b / "ci-built/site.manifest").write_text((a / "ci-built/site.manifest").read_text()); (b / "ci-built/preview.manifest").write_text((a / "ci-built/preview.manifest").read_text())
    c, o = run("verify", "site", "preview", "--root", b)
    expect("verify: a copy of the artifact passes", c == 0, o)
    (b / "site/en/fy1-1.html").unlink()
    c, o = run("verify", "site", "--root", b)
    expect("verify: a missing page fails and is named", c == 1 and "missing site/en/fy1-1.html" in o, o)
    make(b, {"site/en/fy1-1.html": "two", "site/extra.html": "x"})
    c, o = run("verify", "site", "--root", b)
    expect("verify: an extra file fails and is named", c == 1 and "extra site/extra.html" in o, o)
    (b / "site/extra.html").unlink(); make(b, {"site/fy1-1.html": "CHANGED"})
    c, o = run("verify", "site", "--root", b)
    expect("verify: a changed file fails and is named", c == 1 and "changed site/fy1-1.html" in o, o)
    make(b, {"site/fy1-1.html": "one"})
    c, o = run("verify", "site", "preview", "--root", b)
    expect("verify: restored, both pass again", c == 0, o)
    (b / "ci-built/preview.manifest").unlink()
    c, o = run("verify", "preview", "--root", b)
    expect("verify: no manifest (artifact not downloaded) fails", c == 1 and "no manifest" in o, o)
    empty = t / "empty"; (empty / "ci-built").mkdir(parents=True); (empty / "ci-built/site.manifest").write_text("")
    c, o = run("verify", "site", "--root", empty)
    expect("verify: a manifest that lists nothing fails (a build that made nothing)", c == 1, o)
    c, o = run("write", "site", "--root", empty)
    expect("write: nothing built fails", c == 1, o)
    # two renders of one commit
    make(t / "r1", pages); make(t / "r2", pages)
    run("write", "site", "--root", t / "r1"); run("write", "site", "--root", t / "r2")
    c, o = run("same", t / "r1/ci-built/site.manifest", t / "r2/ci-built/site.manifest")
    expect("same: two equal renders pass", c == 0, o)
    make(t / "r2", {"site/fy1-1.html": "one, but differently rendered"}); run("write", "site", "--root", t / "r2")
    c, o = run("same", t / "r1/ci-built/site.manifest", t / "r2/ci-built/site.manifest")
    expect("same: a page that differs between two renders fails and is named", c == 1 and "differs: site/fy1-1.html" in o, o)
    make(t / "r2", {"site/fy1-1.html": "one", "site/more.html": "m"}); run("write", "site", "--root", t / "r2")
    c, o = run("same", t / "r1/ci-built/site.manifest", t / "r2/ci-built/site.manifest")
    expect("same: a page only one render has fails", c == 1 and "only in the second: site/more.html" in o, o)
    c, o = run("same", empty / "ci-built/site.manifest", t / "r1/ci-built/site.manifest")
    expect("same: an empty manifest fails", c == 1, o)
    c, o = run("write", "other")
    expect("an unknown folder name is a usage error", c == 2, o)

print("all ok" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)
