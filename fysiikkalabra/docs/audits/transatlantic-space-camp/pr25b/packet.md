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

## Round 2 (after round-1 FAILs; round-1 reports: *-review-round1.md)
Changes: aluminium removed (four materials: trapped air, wool felt, expanded polystyrene, dry sand); A = 0.020 m²; Moon night outer face -170 °C stated as an assumption; slider 1-25 mm; model box now names the outer air film (slows real cooling) against open top, evaporation, cup wall, radiation (speed it up) and says to compare shapes and ratios, not times; lead says the same visibly; legend inside the graph names each solid/dashed run by material and thickness; calc box in short rows; k shown as 0.026 etc.; "Newton's law" wording; unit style. Not changed on purpose: controls sit under the pictures on a phone (shared site.css order, outside this PR); outer film not modelled (stated). Re-check the round-1 findings and the new screenshots (re-made) and report PASS or FAIL to *-review.md.

## Round 3 (visual only; science and pedagogy PASSED in round 2, their minors fixed: slider 1-15 mm, model-box wording, k digits)
Visual round 2 Major was the legend over the curves at 360 px. Changes: "Foam" replaces "Expanded polystyrene" (shorter legend), readout comma not bold, howto/lunar night wording, τ hint, dropped-runs note, default speed is normal (screenshots set fast). Re-made screenshots. Report PASS or FAIL to visual-editorial-review.md (round 2: visual-editorial-review-round2.md).
