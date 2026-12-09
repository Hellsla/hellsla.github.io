"""The thermal-insulation simulation of Transatlantic Space Camp (71.1 PR 2.5b), without a browser. Usage: python scripts/test_thermal_insulation.py

1. The model's physics is tests/models/thermal-insulation.test.js (scripts/test_models.py, CI checks-1).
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
