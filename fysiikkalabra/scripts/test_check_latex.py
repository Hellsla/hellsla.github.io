"""check_latex.py: several folders at once, every language, JSON embedded in a text is decoded before its maths is judged
(work queue 103.8). Usage: python scripts/test_check_latex.py"""
import json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {detail[:600]}"))
    if not cond: failures.append(name)


root = pathlib.Path(tempfile.mkdtemp())


def folder(name, files):
    d = root / name; d.mkdir(parents=True)
    for f, text in files.items(): (d / f).write_text(text)
    return d


def run(*folders):
    r = subprocess.run([sys.executable, str(HERE / "check_latex.py"), *map(str, folders)], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def embedded(maths):
    """An inquiry.json as the FY14 units write it: a component whose JSON holds maths, inside a JSON string."""
    inner = json.dumps({"prompt": "Compare " + maths, "items": [{"text": "a"}]})
    return json.dumps({"activities": [{"text": '<div class="fx" data-fx="x"><script type="application/json">' + inner + "</script></div>"}]})


good = folder("en/u/fy14-a", {"inquiry.json": embedded(r"$4{,}0\,\text{s}$ and $\frac{1}{2}$")})
bad = folder("en/u/fy14-b", {"inquiry.json": embedded(r"$\frac{1}{$")})
md = folder("fi-easy/FY1/fy1-1", {"lesson.md": "Text $\\frac{a}{$ here.\n"})
broken = folder("en/u/fy14-c", {"inquiry.json": json.dumps({"text": '<script type="application/json">{"a": </script>'})})
code, out = run(good)
expect("the double backslashes of embedded JSON are decoded: good maths passes", code == 0 and "all LaTeX ok (2 fragments)" in out, out)
code, out = run(good, bad, md)
expect("bad maths inside embedded JSON fails and names its folder", code == 1 and "fy14-b" in out, out)
expect("... and bad maths in another folder of the same run is reported too", "fy1-1" in out, out)
code, out = run(broken)
expect("embedded JSON that does not parse fails (it is not skipped)", code == 1 and "fy14-c" in out, out)
code, out = run(*[good] * 1, root / "no/such")
expect("a folder that is not there fails", code != 0, out)

print("\n" + ("all check_latex tests passed" if not failures else f"{len(failures)} FAILED: " + ", ".join(failures)))
sys.exit(1 if failures else 0)
