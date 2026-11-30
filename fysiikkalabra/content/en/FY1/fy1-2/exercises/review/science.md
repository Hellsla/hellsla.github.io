VERDICT: PASS
CONTENT-HASH: 0b184e13bc3c944c

## Blocking

## Polish
- solutions.md fy1-2-L2-08 (the paragraph after "Model answer b)", "When the kilogram is based on the Planck constant, any well enough equipped laboratory…") — this paragraph belonged to the old c). The Finnish version moved it into a) with its sibling; here it was left inside the b) model answer. It is true, but a) now lacks it and b) carries text that b) does not ask for. Move it into Model answer a) after "A constant of nature is the same everywhere…".
- solutions.md fy1-2-L1-02 Reasonableness — it still quotes $384\,400\,\text{km}$, while the task now gives $3.844\cdot10^{5}\,\text{km}$. It is the same number; use the new form.

## Checked
- I recomputed every changed answer in one script:
  - L1-02: 384.4 Mm.
  - L1-03: 2.35 × 0.80 = 1.88 → 1.9 m². Two figures from 0.80 m, with its trailing zero significant as the guardrails require. answers.py `round(…, 1)` gives 1.9.
  - L3-01: a) 63 247 → 63 250 AU; b) 0.225 %, about 1 part in 445.
  - L3-02: a) 674.4; b) 674.4 s = 11.2 min.
  - L2-08: $10^{-4}\,\%$ against $2.5\cdot10^{-6}\,\%$, ratio 40.
- The numbers, symbols and structure of the changes match the Finnish delta, which I passed in this round.
- L1-02 now has four significant figures stated explicitly, and the conversion factor is treated as exact. This is consistent with the lesson's rule on trailing zeros.
- L1-03 reasonableness: the bounds 1.6 and 1.92 m² bracket the result. It is a real check.
- L2-07: "empty" makes explicit the assumption the solution uses.
- L2-08: the task now states the BIPM data the solution uses (1889 prototype, $h$ fixed in 2018, median difference of about 25 µg). Removing c) and d) leaves a) and b) fully answered, and the self-assessment criteria ask only for what a) and b) ask.
- L3-01 b) and L3-02 b): the model answers compare in the same unit and reach the right conclusion. The answer fields stay on part a).
- answers.py: the new helper lines compute the b) values the solutions state.
- The hash (--lang en --exercises) was 0b184e13bc3c944c at the start and at the end.
