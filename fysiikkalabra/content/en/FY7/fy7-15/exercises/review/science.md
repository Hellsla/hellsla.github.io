VERDICT: PASS
CONTENT-HASH: 9b9032f321646b90

## Blocking

## Polish
- exercises.json:241 (L2-05, tolerance) — 0.015 accepts 309.3–318.7 lx, but the solution calls 309–319 lx a good answer, so both ends are refused — tolerance 0.016 (309.0–319.0; 322 stays outside); same in fi and fi-easy.
- solutions.md:211 (L2-06, Answer) — "three significant figures like the angles of the measured points": the angles and the share 40 % have two — give 51°, two figures, with 50.8° as the calculated value; same in fi and fi-easy.

## Checked
- Full review: all 22 numeric answers recomputed from the task texts with my own formulas; all agree with exercises.json and answers.py.
- All mistake values recomputed; each follows from the error its feedback names, and none lies inside a tolerance.
- Fits recomputed: L2-05 slope 313.9 lx, constant 6.9 lx; L2-08 slope 360.7 lx, constant 14.6 lx, 44.2°.
- L1-09: 100, 125, 150, 200, 240 W/m², order D, E, A, B, C. L1-06: exactly one correct option, distractors really wrong.
- L3-04: (1/8) sin² 2θ gives 30, 90, 120, 90, 30 W/m²; the table scatters around them. L3-05: 36.9°, 7.14 W/m², break-even tilt 33.2°.
- L3-02: Brewster's angle 36.9° is below the critical angle 48.8°.
- Malus only for polarised light, halving only for unpolarised; reflection partially polarised except at Brewster's angle; ideal films stated.
- Extension material (Malus, Brewster) is marked in every task; core tasks are qualitative or the halving.
- Figures fit, graph-task and polarisaattorit-ratkaisu looked at: points, line, curve and the vector lengths 1, 0.707, 0.5 are right; the last shows only in the solution.
- Numbers equal to the Finnish set (compared by script).
- Hash the same at the start and the end.
