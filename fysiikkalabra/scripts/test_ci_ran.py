"""The guard that a check which ran nothing is red (work queue 83.7, B 426/B 437): scripts/ci_ran.py and test_oikotiet.py on empty input.
  python scripts/test_ci_ran.py"""
import pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
R = HERE / "ci_ran.py"
fails = 0


def run(*cmd):
    p = subprocess.run([sys.executable, *map(str, cmd)], capture_output=True, text=True, cwd=HERE.parent)
    return p.returncode, p.stdout + p.stderr


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}")); fails += not ok


def py(code): return [sys.executable, "-c", code]


c, o = run(R, 3, "--", *py("print('ok   a'); print('ok   b'); print('ok   c')"))
expect("ci_ran: three ok lines, MIN 3: passes", c == 0, o)
c, o = run(R, 3, "--", *py("print('ok   a'); print('ok   b')"))
expect("ci_ran: two ok lines, MIN 3: fails", c == 1 and "only 2 checks ran" in o, o)
c, o = run(R, 1, "--", *py("print('all ok')"))
expect("ci_ran: 'all ok' with no ok line (a test that ran nothing): fails", c == 1, o)
c, o = run(R, 1, "--", *py("print('ok   a'); import sys; sys.exit(3)"))
expect("ci_ran: the command's own failure passes through", c == 3, o)
c, o = run(R, "x", "--", "true")
expect("ci_ran: bad arguments are an error", c == 2, o)

with tempfile.TemporaryDirectory(dir=HERE.parent) as d:
    name = pathlib.Path(d).name
    c, o = run(HERE / "test_oikotiet.py", name)    # an existing but empty built directory: no valmentaja/fy9.json in it
    expect("test_oikotiet.py on an empty built directory fails and names the missing fy9.json", c == 1 and "FAIL fi: the built valmentaja/fy9.json exists" in o, o[-600:])
    c, o = run(HERE / "ci_ran.py", 400, "--", sys.executable, HERE / "test_oikotiet.py", name)
    expect("test_oikotiet.py on an empty built directory through ci_ran.py fails", c != 0, o[-400:])
c, o = run(HERE / "test_oikotiet.py", "no-such-built-directory")
expect("test_oikotiet.py on a missing directory fails", c == 1 and "does not exist" in o, o)
print("all ok" if not fails else f"{fails} FAILED"); sys.exit(1 if fails else 0)
