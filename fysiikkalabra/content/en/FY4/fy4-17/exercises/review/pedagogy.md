VERDICT: PASS
CONTENT-HASH: cf55cc570bb5e568

## Blocking

## Polish
- exercises.json L1-05 (text) — the question "What is the reading of the scale…?" comes before the instruction "Draw the free-body diagram…", so the question is not last — move the drawing sentence before the question.
- exercises.json L1-01…L3-05 — every `fbd` tag is `equations`; the plan's `draw` skill is carried only by the wording "Draw the free-body diagram" (nothing is graded) — fine for exercises, but check that coverage.py counts the inquiry's `draw: true` task, not these.
- exercises.json L2-06 — the correct option is the longest and the only one that explains a mechanism; the distractors are shorter. Lengthen distractor 3 (e.g. "…because the weight and the volume of the ship do not change") so length is no hint.
- exercises.json L1-01, L2-01, L3-03, L3-05 — the density of water is not given; the solutions say "from the table". Add "(MAFY)" to the task text, as L1-04, L2-02 and L2-03 do for their densities.
- exercises.json L3-04 — no `fbd` tag and no diagram, so the force is calculated without a drawn body; acceptable as a derivation task, but one sentence in the text that this force is the buoyant force would help students link it to the other exercises. Do not add it if it gives away the "Archimedes agrees" check in the solution.

## Checked
- Counts: 8 / 7 / 5 = 20, above the FY4 minimums of 5/4/3, with core tasks at levels 1 and 2.
- Mix: calculations, a multiple-choice concept task, true/false statements, an error-analysis task (L1-08), a table (L1-06) and a graph (L2-04), qualitative reasoning, and a derivation from pressure (L3-04).
- Level 3 asks for reasoning or modelling: stone thrown from the boat, a raft at maximum load, a balloon released under water, an iceberg. None is a routine plug-in.
- Distractors in L1-03, L2-06 and L1-07 each target one misconception (the partly submerged block, "salt water is heavier", buoyancy equal to weight when sinking). The feedback repairs the idea and does not just restate the answer.
- L2-04 figure `ex-nosto-points`: the description gives every value needed (G, the plateau at 6.0 N) as data and does not give the buoyant force or the density; the answer cannot be read off it.
- Solutions follow the 7-step form. The diagram comes before any equation; every force diagram's arrow lengths match the numbers (checked 153 N, 126.5 N, 11.77 kN, 1177 kN, 49050 kN).
- L3-05 states its idealisation (no resistance, no motion of the surrounding water) in the task, so there is no hidden trap.
- Phone: the 390 px capture of the exercise stage is readable, with nothing clipped, and the inputs and the solution button are usable.
- Previous Blocking (the raft diagram line in L2-02) is gone; L2-02 now uses an ice floe.
- Finnish was not judged; this is the English set.
