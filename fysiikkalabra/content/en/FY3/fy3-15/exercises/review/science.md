VERDICT: PASS
CONTENT-HASH: 1072f188a6e4ddb1

## Blocking

## Polish
- solutions.md:374 (fy3-15-L2-10, Principle) and exercises.json:322 (feedback of the "always rounded up" reason) — still "nearest power of ten", and 1.7 "closer to 1 than to 10", while the changed conclusion uses the limit 3. Same result, but two rules in one task (C) — use "the factor 1.7 is below 3" in all.
- exercises.json (fy3-15-L2-10, feedback of the correct option) — still argues closeness "both linearly and on a power-of-ten scale"; true for 1.7, but it is the rationale the solution dropped (C) — use the factor-3 reason.
- solutions.md:387 (fy3-15-L2-10) — "reading the heating value a tenth too small" can mean 10 % too small, which gives 1900 t, not $10^{4}\,\text{t}$ — "as a tenth of its value" (wording, unchanged text).

## Checked
- Delta: only the rationale sentence of fy3-15-L2-10 changed. The rest was not reviewed again.
- Recomputed: 200 MW/0.400 = 500 MW; 500 MW · 86 400 s/(25 MJ/kg) = 1.728·10^6 kg = 1728 t, 1.7 < 3 → 10^3 t = key and answers.py.
- The new rationale agrees with the correct reason's feedback ("between 10^3 t and 3·10^3 t"): the extremes are 1371 t and 2244 t.
- Wrong options under the rule: one hour 72 t → 10^2, H/10 1.73·10^4 t → 10^4, H/1000 1.73·10^6 t → 10^6; exactly one is correct.
- answers.py runs. The hash was the same at the start and the end.
