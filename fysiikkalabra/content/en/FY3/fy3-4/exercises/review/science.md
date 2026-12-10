VERDICT: PASS
CONTENT-HASH: 665c64711341df5f
SCOPE: delta added-exercise from 6df7b6af9a2bf282 base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- Only `fy3-4-L2-09` was added. It uses $p = F/A$ with $F = pA$ and the force perpendicular to the horizontal palm. This is in scope (FY3 pressure).
- Recomputed: $F = 101\,325\,\text{Pa} \cdot 0.010\,\text{m}^2 = 1013\,\text{N}$, which gives $10^{3}\,\text{N}$. The extremes come to $665\,\text{N}$ and $1365\,\text{N}$, both $10^{3}$. The weight of $100\,\text{kg}$ is $981\,\text{N}$, so "about a hundred kilograms" is right.
- Distractors: an area of $10^{-4}\,\text{m}^2$ gives $10\,\text{N}$ ($10^{1}$), $1\,\text{m}^2$ gives $1.0\cdot10^{5}\,\text{N}$ and $p/A$ gives $1.0\cdot10^{7}$. Each feedback names its real error, and exactly one option is correct.
- Reasons: only $F = pA$ with $A = 0.01\,\text{m}^2$ is correct. The feedbacks for the other three are right.
- The explanation of why the palm is not crushed (equal pressure from below) is a fair simplification at this level (C).
- answers.py: the asserts match the solution's reference and extremes.
- The hash was the same at the start and the end.
