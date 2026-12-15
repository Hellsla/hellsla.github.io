"""Test of the simulation motion frames of scripts/sim_motion.py and screenshot.py (work queue 93, B 445).
Usage: python scripts/test_sim_motion.py

Fixture pages with a window.simState and buttons in #sim-root, as the real sims have: a sim with a play button and a
running flag (a reset button before it), one that moves by itself, one that is static, one with no running flag that
stops moving. Each must give the frames it should (or none, with a note), the frames must show later states, and the
frames must be taken from a fresh page so that the initial state is untouched. A last check runs screenshot.py on a
built lesson with a sim and reads the names and the list it writes (the existing captures stay)."""
import pathlib, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
from _browser import launch
import sim_motion
ROOT = pathlib.Path(__file__).resolve().parent.parent
failures = []


def expect(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: failures.append(name)


PAGE = """<!doctype html><body><div id="sim"><div id="sim-root">%s</div></div><script>
window.simState = {t: 0, running: false, labels: [], x: 0};
let T0 = 0, id = 0;
const run = (dur) => { cancelAnimationFrame(id); T0 = performance.now(); const f = () => { const t = (performance.now() - T0) / 1000;
  window.simState = {t: Math.min(t, dur), running: t < dur, labels: [], x: Math.min(t, dur) * 10}; if (t < dur) id = requestAnimationFrame(f); }; f(); };
%s
</script></body>"""
FIX = {
    "button after a reset": (PAGE % ('<button id="r">Alusta</button><button id="p">Pudota</button>',
        "document.getElementById('r').onclick = () => { cancelAnimationFrame(id); window.simState = {t: 0, running: false, labels: [], x: 0}; };"
        "document.getElementById('p').onclick = () => run(1.6);"), 1.6, 1),
    "by itself": (PAGE % ("", "const f = () => { window.simState = {t: performance.now() / 1000, running: true, labels: []}; requestAnimationFrame(f); }; f();"), sim_motion.FREE_S, "free"),
    "static": (PAGE % ('<button>Nollaa</button>', "document.querySelector('button').onclick = () => {};"), 0, None),
    "no running flag": (PAGE % ('<button id="p">Käynnistä</button>',
        "document.getElementById('p').onclick = () => { T0 = performance.now(); const f = () => { const t = Math.min((performance.now() - T0) / 1000, 1.5); window.simState = {t, x: t, labels: []}; if (t < 1.5) requestAnimationFrame(f); }; f(); };"), 1.5, 0),
}

with sync_playwright() as pw:
    b = launch(pw)
    for name, (html, D, driver) in FIX.items():
        pg = b.new_page(viewport={"width": 600, "height": 500}); shots = []
        def reload(): pg.goto("about:blank"); pg.set_content(html); pg.wait_for_timeout(100)
        frames, note = sim_motion.capture(pg, reload, lambda sfx, what: shots.append((sfx, what)), {})
        if driver is None:
            expect(f"{name}: no frames and a note", not frames and "none found" in note, note)
        else:
            expect(f"{name}: frames t25, t50, t100", [s for s, _ in shots] == ["t25", "t50", "t100"], shots)
            ts = [f[2].get("t") if f[2] else None for f in frames]
            expect(f"{name}: the frames show later states ({ts})", all(x is not None for x in ts) and ts[0] < ts[1] < ts[2] + 1e-9 and ts[0] > 0, ts)
            if driver != "free":
                import re
                m = re.search(r"of a run of ([\d.]+) s", note)
                expect(f"{name}: the length of the run measured ({D} s)", bool(m) and abs(float(m.group(1)) - D) < 0.4, note)
                expect(f"{name}: the last frame is after the run", frames[-1][2].get("running") in (False, None) and abs(frames[-1][2]["t"] - D) < 0.05, frames[-1][2])
            expect(f"{name}: every row says what it shows (simState numbers)", all("simState:" in w and "t=" in w for _, w in shots), shots)
        pg.close()
    b.close()

# the real script: names, list and the existing captures
lid = "fy1-6"
built = (ROOT / "preview" / f"{lid}.html").is_file()          # CI's job has preview/ from its build job and builds nothing itself
r = subprocess.run([sys.executable, str(ROOT / "scripts/screenshot.py"), lid] + (["--no-build"] if built else []), cwd=ROOT, capture_output=True, text=True)
shots = ROOT / "content/fi/FY1" / lid / "review/shots"
names = {p.name for p in shots.glob("*.png")}
expect("screenshot.py runs", r.returncode == 0, (r.stdout + r.stderr)[-600:])
for w in (390, 1280):
    expect(f"the initial-state capture sim-{w} stays", f"{lid}-sim-{w}.png" in names, sorted(names))
    expect(f"motion frames at {w} px", all(f"{lid}-sim-t{f}-{w}.png" in names for f in (25, 50, 100)), sorted(n for n in names if "-sim" in n))
lst = (shots.parent / "shots.md").read_text()
expect("shots.md lists the frames as table rows and has a Motion line", f"review/shots/{lid}-sim-t50-1280.png" in lst and "\nMotion, " in lst, lst[-600:])
r = subprocess.run([sys.executable, str(ROOT / "scripts/screenshot.py"), lid, "--no-motion", "--no-build"], cwd=ROOT, capture_output=True, text=True)
names = {p.name for p in shots.glob("*.png")}
expect("--no-motion leaves the frames out", r.returncode == 0 and not any("-sim-t" in n for n in names), (r.stdout + r.stderr)[-400:])
print("FAILED: " + ", ".join(failures) if failures else "all ok")
sys.exit(1 if failures else 0)
