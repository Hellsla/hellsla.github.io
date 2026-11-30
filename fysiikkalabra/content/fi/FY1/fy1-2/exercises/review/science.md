VERDICT: PASS
CONTENT-HASH: fdc4534bb9bedf34

## Blocking

## Polish
- solutions.md fy1-2-L1-02 Järkevyys — it still writes the given value as $384\,400\,\text{km}$, but the task and the Annettu line now give $3{,}844\cdot10^{5}\,\text{km}$. It is the same number; write the check in the new form for consistency.

## Checked
- I recomputed every changed answer in one script:
  - L1-02: 384,4 Mm.
  - L1-03: 2,35 × 0,80 = 1,88 → 1,9 m². Two figures from 0,80 m, with its trailing zero significant as the guardrails require. The answers.py `round(…, 1)` gives 1,9.
  - L3-01: a) 63 247 → 63 250 AU; b) 142/63 247 = 0,225 % ≈ 1/445.
  - L3-02: a) 674,4; b) 674,4 s = 11,2 min, about 11 times the claimed minute.
  - L2-08: 1 mg/1 kg = $10^{-4}\,\%$, 25 µg = $2{,}5\cdot10^{-6}\,\%$, ratio 40.
- L1-02 now gives four significant figures explicitly. The answer and its justification (an exact conversion factor, no rounding) are consistent with the lesson's rule on trailing zeros.
- L1-03 reasonableness check: the bounds 1,6 and 1,92 m² bracket 1,9 m². It is a real check.
- L2-07: "tyhjän" makes the assumption the solution uses explicit (the whole 12 l is filled). Nothing numeric changed.
- L2-08: the task now states the BIPM facts that the solution's Annettu already used (1889 prototype, 2018 definition via fixed $h$, median difference about 25 µg). Moving old c) into a) and dropping d) leaves every remaining part fully answered. The self-assessment criteria ask only for what a) and b) ask.
- L3-01 b) and L3-02 b): the model answers compare in the same unit and draw the right conclusion. The criteria match the task. The answer fields still take part a).
- answers.py: the new helper lines compute the b) numbers stated in the solutions.
- The hash was fdc4534bb9bedf34 at the start and at the end.
