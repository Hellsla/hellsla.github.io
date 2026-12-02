VERDICT: PASS
CONTENT-HASH: 013a48481176fd63

## Blocking

## Polish
- assets/sims/fy5/fy5-3/sim.js:822 — before *Start* (t = 0) the panel and readout already show $|\Delta\overline{v}| = 1.63\,\text{m/s}$ from a "velocity a twelfth of a lap ago" at negative time, i.e. before the puck has moved. This is consistent with the model (steady motion assumed earlier) and does no harm. Optional fix: show the panel only from t ≥ T/12.
- inquiry.json koe-2 — measures `s` and `t`, which are 0 until the run starts and then depend on when the row is recorded. They add nothing to v(r). Consider keeping only `v`, or say in the intro to record while the puck is moving.
- lesson.md:140 — "points to the side of the centre of the circle" is correct but vague. In uniform circular motion the net force points straight at the centre. Something like "points towards the centre of the circle" would be clearer and would agree with the next chapter.

## Checked
- I recomputed every number in one script with my own formulas (v = 2πr/T = 2πrf, f = 1/T): worked example 28.90 → 29 m/s, T = 0.050 s, about 104 km/h; prediction and conclusion values 1.57 and 3.14 m/s, Δv 1.63 m/s (2v sin 15°); recall item 9.4, 4.7 and 3.0 m; find-the-error item 13 → 6.6 m/s and the 26 m/s distractor; transfer task 29.9 km/s with mistakes 4.76, 107 589 and 29 886; check 2: 72.0, 144 and 4320; exit ticket 0.25 1/s, 4.0 s and 3.0; quick check 3.1 m/s; 0.75 1/s. All match lesson-answers.py.
- Significant figures are justified by the limiting datum (46 cm → two figures; 125 mm and 1.50·10¹¹ m → three). The 80 m/s grinder limit is realistic.
- Scope: no ω and no angular quantities. The acceleration's magnitude is deferred to the next chapter. Within the FY5 scope note.
- Causality: the tangential departure is explained by Newton's first law, with no outward force. The horizontal forces and the cancelling vertical forces (weight and support force) are stated wherever the law is used: theory, sim model box and hammer model answer.
- Simulation: position is exact on the circle. After the release it moves in a straight line with the release velocity. α and v_cut are measured from the actual displacement (90.0° and v). The time to the boards, τ = √(R² − r²)/v, is right. Δv is 0 after the release and its panel scale is stated. The speed select changes only the pace.
- Experiments: koe-1 locks T and varies r; koe-2 locks T = 4 s and varies r; koe-3 locks r = 2 m and varies T. Every measured key exists in simState.
- Predictions: exactly one correct option in each. Every distractor's feedback gives the right reason and the model values.
- Figures: tangent vectors are perpendicular to the radius and equally long. The release figure (anticlockwise, cut at the bottom, leaves to the right) is correct. Δv in the dv figure and the sim panel points towards the centre. Two-radii is consistent at 2:1. The four option figures match their texts.
- Worked example, transfer task and check 2 solutions: all seven steps, solved symbolically first (v = πdf), conversions right, real reasonableness checks.
- The conclusion and hammer model answers, the summary and the exit ticket all agree with the theory.
