VERDICT: PASS
CONTENT-HASH: 111e9a91246aeeb8
SCOPE: delta added-exercise from 8a6cb054cb3121bc base 16be6589b711
Mode: delta (added exercise fy5-5-L2-10, order-of-magnitude task)
Round 2

## Blocking
(none)

## Polish
- content/en/FY5/fy5-5/exercises/solutions.md (fy5-5-L2-10, Reasonableness) — "the Moon has a hundredth of the mass of the Earth": the real ratio is about 1/81. With 1/100 and 1/4 the check gives 0.16, which is consistent, but "about an eightieth of the mass" would be more accurate — optional.

## Checked
- Law and condition: $g = \gamma M/R^2$ from $F = \gamma Mm/R^2 = mg$. The task states spherical symmetry, so it is right to measure the distance from the centre. The mass $m$ cancels. This is within the slot's goals (gravitational field strength).
- My own recomputation: $\gamma M = 4.903\cdot10^{12}\,\text{m}^3/\text{s}^2$ and $g = 1.625\,\text{m/s}^2$, which is $10^{0}$ (mantissa below 3). The solution's 1.62 and the MAFY value 1.622 agree.
- Head estimate: $7\cdot10^{-11}\cdot7\cdot10^{22}/3\cdot10^{12} \approx 1.6$. $R^2 = 3.02\cdot10^{12}\,\text{m}^2$ is correct.
- Range: $M = 7.0\ldots7.4\cdot10^{22}$ and $R = 1.7\ldots1.8\cdot10^{6}$ give $1.44\ldots1.71\,\text{m/s}^2$, the same decade. This matches answers.py's asserts.
- Distractors recomputed: $R\times10$ gives $0.0162$ ($10^{-2}$), $R/10$ gives $162$ ($10^{2}$), and an unconverted $R$ gives $1.62\cdot10^{6}$ ($10^{6}$). Each feedback names its error correctly and gives the right number. Exactly one choice is correct.
- Reasons: exactly one is correct ($\gamma M/R^2$, mass cancels). The $1/R$ feedback (off by about $R \approx 10^6$), the surface-gap feedback (centre-to-centre distance) and the $F/M$ feedback (Newton II applies to the accelerating body) are all physically right.
- The solution is complete: what is asked, the principle with its reason, symbols first, the km→m conversion, the substitution with units, the decade rule, and a real reasonableness check against the Earth.
- The hash is the same at the start and the end.
