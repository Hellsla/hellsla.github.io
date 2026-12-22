VERDICT: PASS
CONTENT-HASH: 3d28316f761b3f87
SCOPE: delta added-exercise from 3c539493529e1ad9 base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- Only `fy3-6-L1-10` was added. It uses $Q = cm\Delta T$, and the solution states the no-change-of-state condition (guardrail). The given $c = 4.182\,\text{kJ/(kg}\cdot\text{K)}$ is the MAFY value.
- Recomputed: $Q = 4182 \cdot 150 \cdot 28\,\text{J} = 1.756\cdot10^{7}\,\text{J}$, which gives $10^{7}\,\text{J}$. The extremes come to $1.20\cdot10^{7}\,\text{J}$ and $2.41\cdot10^{7}\,\text{J}$, both $10^{7}$.
- Distractors: $1.5\,\text{kg}$ gives $1.76\cdot10^{5}\,\text{J}$, $15\,\text{kg}$ gives $1.76\cdot10^{6}\,\text{J}$ and $\Delta T = 311\,\text{K}$ gives $1.95\cdot10^{8}\,\text{J}$. Each matches its stated error and decade, and exactly one option is correct.
- Reasonableness: $17.6\,\text{MJ} = 4.88\,\text{kWh}$, which a $3\,\text{kW}$ heater delivers in $1.6\,\text{h}$. This is correct.
- answers.py: the asserts match the solution's reference and extremes.
- The hash was the same at the start and the end.
