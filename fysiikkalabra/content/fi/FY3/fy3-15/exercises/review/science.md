VERDICT: PASS
CONTENT-HASH: dc18938471607f39
SCOPE: delta added-exercise from b8da362cb104dafe base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- fy3-15-L2-10 uses the lesson's $\eta = P_\text{a}/P_\text{o}$, then $E = P_\text{o}t$ and $E = Hm$. The solution is symbolic first: $P_\text{o} = P_\text{s}/\eta$, then $m = P_\text{o}t/H$. Heating value is used as in the existing set (L2-03, L3-02), so the task stays inside FY3.
- Recomputed: $200\,\text{MW}/0{,}400 = 500\,\text{MW}$ and $500\,\text{MW}\cdot86\,400\,\text{s}/(25\,\text{MJ/kg}) = 1{,}728\cdot10^{6}\,\text{kg} = 1728\,\text{t}$, so the answer is $10^{3}\,\text{t}$.
- With extremes ($\eta = 0{,}35\ldots0{,}45$, $H = 22\ldots28\,\text{MJ/kg}$) the mass is $1371\ldots2244\,\text{t}$. It stays below $3\cdot10^{3}\,\text{t}$, as the correct reason says.
- Distractors recomputed, each really wrong and its feedback right:
  - one hour: $72\,\text{t}$
  - $H/10$: $1{,}7\cdot10^{4}\,\text{t}$
  - kJ for MJ: $1{,}7\cdot10^{6}\,\text{t}$, about $2\cdot10^{4}$ wagons
  - Exactly one option is correct.
- The wrong reasons were recomputed. Without $\eta$ the mass is $691\,\text{t}$: the same decade by chance, and the feedback says so rightly. $\eta P_\text{s}$ gives $276\,\text{t}$. Rounding always up is rightly rejected.
- The physics of the feedback is right: the waste heat is fuel energy too, and $\eta$ is the electrical share, not the fraction of coal burned. This matches the guardrail on efficiency.
- The Järkevyys holds: $20\,\text{kg/s}$, about $2\cdot10^{6}\,\text{kg}$ a day, and about 35 wagons of $50\,\text{t}$.
- answers.py: the asserts match my own decade computation.
- The hash was the same at the start and the end.
