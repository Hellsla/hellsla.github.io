VERDICT: PASS
CONTENT-HASH: bcb0a1febed14aef

## Blocking
None.

## Polish
- exercises/solutions.md (fy3-13-L3-01, Vastaus) — the difference 40 °C is set as display maths in the middle of a sentence — make it inline.
- exercises/solutions.md:254 (fy3-13-L3-05 c) — 'vain asteen osia' is tight: with ±1,0 kPa at both end points the slope changes by at most 0,02 kPa/°C, which moves the result by about 1,0 °C — write 'enintään noin asteen'.
- exercises/exercises.json (fy3-13-L1-09) — the tolerance 4 % accepts −262…−284 °C for an exact table value — a tolerance of about 0,5 % would test the lookup.
- exercises/exercises.json (fy3-13-L1-08, correct option) — the last sentence of the feedback repeats the second one.

## Checked
- Full review: every task, option, feedback, solution and answers.py.
- All 21 numeric answers recomputed from the task texts with own formulas; all agree with exercises.json and answers.py within tolerance.
- Fits recomputed: L2-05 k = 0,363 kPa/°C; L2-06 group A k = 0,370, θ0 = −269,6 °C, residual 0,13 kPa at 95 °C; L2-08 line gives 61,6 kPa at −100 °C.
- L2-07: increments 6,6, 5,4 and 4,0 kPa; the leak explains a slope that is too small and θ0 = −370 °C.
- L3-01 and L3-04: extreme lines, half ranges (20,3; 29,75; 10,73 °C) and the best-line values are right and agree with the lesson's rule.
- L3-02: 24,5 kPa at 67 K agrees with nitrogen's saturated vapour pressure, so the condensing claim holds.
- L2-03: gauge pressure is turned into absolute pressure before the line is extended.
- Multiple choice (L1-06, L1-08, L2-08): one right option each; absolute zero and overlapping intervals follow the guardrails.
- Figure fy3-3/extrapolation-points viewed on the page: points match the description, nothing gives the answer away.
- Hash the same at the start and the end.
