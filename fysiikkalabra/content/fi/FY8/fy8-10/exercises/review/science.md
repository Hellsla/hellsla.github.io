VERDICT: PASS
CONTENT-HASH: 55c4330c3abe0bbd
SCOPE: delta added-exercise from a6713c0322ee81f2 base 80871a5bf658

## Blocking

## Polish
- Carried over from earlier rounds: the answers.py:49 comment (216,6 → 214,7) and the wording of the L3-06 tolerance.

## Checked
- Round 3 delta: only `fy8-10-L2-10` was added. The round-2 Blocking item (the dust-particle comparison) is fixed. solutions.md:943 now compares $2\cdot10^{-8}\,\text{kg} = 20\,\mu\text{g}$ with a small sand grain.
- Checked the sand grain: a quartz grain 0,25–0,30 mm across has a mass of $2{,}2\ldots3{,}7\cdot10^{-8}\,\text{kg}$, so the comparison is right.
- The round-2 Polish item is fixed. The feedback of the $10^{-11}$ choice now uses $3{,}15\cdot10^{7}\,\text{s}$, the same value as the solution.
- Recomputed: $E = 60 \cdot 3{,}15\cdot10^{7} = 1{,}89\cdot10^{9}\,\text{J}$ and $m = 2{,}10\cdot10^{-8}\,\text{kg}$ (2,11·10⁻⁸ with 365 d). The range 55…65 W gives 1,93…2,28·10⁻⁸, the same decade, 10⁻⁸.
- Distractors recomputed. Wh taken as J gives $5{,}85\cdot10^{-12}$ (decade 10⁻¹¹), $E/c = 6{,}3$ (10¹) and $Ec^2 = 1{,}7\cdot10^{26}$ (10²⁶). Each feedback is right, and exactly one choice is correct.
- The physics is $E = Pt$ and $m = E/c^2$, inside the slot's mass–energy equivalence. The solution solves $m = Pt/c^2$ symbolically before substituting.
- `answers.py` runs, and its guard `_oom_fy8_10_L2_10` checks the same decades.
- `reviews.py hash fy8-10 --exercises` gave 55c4330c3abe0bbd at the start and at the end.
