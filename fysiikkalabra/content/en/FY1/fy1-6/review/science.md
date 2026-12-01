VERDICT: PASS
CONTENT-HASH: 6e86a970e05d60f2

## Blocking

## Polish
- lesson.md:55 (and inquiry.json check-3 criterion 2 and model answer) — the rule "air resistance slows a lighter object more when size and speed are the same" is then applied to a feather and a hammer, which are not the same size; the feather is slowed so much because its surface is large compared with its small mass (C-level simplification, but the condition just stated does not cover the example) — say "the feather's mass is small compared with its large surface" or similar.
- inquiry.json exp-1 question — tolerance 0.02 around 9.81 is fine for model values; a student who reads rounded rows (9.8, 29.4) gets 9.8, inside it. No change needed, noted only.

## Checked
- Definitions: free fall (no air resistance), acceleration = Δv/Δt, g = 9.81 m/s² as a rate of speed increase, not a speed; consistent across theory, summary, misconception, checks, exit ticket.
- Model and conditions: v = gt stated for start from rest and no air resistance; Δv = gΔt for non-rest start correct; within FY1 scope (linear model, no forces/Newton).
- Recomputed in one script: exp-1 9.81, data slope 9.8 (LSQ through origin 9.78, residuals ≤ 0.044 m/s, so "about 0.04" and ±0.1 m/s² fair), siirto 11.1 → 11, check-2 3.058 → 3.06, example 14.715 m/s / 52.97 km/h, exit 4.9 m/s, 29 m/s, ratio 6.06, retrieval 1.08 → 1.1; all mistake values (19.6, 29.4, 0.1, 29.4, 22.2, 3.7, 11.0, 30, 0.327, 1.8, 0.93, 2.7) match their stated errors; lesson-answers.py agrees.
- Simulation: vacuum v = gt; air quadratic drag K = ½·1.2·0.47·π·0.10², exact v = v_T tanh(gt/v_T) and fall distance (v_T²/g) ln cosh; same-size balls so mass is the only varied cause.
- exp-3 model answer numbers: 0.1 kg → 10.5 m/s, 10 kg → 37.5 m/s at 4.0 s, both < 39.2 m/s; correct option right, distractors wrong.
- Experiments: exp-1 locks ilma, masses, varies t; exp-2/exp-3 lock ilma, t, mA, vary mB; adapter exposes t, ilma, mA, mB; simState gives vA, vB; slider steps reach suggested values.
- Predictions and checks: exactly one correct option each; feedback physics right.
- Figures: free-fall positions 0/4.9/19.6/44.1 m and gaps 4.9/14.7/24.5 m, speeds 0/9.81/19.6/29.4; vt-graph points on scale (5.3 px per m/s, 92.75 px per s); data graph points and fitted line slope ≈ 9.81 consistent with table.
- Worked example: seven stages, symbolic first, conversion from unrounded value, sig figs justified by 1.5 s, real reasonableness check.
- Sim limits stated in `model` box (model values, same size, start from rest, wind and spin ignored); conclusion model answer calls values model values.
