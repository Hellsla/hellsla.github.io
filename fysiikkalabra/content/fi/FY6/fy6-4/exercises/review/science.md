VERDICT: PASS
CONTENT-HASH: 3fe246a3d511fea8

## Blocking

## Polish
- lessons/FY6/fy6-4/figures.py (task-parallel, task-mixed) — a small gap shows between the wire ends (±14 px) and the battery plates (±8 px), so the circuit looks broken at the battery — end the wires at the plates.
- exercises.json L2-05, L2-07, L3-05 — the answer box shows 102,1; 40,4; 1,32 while the solutions round to 102; 40; 1,3 — use the rounded values as keys (the tolerances suffice).
- solutions.md L1-05 — "kolme merkitsevää numeroa kuten resistanssissa 330 Ω": a trailing zero of an integer is usually not significant — say that the component value is taken to the nearest ohm, as in L1-01.

## Checked
- Full review: all 22 tasks, their options, mistakes, solutions and answers.py.
- All 19 numeric keys recomputed with my own formulas; all agree within the tolerance.
- Correction L2-07: ratios sum to 120,7 ohm, mean 24,14 ohm, 1/24,14 − 1/60 = 0,02476, Rx = 40,4 ohm. Unrounded ratios give 24,13 and 40,37 ohm; same answer.
- L1-06, L1-07: exactly one right option; 33, 67, 150 and 300 ohm are right, and every feedback is right.
- L2-08: 110, 132, 150, 265, 550 ohm; the order is unique, and the remark on forgetting to invert is right.
- L2-06, L3-04: the readings fit one open branch (30 mA; 50 mA) and not the intact circuit.
- L3-05: every pair in series and parallel tried; best 560 || 2700 = 463,8 ohm, 1,32 %.
- Mistake values are the results of the errors their feedback names.
- Figures: values, nodes, polarity and descriptions match the tasks; neither gives an answer.
- Hash 3fe246a3d511fea8 at the start and the end.
