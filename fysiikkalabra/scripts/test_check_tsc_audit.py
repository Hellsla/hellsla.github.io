"""check_tsc_audit.py and a page that hangs (work queue 103.7): the page is opened once more in a new browser and that is
printed; a second hang of the same page fails; a finding still fails. Real browser, two tiny pages.
Usage: python scripts/test_check_tsc_audit.py"""
import pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
failures = []

GOOD = '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>t</title></head><body><main><h1>Title</h1><p>Text.</p></main></body></html>'
# the page has loaded and then its main thread never answers again: page.evaluate, which has no timeout, waits for ever
HANG = GOOD.replace("</body>", "<script>addEventListener('load', () => setTimeout(() => { for (;;) {} }, 0))</script></body>")
BAD = GOOD.replace("<p>Text.</p>", '<img src="none.png" alt="x" width="10" height="10">')


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {detail[-900:]}"))
    if not cond: failures.append(name)


def site(pages):
    d = pathlib.Path(tempfile.mkdtemp())
    for name, html in pages.items(): (d / name).write_text(html)
    return d


def audit(d, pages, heal=None):
    """(exit status, output). heal=(file, html): rewritten as soon as the script says it opens the page again."""
    p = subprocess.Popen([sys.executable, "-u", str(HERE / "check_tsc_audit.py"), "--dir", str(d), "--pages", ",".join(pages), "--widths", "600", "--step-timeout", "8"],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    out = []
    for line in p.stdout:
        out.append(line)
        if heal and "opening it once more" in line: (d / heal[0]).write_text(heal[1])
    return p.wait(timeout=200), "".join(out)


d = site({"a.html": HANG, "b.html": GOOD})
code, out = audit(d, ["a.html", "b.html"], heal=("a.html", GOOD))
expect("a page that hangs once is opened again in a new browser and the run passes", code == 0 and "TSC audit OK" in out, out)
expect("... and it says so where it cannot be missed", "::warning::" in out and "a.html @600" in out and "opening it once more" in out and "opened again after a hang: a.html" in out, out)
expect("... the pages after it are still checked", "step: b.html @600" in out, out)

d = site({"a.html": HANG, "b.html": GOOD})
code, out = audit(d, ["a.html", "b.html"])
expect("a second hang of the same page fails the run", code == 1 and "TSC audit FAILED: stuck" in out and "a.html" in out and "TSC audit OK" not in out, out)

d = site({"a.html": HANG, "b.html": BAD})
code, out = audit(d, ["b.html", "a.html"], heal=("a.html", GOOD))
expect("findings from before a hang are kept and still fail the run", code == 1 and "none.png did not load" in out, out)

print("\n" + ("all TSC audit tests passed" if not failures else f"{len(failures)} FAILED: " + ", ".join(failures)))
sys.exit(1 if failures else 0)
