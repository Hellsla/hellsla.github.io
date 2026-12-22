VERDICT: PASS
CONTENT-HASH: 9e535817176ebc85

## Blocking

## Polish
- assets/sims/fy1/fy1-6/sim.js:1101 — `tx()` always writes a decimal comma, so the en page's readout and slider labels show `1,0 kg`, `27,5 m/s`, `9,81 m/s²`, while the en text uses decimal points (`29.4 m/s`). The physics is right, but the notation is mixed. Fix: format by page language (shared i18n).
- lesson.md:64 / :71 — the formula section says "velocity" and "change in velocity", but everywhere else it says "speed". FY1 has no vectors. Fix: say "speed" throughout, or keep velocity for the arrows only.
- lesson.md:55 — "Air resistance slows the fall more the smaller the mass…" is true at the same size, shape and speed. The force is the same, but its effect is larger on the lighter ball. Adding "same shape" would make the condition complete (C as it stands).

## Checked
- All lesson-answers.py values agree with my own script: exp-1 9.81, data slope 9.8 (line 9.81·t; points deviate ≤ 0.043 m/s, as stated), transfer 11.1 → 11, check 3 3.058 → 3.06, worked example 14.715 m/s → 15 m/s and 52.97 → 53 km/h, exit ratio 6.06 with 4.86 → 4.9 and 29.43 → 29, review task 1.077 → 1.1. All the numeric `mistakes` values reproduce the misconception each one names (1.82, 2.7, 0.93, 11.0, 0.327, 22.2, 29.4, 3.7, 0.10, 19.6).
- Hook data: a 1.4 m fall on the Moon takes 1.3 s with g = 1.62 m/s² (½gt² = 1.37 m), so the review task is consistent.
- Sim physics: vacuum v = gt and s = ½gt². Air uses quadratic drag, K = ½ρC_dA = 0.00886 kg/m, and the exact solution v = v_T tanh(gt/v_T) with distance (v_T²/g) ln cosh. The code is correct, and the model box states its limits (same size, at rest, no wind, spin or buoyancy).
- Model answer values in air at 4 s recomputed: 0.1 kg 10.5 m/s (v_T 10.5), 10 kg 37.5 m/s, 1 kg 27.5 m/s. The exp-3 capture shows 27.5. The exp-2 capture shows 29.4 m/s at t = 3 s in vacuum.
- Experiments: each setup locks environment, t and m_A and varies a single parameter. The slider steps (t 0.5 s, m 0.1 kg) reach every suggested value, and simState has vA and vB.
- Predictions, exp-2/exp-3 questions, find-the-error and checks 1–2: exactly one correct option each, and every distractor's feedback is right.
- Free-fall figure is to scale (4.9/19.6/44.1 m at 4.9 px per m), and its arrows are proportional to speed. The vt-graph points and line match 9.81·t. The interpret-graph points and fitted line match the table.
- Through-origin fit is justified physically (time counted from release). Example data is labelled simulated, and sim numbers are called model values, also in the conclusion's model answer.
- Scope: v = gt as a linear model only. Forces are deferred explicitly, so nothing goes beyond FY1.
- Apollo 15 (1971, Scott, falcon feather) is correct.
