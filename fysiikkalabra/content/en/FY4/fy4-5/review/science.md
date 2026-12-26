VERDICT: PASS
CONTENT-HASH: d9ff7543d1d31fe6

## Blocking

## Polish
- assets/sims/fy4/fy4-5/sim.js:24 — on a phone (stacked layout) with m = 40 kg the G arrow ends at y = 826 of an 830 px canvas, so the label of G is drawn over the arrowhead and past the canvas edge; the weight is hard to read — make the panel about 30 units taller or lower S slightly.
- inquiry.json:124 — the run now ends at 12 m/s while the readout still shows a > 0, and no box says so — add "The run ends when the speed reaches 12 m/s", so it is not read as a physical top speed.
- lesson.md:37 — "every surface the object touches (normal force and friction)": friction is not always present — "normal force and possibly friction".
- inquiry.json:123 — "dragging the tip of the arrow": in a push the grip is at the tail — "the free end of the arrow".

## Checked
- Full review; all 24 numbers of lesson-answers.py recomputed from the task texts with own formulas: all agree, and the texts round them correctly.
- Simulation run at 390 and 1280 px, 96 settings each (pull/push, 3 masses, 4 forces, 4 angles): N, a and ΣF_y = 0 match the model; F sin α never exceeds G.
- Changed run code: v grows as a·t, stops at 12 m/s, Start then restarts from rest; a, N and the forces are unaffected.
- Experiments 1 and 2: situation, F and m locked, only α varies; table keys exist in simState; |F_y| is withheld until answered.
- Build mode's check, read in code: 15° steps reach every angle within the 10° tolerance; order of lengths is judged sensibly.
- Force diagrams (theory, options, error, elevator, solutions, model): causes, directions, points of application and relative lengths right; each wrong figure has only its intended error.
- Choices: exactly one correct option each; feedback physics and numbers right, third-law pairs included.
- Worked example, numeric solutions, common mistakes and hints: symbolic first, right equations, justified rounding.
- Conditions stated: no friction on ice, no air drag, a_y = 0, constant velocity where used.
- Matriculation scoring statements agree with docs/force-diagrams.md; scope stays in FY4.
