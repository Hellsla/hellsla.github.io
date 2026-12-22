VERDICT: FAIL

Science review, round 2, TSC Lesson 7 · Engineering Lab I: Build (`jaksot/transatlantic/lessons/lesson-07.json`, commit 3383cada), 2026-12-10. The source matches the packet. I recomputed every number again in my own script, with my own formulas.

## Major

- **sol-ex5 Principle, A (wrong model, new in round 2).** "We also take $g$ as constant up to the height $R$, which is an approximation." That is not where $v^2=2gR$ comes from, and that is not an approximation. With $g$ held constant, $v^2=2gR$ would only lift the body to the height $R$, and the body would then fall back. The escape speed is exact for gravity that weakens as $1/r^2$: $v^2=2GM/R=2gR$, where $g$ is the surface value. A check with NASA values gives $\sqrt{2GM/R}=11.19\,\text{km/s}$, the same as the fact sheet. The sentence teaches a wrong picture and does not match Lesson 4 Ex 6, which uses $v=\sqrt{2gR}$ with no such condition. Fix: delete the sentence, or write "$v^2=2gR$ is the exact escape speed when $g$ is the surface value; air and the Earth's rotation are ignored." Only the constant acceleration in the barrel is an assumption.

## Minor

- None. The round-1 minors are fixed. ex5 (b) now gives $2.12\cdot10^{4}$ with three figures. The cancelling of the mass is now said to happen "already in $v^2=2gR$". The challenge ($3+3+2\,\text{min}$) now fits inside the $12\,\text{min}$ document step. With "if there is time, you swap", at least $4\,\text{min}$ are left for documenting, and that is the pedagogy reviewer's call.

## Checked

- **ex4 (c), the round-1 Major, is fixed.** $q\le(V/t-\ell)/n=(7.2-1.0)/3=2.067\,\text{L/day}$. The solution rounds down to $2.0\,\text{L/day}$ and says why. Check: $36/7.0=5.14\to5.1$ days $\ge5.0$, while $2.1$ would give $36/7.3=4.93\to4.9$ days. Both match. "At least $0.5\,\text{L/day}$ less" ($2.5-2.0$) is correct. (a) $36/7.5=4.8$ days. (b) $36/8.5=4.24\to4.2$ days.
- **ex5:** $a=gR/L=2.083\cdot10^{5}\to2.08\cdot10^{5}\,\text{m/s}^2$, $a/g=R/L=2.12\cdot10^{4}$, $L=R/10=637\,\text{km}$. $\sqrt{2gR}=11.18\,\text{km/s}$ agrees with NASA's $11.186$. The conditions are stated: start from rest, constant acceleration, air ignored. "About twenty thousand times" the weight is consistent with $2.12\cdot10^{4}$.
- **ex1:** $0.20\,\text{W}$, $50\,\text{h}$, $2.88\to2.9\,\text{Ah}$ (rounded up, which is safe for a "need" value). The 'three days, $72\,\text{h}$' wording agrees.
- **ex2:** $235\,\text{g}$, $15\,\text{g}$ ($6.0\,\%$), $265\,\text{g}$, camera at most $15\,\text{g}$.
- **ex3:** $71$, $16$, $53$, $2\,\text{min}$.
- **ex6:** 1 run against $9/10=90\,\%$. The claim stays within the conditions.
- **Exit ticket:** $1.5/0.030=50\,\text{h}$.
- **Time budgets:** $4+6$, $5+30+8+12=55$, $10+55+10=75$. The wrap-up is $7+3$. Figure 2 matches.
- **Safety:** at most $5\,\text{V}$, no mains, no soldering, no heating. The warm-part cause is correct.
- **Book Club table:** it makes no physics claims. The B2 and D1 data now come from the teacher, so no data is invented.
