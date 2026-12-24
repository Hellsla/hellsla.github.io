VERDICT: PASS
CONTENT-HASH: b2a86a3554661773

## Blocking
None.

## Polish
- answers.py (L3-04) — the comment rounds 4,575 m to 4,6 m, the solution rightly rounds the upper limit down to 4.5 m — correct the comment.
- exercises.json (L3-05) — the 4 % band just accepts 55°, the plain midpoint of the interval, although interpolation (52.97°) is asked — 3 % would reject it.
- exercises.json (L3-02) — the feedback says "wire", the task and the figure "cable" — use one word.

## Checked
- All numeric answers recomputed in one script with my own formulas: all agree with the keys, answers.py and the solutions.
- Task and solution numbers equal the Finnish set's in a script comparison.
- L3-04 a: the person is above the middle of the ladder, at the distance s from the lower end, in the task, the diagram and its text alternative alike.
- Ladder diagram (code; labels of the English version): G_lad, G_pers, N, f and N_w, the same names as in the solution; f towards the wall, N_w away from it, no friction at the wall; the forces balance below the slipping limit.
- L3-04 equations match the diagram; s = 4.575 m; the band takes 4.5 and 4.6.
- L2-05: least-squares slope −202.4 N/m gives 61.9 kg. L2-07 mean 110.2 g.
- L2-08: line 2 is the only wrong one; right values 180 N and 20 N.
- L1-06: exactly one correct option; the feedback separates the two conditions of equilibrium.
- Task figures (crowbar, plank, shelf, can, sign): English labels and text alternatives give the tasks' values; no answer given away.
- Hash the same at the start and the end.
