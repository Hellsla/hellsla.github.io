VERDICT: PASS
CONTENT-HASH: 3b01f951d4bbbae1
SCOPE: delta added-exercise from f349fa81cb155b7b base 7c23a78e2fbb

## Blocking

## Polish
- exercises.json (fy3-7-L1-10, option $10^{5}$ feedback) — $Q = s : m$ uses the Finnish division colon in English text — write $Q = s/m$.

## Checked
- Only `fy3-7-L1-10` was added. It uses $Q = sm$ for ice already at $0\,{}^\circ\text{C}$, and the solution states that no warming is needed. The MAFY value $s = 333\,\text{kJ/kg}$ differs from the lesson's $334\,\text{kJ/kg}$, a small P9 difference and not a contradiction.
- Recomputed: $Q = 333\,\text{kJ/kg} \cdot 2.0\,\text{kg} = 6.66\cdot10^{5}\,\text{J}$, which gives $10^{6}\,\text{J}$ (mantissa above $3$). The extremes for $1.5\ldots3.0\,\text{kg}$ come to $5.0\cdot10^{5}$ and $9.99\cdot10^{5}\,\text{J}$, both $10^{6}$.
- Distractors: $666\,\text{J}$ gives $10^{3}$, $s/m = 1.7\cdot10^{5}\,\text{J}$ gives $10^{5}$ and $rm = 4.5\cdot10^{6}\,\text{J}$ gives $10^{7}$. Each feedback is right, and exactly one option is correct.
- Reasonableness: $\Delta T = 666/(4.19\cdot2.0) = 79.5\,\text{K} \approx 80\,\text{K}$. This is correct.
- answers.py: the asserts match the solution.
- The hash was the same at the start and the end.
