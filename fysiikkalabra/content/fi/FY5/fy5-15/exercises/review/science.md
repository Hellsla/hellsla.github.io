VERDICT: PASS
CONTENT-HASH: cf1e75f3da25f7c9
SCOPE: delta added-exercise from 6e8c288a49a9ffda base 16be6589b711

## Blocking

## Polish
- exercises.json:363 (L2-10, reason "Pallon pinta-ala on $r^2$") — "Kerroin $4\pi \approx 12{,}6$ muuttaa tuloksen yli kymmenesosaan" says the wrong thing. Dividing by 12,6 makes the result less than a tenth (0,080 times). Write "alle kymmenesosaan" or "yli kymmenkertaisesti".

## Checked
- Hash cf1e75f3da25f7c9 at the start and the end. I judged only L2-10.
- Physics: $I = P/A$ with $A = 4\pi r^2$, solved symbolically before the numbers. The task states the conditions the lesson attaches to this formula: a point source, even spreading, no reflection and no absorption.
- Recomputed in one script:
  - $I = 7{,}96\cdot10^{-7}\,\text{W/m}^2$ (decade $10^{-6}$)
  - 12 m: 5,5·10⁻⁷ and 8 m: 1,24·10⁻⁶, the same decade
  - $L = 59{,}0\,\text{dB}$, a reasonable conversation level
- Distractors recomputed:
  - $r$ in cm: 8,0·10⁻¹¹ ($10^{-10}$)
  - $P/r^2 = 10^{-5}$
  - $P/1\,\text{m}^2 = 10^{-3}$
  - Each feedback names its error correctly. The "$10^{4}$ times too large area" for centimetres is right.
- Reasons: exactly one is correct ($P/(4\pi r^2)$, $r$ in metres). The feedback on "teho = intensiteetti" and on the unit choice is right.
- answers.py asserts match the reference and the extremes.
