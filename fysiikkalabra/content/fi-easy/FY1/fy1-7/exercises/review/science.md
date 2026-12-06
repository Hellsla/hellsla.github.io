VERDICT: PASS
CONTENT-HASH: f2076c060623a752

## Blocking

## Polish
- content/fi-easy/FY1/fy1-7/exercises/solutions.md:420 — the upper extreme is $1{,}29\cdot60\cdot3{,}5 = 271\,\text{kg}$ (answers.py comment says 271); "$180\ldots270\,\text{kg}$" is a harmless rounding, optionally "$180\ldots271\,\text{kg}$" or "noin $180\ldots270$".

## Checked
- Round-3 fix 1: exercises.json:132 now gives the density before the question; the question is last.
- Round-3 fix 2: the $10^{1}$ feedback (exercises.json:143) names a real slip (height $0{,}3\,\text{m}$, ten times too small): $V = 60\cdot0{,}3 = 18\,\text{m}^3$, $m = 1{,}29\cdot18 = 23{,}2\,\text{kg} = 2{,}3\cdot10^{1}\,\text{kg}$ → $10^{1}$; numbers right, and it mirrors the $10^{3}$ ($h = 30\,\text{m}$) distractor.
- Round-3 fix 3: solutions.md:410 says the density is given ("annettu; normaalipaine ja $0\,{}^\circ\text{C}$"), so the condition of $1{,}29\,\text{kg/m}^3$ is stated and the warmer-room value $1{,}226\,\text{kg/m}^3$ is noted (C-level, no effect on the power of ten).
- Recomputed in one script: reference $232\,\text{kg}$ (mantissa 2,3, R1 holds); extremes $h = 2{,}5\ldots3{,}5\,\text{m}$, $\rho = 1{,}2\ldots1{,}29$ → $180\ldots271\,\text{kg}$, all $10^{2}$ (R2 holds); ranges defensible.
- Distractors: $10^{1}$ → 23 kg, $10^{3}$ → $2{,}3\cdot10^{3}$ kg, $10^{5}$ (room of water) → $1{,}8\cdot10^{5}$ kg; each lands on its own power and names a distinct reasoning error.
- Exactly one correct option ($10^{2}$), matching `answer`.
- lessons/FY1/fy1-7/answers.py runs; its R1/R2 assertion matches my values.
- The new feedback is about the same length as the $10^{3}$ one, so it fits 360 px.
- Hash was the same at the start and the end.
