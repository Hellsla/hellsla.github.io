VERDICT: PASS
CONTENT-HASH: 79256d194e4b4153
SCOPE: delta added-exercise from aa57b98c20b70a5c base 3580634cb190

## Blocking
None.

## Polish
- `exercises/solutions.md:367` (fy3-15-L2-11) — "siirtyy mereen", but the task does not say the plant is cooled by sea water. — Fix: "siirtyy jäähdytysveteen".
- `exercises/exercises.json:361` (fy3-15-L2-12) — 5000 t a year is only 12,5 GWh, a mean fuel power of about 1,4 MW; 38 % electrical efficiency is high for so small a plant. The values are marked as examples, so nothing is wrong. — Optional: a larger fuel amount.

## Checked
- L1-10: 400/800 = 50 %; 800 − 80 − 400 − 8 = 312 MW, 39 %.
- L2-11: 3000 − 1030 − 40 = 1930 MW, 64,3 %; forgetting the 40 MW gives 1970 MW, outside the tolerance.
- L2-12: E = 4,5 · 10¹³ J = 12,5 GWh; 0,52 · 12,5 = 6,5 GWh; 3,4, 4,8, 7,9, 11,25 and 4,75 GWh right.
- Figures sankey-coal and sankey-nuclear (rendered): widths to scale, numbers as in the tasks, the asked condenser value not shown in the nuclear one.
