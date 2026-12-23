VERDICT: PASS
CONTENT-HASH: d3b61ba9e4d7165b

## Blocking
None.

## Polish
- fy7-s3 c, rubric `conclusion`: the detail adds the 110 kV voltage drop, which part c does not ask for (carried over).
- fy7-s3 e: the force from effective currents is the time average; add "on average" (B, minor, carried over).
- fy7-s2 e: "felt most on an uphill" assumes full lamp power at low speed (B, minor, carried over).

## Checked
- Delta review: the diff changes four solution lines (s1 e, s1 common errors, s2 e, s3 d) and one rubric detail (s3 d).
- s2 e: F = 5.0 W : 5.236 m/s = 0.95493 N, so 0.9549 N is right and rounds to the answer 0.95 N (0.955 N invited 0.96 N). Same value as the Finnish set and answers.py.
- s1 e: the ratio 1.6627 : 1.8281 = 0.9095 ≈ 0.91 is only split into two formulas; the content is unchanged.
- s1, common errors: kilovolts not converted to volts makes the speed √1000 = 31.6 times too small, so "about 32 times" is right.
- s3 d: "long-distance transmission" now stands in both solution and rubric; the reason holds (5.5² = 30.25, 4538 mm², 7.6 cm, 612.6 t).
- Main numerical results of all five tasks recomputed from the task data with own formulas: they agree with the solutions.
- Numbers in solutions.md compared with the Finnish set by script: the only differences are decimal marks and label boxes in the fibre figure. Part points, answer values and tolerances in tasks.json are equal; criteria add up to the part points, 83 in all.
- practice.py check: OK. Hash d3b61ba9e4d7165b at the start and the end.
