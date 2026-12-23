VERDICT: PASS
CONTENT-HASH: 5718b7f99b02bd79

## Blocking

## Polish
- inquiry.json:607, :625 (`data`) — the solution's principle says the filmed steel ball "is in free fall", but the task never says that air resistance is negligible. It is negligible here (steel, 0.5 s, 4.9 m/s), so the number stands. Fix: add "air resistance is negligible" to the task text.
- lesson.md:142, :147, :281 — "objects of the same size and speed" is exact only when the shape is also the same. Fix: "same size and shape" (a fair simplification as it stands, C).
- lesson.md:151, :158 — the formula section says "velocity" and "change in velocity", while the rest of the lesson says "speed" and FY1 has no vectors. Fix: "speed" throughout.

## Checked
- All lesson-answers.py values recomputed: exp-1 9.81; data 9.8; transfer 11.1 → 11; check 3 3.058 → 3.06; example 14.715 → 15 m/s, 52.97 → 53 km/h; exit 4.86, 29.43, ratio 6.06; retrieval 1.077 → 1.1. Every numeric mistake value matches the error it names.
- Changed (t, v) graph: "≈ 9.8 m/s²" from 19.6/2.0 is right and agrees with the aria-label; points and line plot 9.81·t.
- Free-fall picture measured in pixels: gaps 1 : 3.0 : 5.0, arrows 1 : 1.9 : 3.0, so it is to scale as stated.
- Same-fall picture measured: equal heights and arrow lengths for 1 kg and 5 kg at each moment, falls 1 : 4.1, tips on the dashed lines.
- Sim code: vacuum v = gt, s = ½gt²; air v = v_T tanh(gt/v_T), confirmed by my numerical integration (4 s: 0.1 kg 10.5, 1 kg 27.5, 10 kg 37.5 m/s, as in the model answer and capture). 78.5 m at 4 s fits the 80 m scale. Limits stated.
- Experiments: each varies one parameter and locks the others; slider steps reach the suggested values; simState gives vA and vB.
- Choice items: exactly one correct option each, and the distractors' feedback is right.
- Example data: residuals from 9.81·t at most 0.043 m/s, uncertainty estimate 0.1 m/s² reasonable; origin justified by timing from release; labelled simulated.
- Hook: 1.4 m on the Moon takes 1.31 s with g = 1.62 m/s².
- Scope: linear model v = gt only; forces deferred. Theory, summary, model answers and exit ticket agree.
