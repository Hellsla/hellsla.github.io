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

    # the labels say what the frame is (review of #1467): a button that keeps its label cannot be paused, so the frame says it is not;
    # a run longer than the cap says capped; a sim that moves by itself says free-running; a pause button is found by its label
    html = PAGE % ('<button id="p">Pudota</button>', "document.getElementById('p').onclick = () => run(3.0);")
    pg = b.new_page(viewport={"width": 600, "height": 500}); shots = []
    def reload(): pg.goto("about:blank"); pg.set_content(html); pg.wait_for_timeout(100)
    old_cap, sim_motion.CAP_S = sim_motion.CAP_S, 1.2
    frames, note = sim_motion.capture(pg, reload, lambda sfx, what: shots.append((sfx, what)), {})
    sim_motion.CAP_S = old_cap
    expect("a button that keeps its label is not paused and the row says so", "not paused" in shots[0][1] and "not paused" in shots[1][1], shots)
    expect("a run over the cap is labelled capped, not as the end of the run", "capped at" in shots[2][1] and "end of the run" not in shots[2][1] and "capped" in note, shots[2:] + [note])
    pg.close()
    html = FIX["by itself"][0]
    pg = b.new_page(viewport={"width": 600, "height": 500}); shots = []
    def reload(): pg.goto("about:blank"); pg.set_content(html); pg.wait_for_timeout(100)
    old, sim_motion.FREE_S = sim_motion.FREE_S, 1.2
    frames, note = sim_motion.capture(pg, reload, lambda sfx, what: shots.append((sfx, what)), {})
    sim_motion.FREE_S = old
    expect("a sim that moves by itself says free-running at the last frame", "free-running" in shots[2][1] and "window" in note, shots[2:] + [note])
    pg.close()
    html = PAGE % ('<button id="p">Pudota</button>', "const B = document.getElementById('p'); B.onclick = () => { if (window.simState.running) { cancelAnimationFrame(id); window.simState = {...window.simState, running: false}; B.textContent = 'Jatka'; } else { run(1.6); B.textContent = 'Tauko'; } };")
    pg = b.new_page(viewport={"width": 600, "height": 500}); shots = []
    def reload(): pg.goto("about:blank"); pg.set_content(html); pg.wait_for_timeout(100)
    frames, note = sim_motion.capture(pg, reload, lambda sfx, what: shots.append((sfx, what)), {})
    expect("a button that becomes Tauko pauses the sim for the frame", "paused" in shots[0][1] and "paused" in shots[1][1] and "not paused" not in shots[0][1], shots)
    pg.close()
    b.close()

# the packet claims motion frames only when there are some
import review_packet, tempfile as _tf
for lines, claim in (("Motion, 390 px: 25 %/50 %/100 % of a run; frames saved: 3", True), ("No motion frames, 390 px: motion: none found; only the initial state is captured", False)):
    d = pathlib.Path(_tf.mkdtemp()); (d / "shots").mkdir()
    (d / "shots.md").write_text("| file | shows | px | tokens |\n|---|---|---|---|\n| review/shots/x-sim-390.png | #1 sim | 1x1 | 1 |\n\n" + lines + "\n"); (d / "shots/stamp.txt").write_text("h\n")
    out = review_packet.shots_visual(d, "h", "cmd")
    expect(f"packet {'claims' if claim else 'does not claim'} that the captures show motion", ("captures show it moving" in out) == claim and lines.split(":")[0] in out, out[-300:])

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
stamp_with = (shots / "stamp.txt").read_text()
lst = (shots.parent / "shots.md").read_text()
expect("shots.md lists the frames as table rows and has a Motion line", f"review/shots/{lid}-sim-t50-1280.png" in lst and "\nMotion, " in lst, lst[-600:])
r = subprocess.run([sys.executable, str(ROOT / "scripts/screenshot.py"), lid, "--no-motion", "--no-build"], cwd=ROOT, capture_output=True, text=True)
names = {p.name for p in shots.glob("*.png")}
expect("the stamp holds the motion setting (old captures without frames are not current)", " motion " in stamp_with and (shots / "stamp.txt").read_text() != stamp_with, stamp_with)
r2 = subprocess.run([sys.executable, str(ROOT / "scripts/screenshot.py"), lid, "--if-stale", "--no-build"], cwd=ROOT, capture_output=True, text=True)
names2 = {p.name for p in shots.glob("*.png")}
expect("--if-stale after a --no-motion run captures again, with the frames", r2.returncode == 0 and "reused" not in r2.stdout and any("-sim-t25-" in n for n in names2), r2.stdout[-300:])
expect("--no-motion leaves the frames out", r.returncode == 0 and not any("-sim-t" in n for n in names), (r.stdout + r.stderr)[-400:])
print("FAILED: " + ", ".join(failures) if failures else "all ok")
sys.exit(1 if failures else 0)
