VERDICT: PASS
CONTENT-HASH: 8f03fd90c8b2d88d
SCOPE: delta added-exercise from 97cb48e5f93cd565 base 16be6589b711

## Blocking

## Polish
- solutions.md:413 (L2-10 Järkevyys) — "Kuu on massaltaan sadasosa Maasta" is off: the Moon's mass is about 1/81 of Earth's, or 1,2 %. Write "noin $\tfrac{1}{81}$" (then $\tfrac{1}{81}\cdot(\tfrac{1}{0{,}273})^2 \approx \tfrac{1}{6}$), or "runsas prosentti". The 1/6 argument still holds.
- exercises.json L2-10 — the set marks other tasks that compute the surface $g$ as "Syventävä tehtävä." (L1-03, L1-09, L2-02), because field strength is deepening content in the lesson. L2-10 reaches $g$ through $F = mg$ (core), so it fits without the label. Check that this is intended for consistency.

## Checked
- Hash 8f03fd90c8b2d88d at the start and the end. I judged only L2-10.
- Physics: the Moon is treated as spherically symmetric, as the task says. $F = \gamma Mm/R^2 = mg$, so the body's mass $m$ cancels and $g = \gamma M/R^2$. The solution is symbolic before the numbers, and the km→m conversion is right.
- Recomputed in one script:
  - $\gamma M = 4{,}903\cdot10^{12}\,\text{m}^3/\text{s}^2$
  - $g = 1{,}625\,\text{m/s}^2$, decade $10^0$
  - extremes 1,44 and 1,71 m/s², the same decade
- Distractors recomputed:
  - $R\times10$: 0,016 ($10^{-2}$)
  - $R/10$: 162 ($10^{2}$)
  - $R$ left unconverted: $1{,}6\cdot10^6$ ($10^6$)
  - Each feedback names its error correctly.
- Reasons: exactly one is correct ($g = \gamma M/R^2$, $m$ cancels). The others are wrong, and their feedback is right: the missing square, distance from the surface, and $F/M$ instead of $F/m$.
- answers.py asserts match the reference, the extremes and the distractor decades.
