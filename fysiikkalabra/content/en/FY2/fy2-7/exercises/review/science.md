VERDICT: PASS
CONTENT-HASH: f3cf541ae24f431e

## Blocking
None.

## Polish
- solutions.md:411 fy2-7-L2-11 Reasonableness — carried: "a year takes tens of gigajoules", but the result is 16 GJ (range 7.9–28 GJ). — "about ten to thirty gigajoules" (C).
- exercises.json fy2-7-L2-11, correct reason — "When the time is in hours, E = Pt gives kilowatt-hours" also needs the power in kilowatts; the task gives it so (C).

## Checked
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since 19a3d9d.
- L3-04 recomputed: savings A 6000, B 3600, C 4500 kWh; 6.0 MWh : 0.80 = 7.5 MWh; the network's part 1.5 MWh = 20 % of 7.5 MWh. Task, solution and answers.py agree; the total 8.0 kW matches the table. The fixed loss share is stated as an assumption and its limit is said in the solution; "small" network makes 20 % plausible beside the lesson's 9.0 %.
- Answer check for L3-04: 7.5 is accepted; 6.0 (loss forgotten) and 4.8 (multiplied by 0.80) are rejected; 7.2 (20 % added to the house's saving) gets "close" and is not accepted.
- L2-11, the four shortened reasons: exactly one is right. 0.5 kW · 3.2·10⁷ s = 1.6·10⁷ kJ, not joules; 5 kW gives 43 800 kWh = 1.6·10¹¹ J; 4380 · 3600 J = 1.6·10⁷ J. The feedback of each still fits.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
