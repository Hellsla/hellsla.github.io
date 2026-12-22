VERDICT: PASS
CONTENT-HASH: 14f5146eee0f8646

## Blocking

## Polish
- content/fi-easy/FY1/fy1-6/exercises/solutions.md:99 — L3-01 solves to $\Delta v = g\,(t_1 - t_2)$, but the substitution goes back to $v_1$ and $v_2$ separately — substitute into the last symbolic form: $\Delta v = 9{,}81\,\text{m/s}^2 \cdot (2{,}0\,\text{s} - 1{,}5\,\text{s}) = 4{,}905\,\text{m/s}$.
- content/fi-easy/FY1/fy1-6/exercises/exercises.json (fy1-6-L1-09) — the task now needs $t = v/g$, a rearrangement like the level 2 task L2-01, but is still level 1 — a level question for pedagogy; the physics is right.

## Checked
- Delta review: only L1-09, L3-01 and their answers.py lines judged; figures in the diff are teacher-approved drawings, unchanged in physics.
- L1-09 recomputed from the task text: $4{,}0 / 1{,}622 = 2{,}466\,\text{s}$, equal to answers.py and exercises.json; $2{,}5\,\text{s}$ is $1{,}4\,\%$ off, inside the $4\,\%$ tolerance.
- L1-09 conditions stated (from rest, no air resistance); hint still fits; check $1{,}622 \cdot 2{,}5 \approx 4{,}1\,\text{m/s}$ agrees with "noin $4\,\text{m/s}$".
- L3-01 recomputed with own model: $g\,(t + 0{,}50\,\text{s}) - g\,t = 4{,}905\,\text{m/s}$ at $t = 0$; $1{,}5$; $3$ and $10\,\text{s}$, so "ero ei muutu" is right while both fall; $4{,}9$ is inside the $2\,\%$ tolerance.
- L3-01: vacuum and rest stated for both balls, mass independence right, sign $v_1 - v_2 > 0$ (the lighter has fallen longer), both questions answered.
- Both solutions: symbols before numbers, two significant figures justified by the data, units and notation as in the brief, inside FY1 scope.
- The other numeric answers in exercises.json still equal answers.py; they are unchanged since the passed version.
- Hash (`--lang fi-easy`) the same at start and end.
