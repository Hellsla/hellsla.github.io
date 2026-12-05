VERDICT: PASS
CONTENT-HASH: c5690e27a9a498a3
SCOPE: delta added-exercise from 8089cada4c6aa661 base a8afc1694213

## Blocking

## Polish
- content/fi/FY1/fy1-6/exercises/exercises.json (fy1-6-L1-10) — the situation (a stone dropped from rest off a bridge into water, $v = gt$) is the worked example's own, with 2,0 s instead of 1,5 s. Exercises should not repeat the worked example. A different context (an apple, a well, a diver) would do.
- solutions.md:233 — "matka noin $20\,\text{m}$" uses $s = \tfrac12 g t^2$, which FY1 does not teach. Drop the bracket or write "korkealta sillalta".
- solutions.md (Oletukset) — the range for $t$ ($1{,}95\ldots2{,}05$ s) is so narrow that the R2 check says little. Fine, but a hand-timed range such as $1{,}8\ldots2{,}2$ s would be more honest and still gives $10^{1}$.

## Checked
- Recomputed: $v = 9{,}81 \cdot 2{,}0 = 19{,}6\,\text{m/s}$ → $10^{1}$. The extremes give 19,1 and 20,5 m/s, both $10^{1}$ (R2). The mantissa 1,96 satisfies R1. answers.py runs and its asserts hold.
- Each wrong option follows from a named error, and its number is right: $t/g = 0{,}20$ m/s → $10^{-1}$; $v \approx t$ (as if $g \approx 1\,\text{m/s}^2$) → $10^{0}$; cm/s read as m/s, $1962$ → $10^{3}$. Also right: $10^{3}\,\text{m/s} = 3600\,\text{km/h}$, faster than sound.
- Exactly one option is correct. The free-fall conditions (from rest, no air resistance) are stated in the task. Units right, and 19,6 m/s ≈ 71 km/h.
- Layout at 360 px passed in the deterministic checks.
- The hash was c5690e27a9a498a3 at the start and at the end.
