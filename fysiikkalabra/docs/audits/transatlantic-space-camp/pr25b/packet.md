# Review packet: thermal-insulation simulation (71.1 PR 2.5b)
Audience: students 16-19, English-language Transatlantic Space Camp unit, lesson 2 "Living Beyond Earth" (heat section: P = kAΔT/d; cup experiment with felt, bubble wrap, foil; example data bare cup tau about 24 min, wrapped about 50 min, room 21 °C).
Files (repo root /home/user/hellsla.github.io/fysiikkalabra):
- Block text (title, lead, howto, model, calc): docs/audits/transatlantic-space-camp/pr25b/simulaatio-block.json
- Physics: assets/sims/transatlantic/thermal-insulation/model.js ; drawing: sim.js ; strings: lang/en.json key sims.thermal-insulation
- Deterministic results: scripts/test_thermal_insulation.py (model vs closed form), tests/sims/transatlantic-lesson-2.json, test_sims.py PASS, check_layout.py OK at 360,390,640,768,1024,1280,1440,1920 px.
- Built page (local embed, not committed): site/en/transatlantic-lesson-2.html, section #sim-insulation.
- Screenshots (sim running with 3 earlier dashed runs; the three closed boxes open): docs/audits/transatlantic-space-camp/pr25b/sim-running-360.png, sim-running-1280.png, sim-boxes-open-360.png, sim-boxes-open-1280.png
Known facts: conductivity values (W/(m K)): aluminium 237 is MAFY's; still air 0.026, wool felt 0.040, expanded polystyrene 0.033, dry sand 0.20 are indicative values from the Engineering ToolBox (not re-fetched). The model has no surface film, so bare-cup-like behaviour is not shown; the page's Figure 5 values are not reproduced. Rules: only labels and values on canvas, every number with unit in LaTeX, explanations behind closed boxes, speed control, no tracking.
Task: review in your role, write your report to the file named in your instructions, verdict PASS or FAIL, findings numbered Major/Minor with a concrete fix. Do not edit other files.
