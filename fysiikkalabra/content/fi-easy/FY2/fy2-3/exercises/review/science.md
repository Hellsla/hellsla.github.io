VERDICT: PASS
CONTENT-HASH: 3e723463eef7e068
SCOPE: delta added-exercise from c529e76089cfdaf1 base 16be6589b711

## Blocking

## Polish
- exercises.json:331 and solutions.md:382 (fy2-3-L2-09) — "noin yhden kirkkaan lampun teho" is ambiguous next to the lesson's table, where a lamp (LED) is 8 W. A student could read it as 10 W. — Write "noin vanhan $100\,\text{W}$:n hehkulampun teho" (C).

## Checked
- Hash 3e723463eef7e068 at the start and the end (`--exercises --lang fi-easy`).
- Delta only: fy2-3-L2-09 (new) in exercises.json, solutions.md and answers.py.
- Recomputed in one script with P = ΔE/Δt: 10 MJ / 86 400 s = 116 W, so the order of magnitude is 10^2 W. The 8 and 12 MJ extremes give 93 and 139 W, also 10^2.
- Distractors: mega read as kilo gives 0,12 W → 10^-1; a day taken as 10^6 s gives 10 W → 10^1; time in minutes gives 6,9·10^3 → 10^4. Exactly one option is correct, and each feedback is right.
- Reasons: 10^7 W = 10 MW, which is 10^5 lamps of 100 W; 1800 s gives 5,6·10^3 W; the product is 8,6·10^11 J·s. Exactly one reason is correct, and every feedback is physically right.
- The task states the assumption of an even use over the whole day, and the solution uses the same assumption. Level 2 fits: the task needs two conversions (MJ to J and a day to s).
