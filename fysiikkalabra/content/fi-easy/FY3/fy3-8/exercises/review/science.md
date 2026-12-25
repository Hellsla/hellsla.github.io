VERDICT: PASS
CONTENT-HASH: 2d6ff6c84ba35a9d

## Blocking
None.

## Polish
- solutions.md:118 (L2-03, not in the diff) — "lämpötila nousee kolminkertaisesti" can be read as the temperature tripling — "lämpötilan muutos on kolminkertainen".
- solutions.md:254 (L2-07, not in the diff) — the check uses 10,4 m while the answer is 10,5 m — use the unrounded limit 10,42 m.

## Checked
- Delta review: L2-06 answer 23 (calculated 22,92) with two figures from ΔT = 60 K; tolerance 3 % still takes 22,9; a least-squares fit of the table gives 22,90, so "same slope" holds.
- L3-05: A = 0,2827 mm², rise 75,9 mm, 77,8 mm without the bulb (+2,5 %), water 12,9 mm; recomputed. In answers.py only a comment changed.
- L2-11: 0,48 m, 4,8 is over √10 ≈ 3,2, so 10⁰ m.
- Numbers match the Finnish set.
- Hash the same at the start and the end.
