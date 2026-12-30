VERDICT: PASS
CONTENT-HASH: 944fc8d6a3532b6a

## Blocking
None.

## Polish
- lesson.md:34 — Minor: acceleration is defined as the change in *speed* per unit of time, while the Formula section (:64) uses the change in *velocity* — say once that in a straight fall downwards the two are the same.

## Checked
- Packet read whole with the Read tool: lines 1–330, 331–660, 661–990, 991–1299 (last line).
- Every number of the text recomputed in one script with own formulas: v = 9.81, 19.6, 29.4, 39.2 m/s; bridge 14.715 m/s = 52.97 km/h; planet 11.1 m/s; 108 km/h after 3.058 s; Moon 4.9 m/s, ratio 6.06; retrieval 1.08 m/s.
- Example data: slope of a least-squares line through the origin 9.78 m/s², drawn line 9.81, largest deviation 0.043 m/s; the stated 0.04 m/s and 0.1 m/s² hold.
- Air model integrated numerically (Runge–Kutta) against the tanh solution in sim.js: 10.51, 27.53 and 37.52 m/s at 4.0 s for 0.1, 1 and 10 kg, as the model answer says.
- Conditions: no air resistance and start from rest stated at v = g t; the mass effect in air limited to equal size and speed.
- Every option and feedback, mistake values, hints, criteria, exit ticket: one correct option each.
- Experiments run in the built English preview: exp-1 9.81, 19.6, 29.4 m/s; exp-2 29.4 m/s for all masses; exp-3 as above; locked parameters stay constant.
- Conclusion says that experiments 1 and 2 repeat the formula and do not prove it; numbers are called model values.
- Figures 1, 3–5 and 13–16 viewed: distances 4.9, 14.7, 24.5 m, arrow lengths and graph points to scale; velocity arrows are not presented as forces.

## Scores
- 1 Physics and mathematical correctness: 5 — every number, condition and model holds on recomputation.
- 6 (physics only): 5 — distractors are really wrong and their feedback gives the right reason.
