VERDICT: PASS
CONTENT-HASH: 710147c4ac6ac8d3
SCOPE: delta added-exercise from 250da0413dc684b5 base 267855b7335a

## Blocking

## Polish
- exercises.json (fy3-8-L2-11, option $10^{1}\,\text{m}$) — the feedback says "The table's power", but the task gives $\alpha$ itself — say "The given coefficient's power".
- solutions.md (fy3-8-L2-11, Principle) — the formula gives the free expansion; a real line is jointed or restrained (a C simplification) — optionally add "if the rails are free to expand".
- exercises.json (fy3-8-L3-04, a)) — the solution gives the safe lower limit $14\,\text{mm}$, but the check (`answer` 13.2, `tolerance` 0.03) rejects 14 and accepts 13 — widen the tolerance or ask for the computed value $g_\text{min}$.
- solutions.md (fy3-8-L3-03, Formula) — a last row $= (\gamma_\text{petrol} - 3\alpha_\text{steel})V_0\Delta T$ would take the simplification all the way.

## Checked
- Delta: fy3-8-L2-11 only, the task's order-of-magnitude rule and the solution's mental estimate.
- The rule in the task (factor over 3, next larger power) is the one the solution and the correct option's feedback use.
- Mental estimate: $\alpha = 1.2\cdot10^{-5}$ goes to $10^{-5}$, $l_0$ is $10^{3}$, and $4\cdot10^{1}$ goes to $10^{2}$ since $4 > 3$. The product is $10^{0}\,\text{m}$. The old tenfold rounding error is gone, and "the more exact calculation confirms" is true.
- Exact calculation recomputed: $12\cdot10^{-6}\cdot1000\cdot40 = 0.48\,\text{m} = 4.8\cdot10^{-1}\,\text{m}$, factor over 3, so $10^{0}\,\text{m}$, the keyed answer.
- Reasonableness: $30$ and $50\,\text{K}$ give $0.36$ and $0.60\,\text{m}$; the factors $3.6$ and $6.0$ are both over 3, so $10^{0}\,\text{m}$ throughout. $1.2\,\text{cm}$ per kelvin is "about 1 cm".
- Distractors under the same rule: $0.012\,\text{m}$ gives $10^{-2}$, $0.048\,\text{m}$ gives $10^{-1}$, $4.8\,\text{m}$ gives $10^{1}$. Each slip lands on its own option; one option and one reason are correct.
- The 313 K reason gives $3.76\,\text{m}$, about $3.8\,\text{m}$, as its feedback says.
- The law's condition holds: $40\,\text{K}$ is under about $100\,\text{K}$.
- answers.py: its decade check agrees with my own computation.
- The hash was the same at the start and the end.
