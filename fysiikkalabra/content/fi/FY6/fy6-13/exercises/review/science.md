VERDICT: PASS
CONTENT-HASH: 54f2758604c8c9f7
SCOPE: delta added-exercise from 330f0b13549100e6 base 7c23a78e2fbb

## Blocking

## Polish
- solutions.md:312 — the lower extreme ($90\,\mu\text{F}$, $270\,\text{V}$) gives $3{,}28\,\text{J}$. It rounds to $10^{1}$ by the rule, so R2 formally holds, but it lies inside the R1 band 2,5…3,5 that the rules keep away from the reference. The task is safe because both values are given. If the ranges are meant as defensible, $C = 100\ldots150\,\mu\text{F}$ and $U = 300\ldots330\,\text{V}$ (typical flash units) stay well above 3: $4{,}5\ldots8{,}2\,\text{J}$. This is optional.

## Checked
- Delta only: fy6-13-L1-11 (choices, solution, answers.py lines).
- Law: $W = \tfrac12 CU^2$, the brief's symbol $W$ and its MAFY formula name. Level 1, one formula.
- I recomputed it: $W = \tfrac12\cdot10^{-4}\,\text{F}\cdot(300\,\text{V})^2 = 4{,}5\,\text{J}$, decade 1. R1: the mantissa 4,5. R2: $3{,}28\ldots5{,}99\,\text{J}$, both decade 1.
- Wrong choices: no square gives $0{,}015\,\text{J}$ (−2). $10^{-5}\,\text{F}$ gives $0{,}45\,\text{J}$ (0; "kymmenen kertaa liian pieni" is right). µ read as m gives $0{,}1\,\text{F}$ and $4500\,\text{J}$ (4). A tonne lifted $4500 : (1000\cdot9{,}81) = 0{,}46\,\text{m}$, "noin puoli metriä", which is right.
- There is exactly one correct choice, and `answer` matches its text.
- Reasonableness check: an apple of 100 g lifted 1 m takes $0{,}98\,\text{J}$, so 4,5 J is "muutama omena", which is right. The solution is symbolic first and gives a rounding reason (4,5 > 3).
- answers.py's asserts match my values.
- Hash read at the start and at the end: the same.
