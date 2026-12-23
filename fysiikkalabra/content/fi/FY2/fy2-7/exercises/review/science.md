VERDICT: PASS
CONTENT-HASH: ede83c3e3b4e009a

## Blocking
None.

## Polish
- exercises.json fy2-7-L2-11, correct reason — carried: "Kun aika on tunteina, E = Pt antaa kilowattitunteja" also needs the power in kilowatts; the task gives it so. — "Kun teho on kilowatteina ja aika tunteina, …"
- exercises.json fy2-7-L2-11, 3600 J reason — carried: the feedback's "Tulo 4380 · 3600 J" refers to a product the option no longer shows; still right.
- solutions.md:385 fy2-7-L2-11 Järkevyys — "kymmeniä gigajouleja": the result is 16 GJ, range 7,9–28 GJ (C, outside this diff).

## Checked
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since c7cc54b.
- L3-04 recomputed: savings A 6000, B 3600, C 4500 kWh; 6.0 MWh : 0.80 = 7.5 MWh; the network's part 1.5 MWh = 20 % of 7.5 MWh. Task, solution and answers.py agree; the total 8.0 kW matches the table. The fixed loss share is stated as an assumption and its limit is said in the solution; "small" network makes 20 % plausible beside the lesson's 9.0 %.
- Answer check for L3-04: 7.5 is accepted; 6.0 (loss forgotten) and 4.8 (multiplied by 0.80) are rejected; 7.2 (20 % added to the house's saving) gets "close" and is not accepted.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
