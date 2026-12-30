VERDICT: PASS
CONTENT-HASH: c1bd44e937a57eae

## Blocking

## Polish
- assets/sims/fy1/fy1-6/sim.js:36 — after a pause rounded up (1,96 s → 2,0 s) the slider thumb stays at 1,5 s, because it moves only while running; the shown time, readout and recorded row use the right t — call `sl.value(Math.floor(tau * 2) / 2)` in the pause branch too.
- assets/sims/fy1/fy1-6/sim.js:36 — after a pause rounded down, tmax keeps the unrounded time, so the drawn lines reach under 0,05 s past the ring — set tmax back when it came from this run.
- tests/sims/fy1-6.json (last case) — both clicks can come before any frame, so t = 0 satisfies the assertion without testing the rounding — let the fall run about 0,7 s before the second click and require t > 0.
- lesson.md "Massa ei vaikuta putoamiseen" — "koetulos, jonka tutkit itse": the student explores a model, which Koe 2's feedback says proves nothing — e.g. "johon tutustut simulaation mallissa".

## Checked
- Checked against fi (dfc4ceaf4b44622a): every number in lesson.md, inquiry.json and the exit ticket compared by script, no difference; same keys, correct options and answers; conditions and simulation texts read in targeted passages, claims the same.
- Numbers recomputed with own formulas: 14,715 m/s and 52,97 km/h; 11,1 m/s; 3,058 s; Moon 4,86 m/s and ratio 6,06; retrieval 1,08 m/s; figure distances 4,9, 14,7 and 24,5 m.
- Air model: v_T tanh(gt/v_T) with 0,20 m and 0,47 gives 13,8 m/s (1,0 kg, 1,5 s), 10,5 m/s (0,1 kg, 4 s), 37,5 m/s (10 kg, 4 s), as the texts say.
- Pause in the browser at two instants: t = 0,7 s and 2,0 s, v = 6,867 and 19,62 m/s, v : t = 9,81 m/s² in the readout; the locked clock's stop is not passed.
- Experiments: each isolates its varied parameter; rows are recorded from simState, not from the slider.
- Test diff from c7e0cf7: all 36 old assertions unchanged, one added; nothing was weakened.
- Choices: one correct option each, distractors wrong, feedback physics right; mistake values match their described errors.
- Conditions stated: no air resistance, start from rest, same shape, size and speed for the mass effect in air.
- Free-fall picture's new offset: balls, ruler and labels agree in the 390 px capture (fi).
