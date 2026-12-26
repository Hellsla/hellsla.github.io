VERDICT: PASS
CONTENT-HASH: 179665f3bd5537e8

## Blocking

## Polish
- content/en/FY4/fy4-7/exercises/solutions.md:166 (L2-05) — the printed row 0.241 J + 0.760 J gives 1.001 J, while the result 1.002 J comes from unrounded values — add "calculated with unrounded values", or show 0.2413 J + 0.7605 J.

## Checked
- L2-05, whole table recomputed from the task data: at 0.3 s 0.24134 + 0.76047 = 1.00181 J, so 1.002 J is the right rounding. All other rows agree.
- The seven table values add up to 7.062 J (unrounded 7.061 J); the mean is 1.009 J either way, answer 1.0 J.
- The largest deviation from the mean is 1.2 % (0.6 s), under the stated 1.5 %.
- Source sentence of the driving-speed task: wording only, no number or physics changed (the link was not opened).
- figures.json: "the first three quarters of the rise, 3/4 h" is right, since half the speed leaves a quarter of the kinetic energy; an opening illustration, not a task figure.
- answers.py run: L2-05 1.0 agrees. Captures not opened.
- Only the diff and the tasks it touches were judged; the rest stands on the previous PASS. Hash the same at the start and the end.
