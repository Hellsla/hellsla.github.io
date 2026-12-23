VERDICT: PASS
CONTENT-HASH: 2aa110f108dea723

## Blocking

## Polish
- content/en/FY5/fy5-2/figures.json — the figures of L1-01, L2-01 and L2-08 (exercises.json:5, 119, 264; ex-sorkkarauta, ex-lankku, ex-purkki) have no English: the page shows "naula", "tukipiste" and "lankku 160 N", and the accessible descriptions are Finnish — add the translations. The tasks' texts give every value, so the tasks can be solved; major for the visual and language review.
- content/en/FY5/fy5-2/exercises/exercises.json:112 — L1-08, mistake 0.8: a student who measures from the right end also gets 2.4 m − 1.6 m = 0.8 m, but the feedback speaks only of the plank's mass — add "and which end do you measure from?".
- lessons/FY5/fy5-2/answers.py:49 — the L3-04 comment still ends "-> 4,6 m"; the solution now gives 4.5 m (rounded down) — update the comment.

## Checked
- Judged the diff only: the `mistakes` of thirteen tasks, L2-05 b, the L2-08 option wording, L3-04 and the three figures.
- Every mistake value recomputed from its wrong model; all agree and are the same as in the Finnish set (6.667; 0.3333; 1860, 413.3; 117.7, 6; 0.2, 0.4; 2; 0.8; 147.2, 122.6; 327, 457.8; 6.34, 23.96; 392.4, 96.25; 141.3; 157, 98.1, 113.3).
- Each feedback fits its value; none lies within 5 % of the right answer.
- L2-05 b: "decreases linearly" is right; the old "in direct proportion" was wrong, because N₁ has a constant term.
- L3-04: own model gives 4.5753 m, rounded down to 4.5 m as an upper limit; the key 4.575 with 2 % accepts both 4.5 and 4.6. μ₀ is used throughout, no plain μ left.
- L2-08: "There is no error in the calculation" keeps its meaning; line 2 is still the only wrong line.
- Figures opened on the English page: numbers, decimal points and scale agree with the tasks; no asked force shown.
- Hash the same at the start and the end.
