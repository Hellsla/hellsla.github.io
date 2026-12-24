VERDICT: PASS
CONTENT-HASH: 3b047ba552b99abf

## Blocking
None.

## Polish
- exercises/solutions.md (L3-04) — friction is f in the text and the figure, the course's symbol is F_μ — use one symbol.
- answers.py (L3-04) — the comment rounds 4,575 m to 4,6 m, the solution rightly rounds the upper limit down to 4,5 m — correct the comment.
- exercises.json (L3-05) — the 4 % band just accepts 55°, the plain midpoint of the interval, although interpolation (52,97°) is asked — 3 % would reject it.

## Checked
- The earlier Blocking item (L3-04 a) is fixed: the task now has the person above the midpoint, at the distance s from the foot, as the model diagram draws it; the text alternative puts the ladder's weight at the middle and the person's weight above it.
- All numeric answers recomputed in one script with my own formulas: all agree with the keys, answers.py and the solutions.
- Ladder diagram (code and a render without typeset labels): five forces; N up, f towards the wall, N_s away from the wall, both weights down at different points; no wall friction, as the task says.
- Its arrows balance at s = 3,5 m: f = N_s, below the limit 341 N; N equals the sum of the weights.
- L3-04 equations match the diagram's axes and names; s = 4,575 m; the band takes 4,5 and 4,6.
- L2-05: least-squares slope −202,4 N/m gives 61,9 kg. L2-07 mean 110,2 g.
- L2-08: row 2 is the only wrong one; right values 180 N and 20 N.
- L1-06: a force couple, sum of forces zero, moments in the same direction: exactly one correct option.
- Task figures (crowbar, plank, shelf, can, sign): the distances and angles in the code and text alternatives match the tasks; no answer given away.
- Hash the same at the start and the end.
