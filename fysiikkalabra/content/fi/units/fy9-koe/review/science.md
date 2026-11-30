VERDICT: PASS
CONTENT-HASH: db55e2dc70beaed5

## Blocking
None.

## Polish
- s1 Hyväksytään myös (still there from rounds 1–3): it accepts $214\,\text{W}$ when the precision is justified by the a-part result. The limiting value is $18\,\text{N}$, so that reason is wrong, and the rubric detail asks for $210\,\text{W}$ with two figures. s3's $1{,}45\,\text{W}$ justified by $15{,}0\,\text{K}$ is a milder case of the same problem.
- s3 c: "kuten … ajassa $6{,}0\,\text{h}$". The task sets the time span ("kuuden tunnin kuluttua"), so it is exact (NOTES §2). The mass $0{,}50\,\text{kg}$ alone gives the two figures, and the result does not change.

## Checked
Round 4 (closing delta, commit e6d42d7e32): the only change is inquiry.json check-1's correct option, which now states "voima on pystyakselilla ja venymä vaaka-akselilla". With those axes the slope of $F(x)$ is $k$, so the round-3 B item is resolved. The option says force, so a load given as a mass must first be converted with $F = mg$, and the option is still correct in that case. The three distractors are still wrong (row-by-row average, a broken line read at one point, the slope from two adjacent rows), and their feedback and the correct option's feedback still fit. The check now agrees with the Kuvaajat section and with s2's axis convention.

Carried over from round 3 (hash 99a4776cf53e47e8), with no other content changed since:
- 72 numbers recomputed with my own formulas, all within the stated rounding: the time plan, the worked example, the slope figure, the hook and Tutki, pred-3 and pred-6, every number item and mistake value of the review test, check-2, s1 a–e, s2 (the fit $2{,}49\,\Omega/\text{m}$ and $0{,}41\,\Omega$; $\rho = 4{,}89\cdot 10^{-7}\,\Omega\cdot\text{m}$), s3 c and s4 b.
- answers.py and `practice.py check` agree: 61 points (15, 16, 14 and 16), and every part's criteria add up.
- Each law's stated conditions, the guardrail wording, systematic and random errors, exactly one correct option in every choice item, the significant figures, the FY1–FY8 scope, and that each rubric criterion asks only for what its task gives.

Unit hash db55e2dc70beaed5 (`units.py hash fy9-koe`) at start and end.
