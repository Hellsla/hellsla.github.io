VERDICT: PASS
CONTENT-HASH: dccbd87dc1a4a46f
SCOPE: delta added-exercise from a36991c6e4d21630 base a8afc1694213

## Blocking

## Polish
- content/fi/FY1/fy1-3/exercises/solutions.md (fy1-3-L1-10, Oletukset) — The "Tarkistus" sentence with the MAFY density $998{,}2\,\text{kg/m}^3$ brings density back into the solution, although the task now gives $1\,\text{kg}$ per litre. answers.py also still computes with $\rho$ instead of $1\,\text{kg/l}$. Both are harmless, since they give the same order of magnitude. Dropping the sentence would keep the solution inside this chapter.
- exercises.json:209 (L1-10) — "Yksi litra vettä painaa noin $1\,\text{kg}$" uses everyday wording for mass. "on massaltaan noin $1\,\text{kg}$" would match the question, which asks for "massa".

## Checked
- Round-1 blocking finding is fixed. The task gives the relation "1 litra ≈ 1 kg", and the solution works from $m = V\cdot1\,\text{kg/l}$ with no density. The task is now inside this chapter's scope.
- The $10^{0}$ and $10^{1}$ feedbacks now name the error: one litre, or one bucket, taken as the whole tub. Each computes the consequence (150 kg).
- Recomputed: $V = 150\,\textsf{l}$ gives $m = 150\,\text{kg} = 1{,}5\cdot10^{2}\,\text{kg}$, so $10^{2}$; R1 holds (mantissa 1,5). The extremes 100 l and 250 l give 100 kg and 250 kg, both $10^{2}$, and 300 l would also give $10^{2}$ (R2). answers.py runs and its assert holds.
- The $10^{4}$ distractor: $10\,\text{m}^3 = 10\,000\,\textsf{l}$ gives $10^{4}\,\text{kg}$, and $150\,\textsf{l} = 0{,}150\,\text{m}^3$. Both are right. The assumed range of 100…250 l for a full tub is defensible.
- Exactly one option is correct. Units and conversions are right.
- The 360 px layout passed in the deterministic checks.
