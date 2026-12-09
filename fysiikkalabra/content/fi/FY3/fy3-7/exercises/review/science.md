VERDICT: PASS
CONTENT-HASH: 0fe4c4cbb3eecf9b
SCOPE: delta added-exercise from 8bb8903fbb269fb9 base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- fy3-7-L1-10: $Q = sm$ is the right law. The ice is already at $0\,{}^\circ\text{C}$, so it needs no warming term. The Periaate says that the temperature does not change during melting.
- Recomputed: $333\,\text{kJ/kg}\cdot2{,}0\,\text{kg} = 6{,}66\cdot10^{5}\,\text{J}$. The mantissa is above 3, so the order of magnitude is $10^{6}\,\text{J}$.
- With bags of $1{,}5\ldots3{,}0\,\text{kg}$ the heat is $5{,}0\cdot10^{5}\ldots1{,}0\cdot10^{6}\,\text{J}$, the same decade.
- Distractors recomputed, each really wrong and its feedback right:
  - J/kg read for kJ/kg gives $666\,\text{J}$, about $10^{3}\,\text{J}$
  - $s/m$ gives $1{,}7\cdot10^{5}$, about $10^{5}$
  - $r$ in place of $s$ gives $4{,}5\cdot10^{6}\,\text{J}$, about $10^{7}\,\text{J}$
  - Exactly one option is correct.
- The Järkevyys is right: the same energy warms $2{,}0\,\text{kg}$ of water by $79\,\text{K} \approx 80\,\text{K}$. This agrees with the lesson's "melting equals warming 0 → 80 °C".
- MAFY's 333 kJ/kg against the lesson's 334 kJ/kg is a P9 small difference.
- answers.py: the asserts match my own decade computation.
- The hash was the same at the start and the end.
