"""A check that passes must have run something (work queue 83.7, B 426/B 437).

  python scripts/ci_ran.py MIN -- <command ...>

Runs the command, passes its output through and counts the lines that begin `ok ` (the verdict line of the test scripts that print `ok   name` / `FAIL name`).
Fails (exit 1) when the command fails, or when fewer than MIN such lines came out: a test script that skips a missing page and prints "all ok" without a single
check (test_oikotiet.py before 2026-12-15: no fy9.json -> continue -> exit 0) is red here. MIN of each guarded command is in docs/ci-min-tests.tsv, and
scripts/test_ci_jobs.py checks that the workflow runs every command of that table through this wrapper with that MIN."""
import subprocess, sys

if len(sys.argv) < 4 or sys.argv[2] != "--" or not sys.argv[1].isdigit():
    print(__doc__.split("\n\n")[0]); sys.exit(2)
need, cmd, n = int(sys.argv[1]), sys.argv[3:], 0
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
for line in p.stdout:
    sys.stdout.write(line); n += line.startswith("ok ")
code = p.wait()
sys.stdout.flush()
if code: print(f"ci_ran: the command exited {code}"); sys.exit(code)
if n < need: print(f"ci_ran: only {n} checks ran, at least {need} expected: {' '.join(cmd)}"); sys.exit(1)
print(f"ci_ran: {n} checks ran (at least {need} expected)")
