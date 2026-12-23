VERDICT: PASS
CONTENT-HASH: 2144b9e7160fb983

## Blocking

## Polish
- assets/sims/fy5/fy5-5/sim.js:971–978 — at the start state of experiment 1 (10 t, 2 t, 4.0 m) the force arrow is only 5.5 canvas px long (about 3 px on a phone), so it is all arrowhead: its direction and "the force arrows are equally long" (feedback of `ennuste-1`) can hardly be seen — let the feedback lean on the readings F₁ = F₂, or start experiment 1 at a shorter distance.
- inquiry.json `koe-2` solution — "Two significant figures are enough, because the readings are rounded to three figures" does not justify two figures — say that the distances 3.0 m and 6.0 m are given to two figures.
- assets/sims/fy5/fy5-5/sim.js:932–937 — when experiment 2 sets its initial state, the graph already holds a point at 4 m that the student never chose (417 µN, a correct value) — clear the points after the initial state is set.

## Checked
- Every number of the lesson text, table, worked example, inquiry.json and exit ticket recomputed with own formulas: all agree; the Earth's 9.80 needs the unrounded mass, as the text says.
- Moon's acceleration: 2.70 mm/s² from γM/r², 2.72 mm/s² from the orbit; the cause given (distance, own mass cancels) is right.
- Graph figure: points at 2, 4, 6, 8 and 10 m at the right heights; planet arrows measured from the picture, to scale (about 6.8 px per m/s²).
- Force figures: F₁ on the apple, F₂ on the Earth, both 111 px; equal and opposite in the formula figure too; field arrows point to the centre.
- Simulation run on the preview page at 390 and 1280 px in ten states: F = γm₁m₂/r², F₁ = F₂, a = F/m, Fr² constant, no page errors.
- Fixed arrow scale: 110, 48.9, 27.5 and 12.2 px at 2, 3, 4 and 6 m follow 1/r², and grow with the mass; the scale bars agree and the how-to states the shortest arrow.
- Experiments: only m₂ varies in the first and only r in the second; simState gives the measured keys and the stated values.
- Choice items have exactly one correct option; distractors, feedback, hints and numeric mistakes are right.
- Scope: field strength marked as extension; no angular quantities, orbital speed left to the next chapter.
