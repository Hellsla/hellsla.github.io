VERDICT: PASS
CONTENT-HASH: 6c4ef90044441b83

## Blocking

## Polish
- solutions.md (L3-04, Sijoitus): it still begins with $\tan\alpha_1 = \dots$ although Kaava ends in $\alpha_1 = \arctan(\dots)$ (carried).
- lessons/FY7/fy7-10/answers.py: the slope line `k = …` before L2-09 is computed but never used (carried).

## Checked
- Scope: the diff only, judged with the task texts it belongs to.
- All 24 common-mistake values recomputed from the task texts with my own formulas: each is the result of the error its feedback names, and none lies within 5 % of the right answer.
- L1-06 feedback: "Ilmasta lasiin vinosti tuleva valo taittuu aina" is right; the old general sentence was false beyond the critical angle.
- L2-07: $\Delta n = 0{,}0379$; tolerance $6\,\%$ accepts $0{,}038$ and the one-figure $0{,}04$, and still rejects the full range $0{,}0758$.
- L2-09: a reading error of $0{,}01$ at both points gives $\alpha_2$ from $21{,}7^\circ$ to $23{,}3^\circ$ at worst and about $\pm 0{,}5^\circ$ for independent errors, so "noin $0{,}5^\circ$" is right and $0{,}2^\circ$ was too small. Tolerance $4\,\%$ ($\pm 0{,}9^\circ$) covers it.
- L3-05: $15{,}64\,\text{mm}$ is the water layer alone, $37{,}13\,\text{mm}$ the straight ray.
- answers.py runs. Hash the same at the start and the end.
