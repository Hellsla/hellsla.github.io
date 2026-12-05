VERDICT: FAIL
CONTENT-HASH: 521f6494450d00c3

## Blocking
- content/fi/FY1/fy1-3/exercises/exercises.json:113 and solutions.md:300–301 (fy1-3-L1-10) — scope: the level-1 task needs density and $m = \rho V$ (the solution's Periaate, Kaava and Mallivastaus, and the $10^{0}$ feedback with $0{,}998\,\text{kg/l}$). This lesson does not teach it; it comes in the later chapter *Tiheys*. The task text does not give the relation either. — Give it in the task ("litra vettä on massaltaan noin $1\,\text{kg}$") and base the solution on $m \approx V\cdot1\,\text{kg/l}$. Otherwise move the task to the *Tiheys* chapter.

## Polish
- exercises.json (L1-10, options $10^{0}$ and $10^{1}$) — the feedbacks name a quantity (one bottle, one bucket) but no reasoning error. Plan rule: name the step that went wrong. The $10^{4}$ feedback (litres converted wrongly) is a good model.
- solutions.md (L1-10, Oletukset) — the upper limit 250 l gives mantissa 2,50, right at the edge. A large full tub of 300 l still gives 2,995 → $10^{2}$, so R2 holds. You could widen the range to 300 l and say so.

## Checked
- Recomputed: $m = 998{,}2\,\text{kg/m}^3 \cdot 0{,}150\,\text{m}^3 = 149{,}7\,\text{kg}$ → $10^{2}$. The extremes 100 l and 250 l give 99,8 kg and 249,6 kg, both $10^{2}$ (R2). The mantissa 1,5 satisfies R1. answers.py runs and its asserts hold.
- The $10^{4}$ distractor: $150\,\textsf{l} \to 15\,\text{m}^3$ gives $1{,}5\cdot10^{4}$ kg, which is right. $10^{4}$ kg needs about $10\,\text{m}^3$, which is right.
- Exactly one option is correct. Every unit and conversion is right ($1\,\textsf{l} = 10^{-3}\,\text{m}^3$). The MAFY value 998,2 kg/m³ at 20 °C is right.
- Layout at 360 px passed in the deterministic checks.
- The hash was 521f6494450d00c3 at the start and at the end.
