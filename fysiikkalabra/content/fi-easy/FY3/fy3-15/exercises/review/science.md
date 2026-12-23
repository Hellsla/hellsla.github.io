VERDICT: PASS
CONTENT-HASH: 6b3bf19a1ccfff6f
SCOPE: delta added-exercise from a14dcf70d249d4ff base 267855b7335a

## Blocking

## Polish
- solutions.md:332 (fy3-15-L2-10, Principle) and exercises.json:322 (feedback of the "always rounded up" reason) — still "nearest power of ten", and 1.7 "closer to 1 than to 10", while the changed conclusion uses the limit 3. Same result, but two rules in one task (C) — use "the factor 1.7 is below 3" in all.
- exercises.json (fy3-15-L2-10, feedback of the correct option) — still argues closeness "both linearly and on a power-of-ten scale"; true for 1.7, but it is the rationale the solution dropped (C) — use the factor-3 reason.
- solutions.md:274 (fy3-15-L3-04, Kaava) — $0{,}560$ stands as a number in the symbolic chain — name the heat share, for example $\eta_\text{k,B}$ (unchanged text).
- solutions.md:48–52 (fy3-15-L1-04) — $P_\text{o}$ means the stage's input power in the Kaava but the fuel power in the figure — $P_\text{h} = P_1 - P_2$ avoids the clash (unchanged text).

## Checked
- Reviewed the added exercise fy3-15-L2-10 in full, with its changed rationale sentence; the other exercises are unchanged and were not reviewed again.
- Recomputed: 200 MW/0.400 = 500 MW; 500 MW · 86 400 s/(25 MJ/kg) = 1.728·10^6 kg = 1728 t, 1.7 < 3 → 10^3 t = key and answers.py.
- The new rationale agrees with the correct reason's feedback ("between 10^3 t and 3·10^3 t"): the extremes are 1371 t and 2244 t.
- Wrong options under the rule: one hour 72 t → 10^2, H/10 1.73·10^4 t → 10^4, H/1000 1.73·10^6 t → 10^6; exactly one is correct.
- Reasons: without η 691 t (→ 10^3 by chance, said so), multiplied by η 276 t; exactly one reason is correct, and efficiency is the electrical share of the fuel energy.
- The solution is symbolic first ($P_\text{o} = P_\text{s}/\eta$, $m = P_\text{o}t/H$) and inside FY3; the unit, tolerance and data (H = 25 MJ/kg, η = 0.400) are realistic.
- Reasonableness: 20 kg/s · 10^5 s = 2·10^6 kg and 1728/50 ≈ 35 wagons; 10^6 t is 20 000 wagons.
- answers.py runs. The hash was the same at the start and the end.
