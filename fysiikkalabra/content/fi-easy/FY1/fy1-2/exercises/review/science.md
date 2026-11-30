VERDICT: PASS
CONTENT-HASH: f20af8155b99597a

## Blocking

## Polish
- solutions.md fy1-2-L1-02 Järkevyys — it still quotes $384\,400\,\text{km}$, while the task and the Annettu line now give $3{,}844\cdot10^{5}\,\text{km}$. It is the same number; use the new form.

## Checked
- I recomputed every changed answer in one script:
  - L1-02: 384,4 Mm.
  - L1-03: 2,35 × 0,80 = 1,88 → 1,9 m². Two figures from 0,80 m, with its trailing zero significant as the guardrails require. answers.py `round(…, 1)` gives 1,9.
  - L3-01: a) 63 247 → 63 250 AU; b) 0,225 %, about 1/445.
  - L3-02: a) 674,4; b) 674,4 s = 11,2 min.
  - L2-08: $10^{-4}\,\%$ against $2{,}5\cdot10^{-6}\,\%$, ratio 40.
- The changes match the Finnish delta in numbers, symbols and structure, and the Finnish delta passed in this round. Unlike the English set, the old c) text moved fully into Mallivastaus a).
- L1-02 now gives four significant figures explicitly. The conversion factor is exact, which is consistent with the lesson's rule on trailing zeros.
- L1-03 reasonableness: the bounds 1,6 and 1,92 m² bracket the result. It is a real check.
- L2-07: "tyhjän" makes the solution's assumption explicit.
- L2-08: the task now states the BIPM data the solution uses (1889 prototype, $h$ fixed in 2018 and explained as a constant of nature, median difference of about 25 µg). Removing c) and d) leaves a) and b) fully answered, and the self-assessment criteria ask only for what a) and b) ask.
- L3-01 b) and L3-02 b): the model answers compare in the same unit and reach the right conclusion. The answer fields stay on part a).
- answers.py: the new helper lines compute the b) values the solutions state.
