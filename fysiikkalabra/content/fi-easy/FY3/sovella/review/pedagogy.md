VERDICT: PASS
CONTENT-HASH: 670327df0dfafa55

## Blocking
None.

## Polish
- fy3-s2, first added sentence (carried over): the alternative r also enters part c, but only the d tick is named.
- fy3-s1 b (carried over): slopes 0.8-0.9 K/min accepted, powers only 220-250 W.
- Units tick (carried over): unclear whether a wrong value with a correct unit counts.
- fy3-s2 d: the solution now shows m_h/m = 0,032, but `answer.value` in tasks.json is still 0,031. Both fall within the tolerance; aligning it would keep the numbers consistent.

## Checked
- Delta since the last PASS: one number in the fy3-s2 d substitution row of solutions.md, now 0.032 (4190 · 17 / 2.26e6 = 0.0315, as answers.py gives). It corrects the value a student compares their own result with.
- The answer (about 3 %), reasonableness check, rubric, demand level and tasks are unaffected. Unchanged content rests on the last PASS; captures and coverage file not re-reviewed.
