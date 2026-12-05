VERDICT: PASS
CONTENT-HASH: 5cbc99f7f02aa13b
SCOPE: delta added-exercise from 727ccaa1d6c516da base 87104a4405f0

## Blocking

## Polish
- content/fi-easy/FY1/fy1-3/exercises/solutions.md:303 (fy1-3-L1-10) — the task uses $m = \rho V$, which the course teaches only in the chapter *Tiheys*; at level 1 "litra vettä on noin kilo" (yläkoulu) suffices, and the solution already says so in Järkevyys. Consider leading with that instead of the formula (C, no wrong picture).
- solutions.md:303 — a full bathtub often holds $200\ldots300\,\textsf{l}$; the upper end $250\,\textsf{l}$ is defensible, and even $300\,\textsf{l}$ gives $299\,\text{kg}$ (still $10^{2}$), so the answer is robust; optional: widen the range to $100\ldots300\,\textsf{l}$.

## Checked
- Recomputed in one script: $m = 998{,}2\,\text{kg/m}^3\cdot0{,}150\,\text{m}^3 = 149{,}7\,\text{kg}$, mantissa 1,5 → $10^{2}\,\text{kg}$ (R1 holds).
- R2: $100\ldots250\,\textsf{l}$ gives $100\ldots250\,\text{kg}$, all $10^{2}$.
- Exactly one correct option, matching `answer`.
- Distractors: $10^{0}$ = one litre, $10^{1}$ = one 10-litre bucket (15 buckets fill the tub: right), $10^{4}$ = litre-to-m³ slip ($150\,\textsf{l}$ read as $15\,\text{m}^3$ → $1{,}5\cdot10^{4}\,\text{kg}$: right); "$10\,\text{m}^3$ ≈ pieni uima-allas" fair.
- MAFY water density at $20\,{}^\circ\text{C}$ $998{,}2\,\text{kg/m}^3$ right; $1\,\textsf{l} = 10^{-3}\,\text{m}^3$ right.
- Solution complete: model, assumptions, conversion, symbolic formula, rough and exact calculation, rounding rule, range check; "usean aikuisen verran" fits $150\,\text{kg}$.
- Hash the same at start and end.
