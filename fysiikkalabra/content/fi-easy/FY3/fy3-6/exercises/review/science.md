VERDICT: PASS
CONTENT-HASH: 1bcc3abff76007dc
SCOPE: delta added-exercise from d5eedf037682347f base 59cea5741c08

## Polish
- exercises.json:125 (fy3-6-L1-10, correct option's feedback) — with $c \approx 4\,\text{kJ/(kg·K)}$ the product is $1{,}7\cdot10^{7}\,\text{J}$, not $1{,}8\cdot10^{7}$ (that comes from $4{,}182$) — write "Kun $c = 4{,}182\ldots$" or "$\approx 1{,}7\cdot10^{7}$". Same order of magnitude, so not blocking.

## Blocking

## Checked
- Added fy3-6-L1-10 only (delta). The solution uses $Q = cm\Delta T$ and states its condition ("ei vaihda olomuotoa"). $\Delta T$ is taken in K from the Celsius difference, as the lesson says.
- I recomputed it in one script: $Q = 4182\cdot150\cdot28 = 1{,}756\cdot10^{7}\,\text{J}$ ($17\,564\,\text{kJ}$), so $10^{7}\,\text{J}$. The extremes give $1{,}20\cdot10^{7}$ and $2{,}41\cdot10^{7}\,\text{J}$, the same decade. This agrees with answers.py.
- Distractors: $1{,}5\,\text{kg}$ gives $1{,}8\cdot10^5$, $15\,\textsf{l}$ gives $1{,}8\cdot10^6$, and $\Delta T = 311\,\text{K}$ gives $1{,}95\cdot10^8$. Each falls on its option and its feedback names the real slip. Exactly one correct option.
- Järkevyys: $17{,}6\,\text{MJ} = 4{,}9\,\text{kWh}$, which a $3\,\text{kW}$ heater delivers in $1{,}6\,\text{h}$. Correct.
- The MAFY value $4{,}182$ is given in the task. The lesson's $4190$ is a P9 small difference, not a contradiction.
- The hash was the same at the start and the end.
