"""The thermal-insulation simulation of Transatlantic Space Camp (71.1 PR 2.5b), without a browser. Usage: python scripts/test_thermal_insulation.py

1. The model (assets/sims/transatlantic/thermal-insulation/model.js, run in Node): the heat power equals kAΔT/d for three set-ups,
   the closed-form cooling curve T(t) = T_out + (T0 - T_out)e^{-t/τ} equals a numeric integration of C dT/dt = -P (Euler steps, 1 s),
   the energy that has left the water equals the integral of P dt, the stop time at 0 °C matches the closed form, τ is proportional to
   the thickness and inversely to the conductivity.
2. The simulation's words: every key sim.js passes to __() is in the "sims.thermal-insulation" block of lang/fi.json, en.json and
   fi-easy.json, and sim.js holds no literal text of its own (a canvas label is LaTeX or a string from the block).
The page checks (the speed control, the readout against kAΔT/d in the browser, the layout) are tests/sims/transatlantic-lesson-2.json
(scripts/test_sims.py) and scripts/check_layout.py."""
import json, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
FOLDER = ROOT / "assets/sims/transatlantic/thermal-insulation"
fails = []


def expect(name, ok, detail=""):
    print("PASS" if ok else "FAIL", name)
    if not ok: fails.append(name); print("     " + str(detail)[:400])


NODE = r"""
const M = require(process.argv[1]);
const out = {};
const setups = [['foam', 0.010, 'room'], ['sand', 0.001, 'room'], ['air', 0.050, 'moon']];
out.power = setups.map(([m, d, e]) => { const k = M.MATERIALS[m], T = 45, Tout = M.SURROUNDINGS[e];
  return [M.power(k, d, T, Tout), k * 0.020 * (T - Tout) / d]; });
out.closed = []; out.energy = [];
for (const [m, d, e] of [['foam', 0.010, 'room'], ['wool', 0.005, 'frost'], ['sand', 0.020, 'room']]) {
  const k = M.MATERIALS[m], Tout = M.SURROUNDINGS[e], tau = M.tau(k, d), tEnd = Math.min(4 * 3600, M.tStop(k, d, Tout));
  let T = M.T_START, Q = 0; const dt = 1;
  for (let t = 0; t < tEnd; t += dt) { const P = M.power(k, d, T, Tout); T -= P * dt / M.C; Q += P * dt; }
  out.closed.push([T, M.temp(tEnd, k, d, Tout)]); out.energy.push([Q, M.energy(M.temp(tEnd, k, d, Tout))]);
}
const k = M.MATERIALS.wool, d = 0.005, Tout = -100;
out.stop = [M.temp(M.tStop(k, d, Tout), k, d, Tout), M.tStop(k, d, 21)];
out.tau = [M.tau(k, 2 * d) / M.tau(k, d), M.tau(2 * k, d) / M.tau(k, d), M.C];
console.log(JSON.stringify(out));
"""
r = subprocess.run(["node", "-e", NODE, str(FOLDER / "model.js")], capture_output=True, text=True)
if r.returncode: sys.exit("node failed: " + r.stderr[:400])
o = json.loads(r.stdout)
rel = lambda a, b: abs(a - b) / max(1e-12, abs(b))
expect("P = kAΔT/d for three set-ups (foam 10 mm, dry sand 1 mm, still air 50 mm on the Moon)", all(rel(a, b) < 1e-12 for a, b in o["power"]), o["power"])
expect("the closed-form curve equals a numeric integration of C dT/dt = -P (1 s steps, within 0,02 K)", all(abs(a - b) < 0.02 for a, b in o["closed"]), o["closed"])
expect("the energy that left the water equals the integral of P dt (within 0,1 %)", all(rel(a, b) < 1e-3 for a, b in o["energy"]), o["energy"])
expect("the stop time at 0 °C gives 0 °C; a room never stops the run", abs(o["stop"][0]) < 1e-9 and o["stop"][1] is None, o["stop"])
expect("τ is proportional to d and inversely proportional to k; C = 838 J/K", abs(o["tau"][0] - 2) < 1e-12 and abs(o["tau"][1] - 0.5) < 1e-12 and abs(o["tau"][2] - 838) < 1e-9, o["tau"])

sim = (FOLDER / "sim.js").read_text()
code = re.sub(r"//[^\n]*", "", sim)
used = {k for k in re.findall(r"__\('([a-z_0-9]+)'", code) if not k.endswith("_")} | {"m_" + m for m in re.findall(r"(\w+): \d", re.search(r"MATERIALS = \{(.*?)\}", (FOLDER / "model.js").read_text()).group(1))} \
    | {"e_" + e for e in ("room", "frost", "moon")}
for lang in ("fi", "en", "fi-easy"):
    block = json.loads((ROOT / f"lang/{lang}.json").read_text())["sims"].get("thermal-insulation", {})
    missing = sorted(k for k in used if k not in block)
    expect(f"lang/{lang}.json: sims.thermal-insulation has every key sim.js uses", not missing, missing)
lits = re.findall(r"lab\((['\"`])([^$'\"`][^'\"`]*)\1", code) + re.findall(r"(?:createSpan|createButton|createP|createDiv|\.option)\((['\"])([A-Za-z][^'\"]*)\1", code)   # a canvas label starting without $, a control text
expect("sim.js has no literal words of its own (every text is __() or LaTeX)", not lits, lits[:5])
sys.exit(1 if fails else 0)
