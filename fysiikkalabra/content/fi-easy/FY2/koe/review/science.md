VERDICT: PASS
CONTENT-HASH: 104f4ac3e4355835

## Blocking
None.

## Polish
- Carried from the earlier reports, outside this delta (C): k6 d) criteria 2 (timing) and 6 (wind is not steady) lie close to each other; k4 e) "Ero on todellinen vain, jos ..."; k1 j) radiation balance terms.
- Carried: k4 e) criterion 2 is worded differently from fi ("cannot be sure"); physically equivalent.

## Checked
- Delta over the previous PASS (hash 7d85ecd026c769ee). The version before the edit gives exactly that hash, and the git diff of the exam folder and lessons/FY2/koe shows one change: the formula step of the solution of k2 b). "P = E/t ⇒ t = E/P" on one line is now two aligned lines without the arrow.
- Both equations are unchanged and correct: t = E/P follows from P = E/t. P is the power taken from the grid and E the energy taken from the grid, as the principle, the substitution and the criteria of k2 b) say.
- Recomputed from the task text with a separate script: battery 0.60 · 64 kWh = 38.4 kWh; grid 42.7 kWh; time 3.88 h (also from the rounded 42.7 kWh); 0.88 h ≈ 53 min; price 5.12 €; loss 4.3 kWh; 11 kW · 4 h = 44 kWh. All agree with the solution, the answer key and the rubric.
- Read: the diff, the solution of k2 a)–d) with its common mistakes, and the task text and criteria of k2 b). The other tasks were not judged again.
- Not checked: the rendered page (the change is one of layout; the visual reviewer judges it).
- `practice.py check FY2/koe`: OK, 7 tasks, 120 points.
