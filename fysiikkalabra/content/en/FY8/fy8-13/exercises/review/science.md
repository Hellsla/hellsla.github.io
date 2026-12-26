VERDICT: PASS
CONTENT-HASH: 325bf7cad34f98ef

## Blocking

## Polish
- exercises.json:103 (L1-09) — "a whole-body dose of 6.0 Gy is fatal to most people" holds without medical treatment — add "without treatment".
- solutions.md:126 (L2-02) — still "dose limit" where L3-05 and L3-06 now say "dose constraint" for the same kind of job-specific maximum — "dose constraint"; the task text could also call 100 µSv the maximum (carried over).

## Checked
- Delta review; earlier checks stand.
- New L1-09: E = 6.0 · 70 = 420 J, order 10³ J (4.2 is above √10); 60–80 kg gives 360–480 J, same order; the wrong options come from 0.086, 6.0 and 4.2·10⁵ as their feedback says; 0.0014 K is right. One correct option.
- New mistake values recomputed: 0.015, 30, 21.33, 30, 1.667, 0.667, 192, 10, 17.02 and 2.5; each comes from the error its feedback points at, and none gives the answer away.
- "Dose constraint" is the right term for a job-specific maximum; numbers and rounding in L3-05 (2.3 h) and L3-06 (4.0 h, 25 cm) unchanged and right.
- answers.py run: agrees with the answers.
- Hash the same at the start and the end.
