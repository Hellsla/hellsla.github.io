VERDICT: PASS
CONTENT-HASH: c20352cb9b8b18de
SCOPE: delta added-exercise from 5479add3843adb41 base 16be6589b711
Mode: delta (added exercise fy5-14-L1-11, order-of-magnitude task)
Round 2

## Blocking
(none)

## Polish
(none)

## Checked
- Law: $v = f\lambda$, so $\lambda = v/f$. The principle's reason (a wave travels one wavelength in one period) is right. This is the chapter's own relation and level 1 fits it (one formula, values given).
- My own recomputation: $343.4/2000 = 0.1717\,\text{m}$. The mantissa 1.7 is below 3, so the answer is $10^{-1}\,\text{m}$. This matches the answer and the solution.
- Range: $v = 331\ldots343.4\,\text{m/s}$ gives $0.1655\ldots0.1717\,\text{m}$, the same decade. This matches answers.py's asserts. The values 331 m/s at 0 °C and 343.4 m/s at 20 °C are right.
- Distractors recomputed: the period $T = 5.0\cdot10^{-4}\,\text{s}$ gives $10^{-3}$ (mantissa 5 rounds up), kHz read as $10^4$ gives $0.0172\,\text{m}$ ($10^{-2}$), and kilo forgotten gives $171.7\,\text{m}$ ($10^{2}$). Each feedback names its error correctly and gives the right number. Exactly one choice is correct.
- The head estimate $3\cdot10^2/2\cdot10^3 \approx 10^{-1}$ is valid.
- Reasonableness: 20 kHz gives $17\,\text{mm}$, a tenth of $17\,\text{cm}$, which is correct. Calling 2 kHz an audible tone is right.
- The solution is complete: what is asked, the principle, symbols first, the conversion, the substitution with units, the decade rule, and a check.
- The hash is the same at the start and the end.
