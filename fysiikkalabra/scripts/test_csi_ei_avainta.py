"""Tests of the Kiviruukki CSI course base and its key guard (scripts/csi.py, work queue 81.1 B0). Usage: python scripts/test_csi_ei_avainta.py
Part 1: a clean temporary tree passes. Part 2: each planted breach is rejected (a file AVAIN.md, a file named ratkaisu.md,
the mark EI REPOON, a js file with AVAIN, ...) and a breaking registry row or unit id is named. Part 3: the real repository passes.
Nothing here is a real solution key: the planted files hold only the forbidden words."""
import json, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import csi
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:500]}"))
    if not cond: failures.append(name)


ROW = {"title": "CSI", "status": "pilot", "theme": "csi", "language": "fi", "description": "d"}


def tree(row=ROW, uid="csi00-nollakoe", course="CSI"):
    root = pathlib.Path(tempfile.mkdtemp())
    (root / "local-courses.json").write_text(json.dumps({"CSI": row} if row is not None else {}))
    u = root / "content" / "fi" / "units" / uid
    u.mkdir(parents=True)
    (u / "unit.json").write_text(json.dumps({"id": uid, "course": course}))
    (u / "unit.md").write_text("# Nollakoe\n\nNeutral text.\n")
    return root


def plant(rel, text="x\n"):
    def f(root):
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
    return f


def rejected(name, mut, want, **kw):
    root = tree(**kw)
    try:
        mut(root)
        errs = csi.check(root)
        expect(name, any(want in e for e in errs), errs)
    finally: shutil.rmtree(root)


# ---- part 1: a clean tree
root = tree()
try:
    expect("a clean tree passes", csi.check(root) == [], csi.check(root))
    plant("csi/menetelmat/spektrofotometri/ohje.md", "# Ohje\n\nNeutral method text.\n")(root)
    plant("assets/sims/csi/jaahtyminen/sim.js", "window.simState = {};\n")(root)
    expect("neutral files of CSI's own folders pass", csi.check(root) == [], csi.check(root))
finally: shutil.rmtree(root)

# ---- part 2: every breach is rejected
U = "content/fi/units/csi00-nollakoe/"
rejected("a file AVAIN.md", plant(U + "AVAIN.md"), "'avain'")
rejected("a file ratkaisu.md", plant(U + "ratkaisu.md"), "'ratkaisu'")
rejected("a file solution.json in csi/", plant("csi/cases/case-001/solution.json"), "'solution'")
rejected("the mark EI REPOON", plant(U + "teacher.md", "EI REPOON\n"), "EI REPOON")
rejected("the mark AVAIN:", plant("csi/cases/case-001/note.md", "AVAIN: x\n"), "AVAIN:")
rejected("the word ratkaisuavain in any case", plant(U + "unit.md", "# T\n\nRatkaisuAvain.\n"), "ratkaisuavain")
rejected("a js file with AVAIN", plant("assets/sims/csi/x/sim.js", "var AVAIN = 1;\n"), "code a browser loads")
rejected("a js file in tyokalut/csi with ratkaisuavain", plant("tyokalut/csi/tutkintakansio.js", "// ratkaisuavain\n"), "ratkaisuavain")
rejected("a generating script", plant("csi/cases/case-001/generoi.py", "print(1)\n"), "generating")
rejected("a sample data generator csv", plant("csi/cases/case-001/esimerkkidata.csv", "a,b\n"), "generating")
rejected("a checking script", plant("assets/units/csi/tarkistus.py", "pass\n"), "generating")
rejected("a file in lessons/units/csi*", plant("lessons/units/csi00-nollakoe/avain.py", "pass\n"), "'avain'")
rejected("a mark in the registry row", lambda r: None, "local-courses.json CSI", row=dict(ROW, description="EI REPOON"))
rejected("a missing row", lambda r: None, "no row CSI", row=None)
rejected("a status other than pilot", lambda r: None, "status", row=dict(ROW, status="ready"))
rejected("a theme other than csi", lambda r: None, "theme", row=dict(ROW, theme="kiviruukki"))
rejected("a hidden course", lambda r: None, "public", row=dict(ROW, hidden=True))
rejected("the zero test in a visible chapter", lambda r: None, "hidden", row=dict(ROW, chapters=[{"title": "t", "units": [{"id": "csi00-nollakoe"}]}]))
rejected("a language other than fi", lambda r: None, "language", row=dict(ROW, language="en"))
rejected("a unit id outside the naming", lambda r: None, "csi<digits>", uid="csinollakoe")
rejected("a csi* folder of another course", lambda r: None, "belongs to the course CSI", course="FY9")
root = tree()
try:
    (root / "csi").mkdir(); (root / "csi" / "kuva.png").write_bytes(b"\x89PNG\xff\xfe")
    expect("a binary file with a clean name is skipped, not a crash", csi.check(root) == [], csi.check(root))
finally: shutil.rmtree(root)
root = tree()
try:
    plant("csi/x.md", "AVAIN: x\n")(root)
    p = subprocess.run([sys.executable, str(HERE / "csi.py"), "check"], capture_output=True, text=True, env={"FYSIIKKALABRA_ROOT": str(root), "PATH": "/usr/bin:/bin"})
    expect("the command line exits 1 and says FAIL", p.returncode == 1 and "FAIL" in p.stdout, (p.returncode, p.stdout))
finally: shutil.rmtree(root)

# ---- part 3: the real repository
expect("the real repository passes", csi.check() == [], csi.check())
expect("cli check exits 0", subprocess.run([sys.executable, str(HERE / "csi.py"), "check"], capture_output=True, text=True).returncode == 0)

print("\n" + ("ALL PASS" if not failures else f"{len(failures)} FAILED: " + ", ".join(failures)))
sys.exit(1 if failures else 0)
