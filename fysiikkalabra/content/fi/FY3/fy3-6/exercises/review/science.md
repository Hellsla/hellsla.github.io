VERDICT: PASS
CONTENT-HASH: 4ad3f525c5c3781f
SCOPE: delta added-exercise from 093bce03ecb85ed2 base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- fy3-6-L1-10: $Q = cm\Delta T$ is used with water that does not change state. The Periaate states that condition, as the guardrail asks. $\Delta T$ is the celsius difference, $28\,\text{K}$.
- Recomputed: $4182\cdot150\cdot28 = 1{,}756\cdot10^{7}\,\text{J}$, which is the decade $10^{7}$. The extremes ($120\,\textsf{l}$ and $24\,\text{K}$; $180\,\textsf{l}$ and $32\,\text{K}$) give $1{,}20\cdot10^{7}$ and $2{,}41\cdot10^{7}\,\text{J}$, so the decade stays the same.
- Distractors recomputed, each really wrong, with its error named correctly:
  - $1{,}5\,\text{kg}$ gives $1{,}8\cdot10^{5}\,\text{J}$
  - $15\,\textsf{l}$ gives $1{,}8\cdot10^{6}\,\text{J}$
  - using $311\,\text{K}$ as $\Delta T$ gives $1{,}95\cdot10^{8}\,\text{J}$
  - Exactly one option is correct.
- The Järkevyys holds: $17{,}6\,\text{MJ} = 4{,}9\,\text{kWh}$, and $3\,\text{kW}$ takes $1{,}6\,\text{h}$.
- The task gives $c = 4{,}182\,\text{kJ/(kg·K)}$ (MAFY) and the lesson uses 4190. That is a P9 small difference, not a contradiction.
- The litre-to-kilogram step is stated in the task.
- answers.py: the asserts match my own decade computation.
- The hash was the same at the start and the end.
