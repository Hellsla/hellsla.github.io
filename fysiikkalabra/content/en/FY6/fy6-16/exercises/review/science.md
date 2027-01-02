VERDICT: PASS
CONTENT-HASH: d7a48fdf18a2ba3e
SCOPE: delta added-exercise from b6ec9d4e320ba5fe base 9c37f44451b9

## Blocking
None.

## Polish
- content/en/FY6/fy6-16/exercises/solutions.md:303 — 12.8 W is rounded to 13 W without a reason — add "two significant figures, like the resistance and the current".

## Checked
- Only the added fy6-16-L2-10 was judged; the other exercises stand on the previous PASS and were not read again.
- Recomputed: R_c I² = 0.20 Ω · (8.0 A)² = 12.8 W, about 13 W; the voltage across the joint is R_c I = 1.6 V.
- Joule's law is applied to the joint's own resistance with the given current; energy, not power, is said to be converted into internal energy.
- Cause of the danger (power concentrated in a small spot, poor heat transfer, hours of charging) agrees with the brief's summary.
- Exactly one correct option. Distractors: 1.6 W is R_c I taken as power; 1.8 kW is 230 V · 8.0 A = 1840 W; the larger current contradicts the given 8.0 A. Their feedback is right.
- Reasonableness: 1.6 V of 230 V is under 1 %, so the charger works almost normally.
- A choice task with no printed number key, so no answers.py value is needed.
