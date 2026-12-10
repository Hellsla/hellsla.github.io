VERDICT: FAIL
CONTENT-HASH: 37d3d7f74b229757

## Blocking
- content/en/FY6/fy6-3/figures.json:25 (from lessons/FY6/fy6-3/figures.py:320, opt-less) — A: the text description of the correct option's figure says the curve "flattens as the current grows". The figure plots U against I, with I = 0.11 A·(U/1.5 V)^0.63. Its slope dU/dI rises from about 14 Ω at 0.5 V to about 28 Ω at 2.9 V. So the drawn curve gets steeper, which the capture (fig-5) shows and the theory's lamp curve describes ("rises gently at first and then ever more steeply"). A screen-reader student is told the opposite shape for the lamp's correct graph. — Fix: write "a rising curve from the origin that gets steeper as the current grows" (fi: "kaareutuu jyrkemmäksi virran kasvaessa"). This needs a new teacher figure approval.
- content/en/FY6/fy6-3/figures.json:26 (from lessons/FY6/fy6-3/figures.py:326, opt-more) — A: the reverse error. I ∝ U^1.5 gives U ∝ I^(2/3), so dU/dI falls from about 29 Ω to about 12 Ω and the curve flattens (capture fig-2), but the description says it "gets steeper". — Fix: write "flattens as the current grows" (fi: "kaareutuu loivemmaksi"). This needs the same re-approval.

## Polish
- none

## Checked
- Delta scope: "layout": "figures" and one "figure" id per option of Prediction 1. The four feedback strings are byte-identical to the version I passed, so their physics stands (0.182 A → 0.250 A, ×1.37; U : I 8.2 → 12.0 Ω, rounded to 8.3 in the text as before).
- Pairing: double → opt-double, less (correct) → opt-less, more → opt-more, same → opt-same. Every figure shows its option's claim on the same axes.
- Recomputed figure numbers (one script): double 0.10 → 0.20 A (×2.00); less 0.11 → 0.17 A (×1.55 < 2); more 0.06 → 0.17 A (×2.83 > 2); same 0.12 A at both voltages (vertical line). The points in the descriptions match the drawn functions.
- The figures are generic shapes, not the model's values. The feedback quotes the model's values, so there is no conflict.
- Exactly one correct option is unchanged; each distractor's figure shows only its own wrong claim.
- The drawings themselves (teacher-approved) match their option texts. Only the curvature words of two descriptions are wrong.
- Content hash checked at the start and the end (en): 37d3d7f74b229757, unchanged.
