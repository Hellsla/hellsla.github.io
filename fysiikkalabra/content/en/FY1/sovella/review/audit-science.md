VERDICT: PASS
CONTENT-HASH: a1fd4fb919e5e1bf

## Blocking
None.

## Polish
- fy1-s2, Hyväksytään myös: with the standard error of the mean, "the difference is smaller than the uncertainty" holds against the combined uncertainty of the difference (0.04 s), but not against each mean's own (0.031 s and 0.025 s). Part b says it better: "the difference is not clearly larger than the uncertainty". Use the same words.
- fy1-s1 d, criterion 1 names the interval 0.4–2.0 s only, while part b also accepts a fit from 0.6 s. Add "or 0.6–2.0 s".
- fy1-s1 b, Reading the graph: "not measurement points" may puzzle, because the points read, (0.6 s; 0.32 m) and (2.0 s; 1.44 m), are within 1 mm of the measurements. Better: "They are read from the line, not taken from the table."
- fy1-s2, Yleisiä virheitä: the length of the ramp is given as something that is no weakness, but a short ramp does make the relative timing error larger. A clearer example would be the colour of the balls.

## Checked
- Read the whole packet, lines 1–350 and 346–516 (last line), and docs/physics-guardrails.md.
- Hash the same at the start and the end.
- Recomputed in an own script from the task data. s1: read slope 0.80 m/s; least squares 0.7998 m/s (t ≥ 0.4 s) and 0.7993 m/s (t ≥ 0.6 s); constant term −0.16 m; 7.83 m at 10 s; largest deviation 1.9 mm, under one pixel; a line through all points has slope 0.756 m/s, so "too small" is right; ramp data fit constant acceleration (1.95–1.97 m/s²) with an end speed of 0.79 m/s. s2: 2.37 s and 2.40 s, ±0.08 s and ±0.07 s, difference 0.03 s; standard errors 0.031 s and 0.025 s. All agree with the solutions and answers.py.
- Physics: same-sized solid balls, no dependence on mass; overlap is worded as "cannot be shown", not as equality; half the range is called an estimate of scatter.
- Rubrics: points add up (12, 15, 14); criteria match the tasks; other methods and other valid weaknesses are accepted.
- Scope: FY1 only. Data and lab report are marked as made up.
- Figure: coordinates and labels in figures.py and the English text checked from the code, not from a rendered image.
