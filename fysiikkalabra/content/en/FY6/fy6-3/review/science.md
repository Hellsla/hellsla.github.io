VERDICT: PASS
CONTENT-HASH: da361e67c1ecf61d

## Blocking
- none

## Polish
- none

## Checked
- Delta scope: "layout": "figures" and one "figure" id per option of Prediction 1. The four feedback strings are byte-identical to the version I passed earlier, so their physics stands (0.182 A → 0.250 A, ×1.37; U : I 8.2 → 12.0 Ω, written 8.3 in the text as before).
- Both blocking items from round 1 are fixed in lessons/FY6/fy6-3/figures.py:320/326 and in content/en/FY6/fy6-3/figures.json (fi and en). opt-less now says "gets steeper as the current grows" (fi "kaareutuu jyrkemmäksi"). opt-more now says "flattens as the current grows" (fi "kaareutuu loivemmaksi").
- Recomputed curvature from the drawn functions: for opt-less, I = 0.11 A·(U/1.5 V)^0.63 gives dU/dI of 14.4 Ω at 0.5 V and 27.6 Ω at 2.9 V, so the curve gets steeper. For opt-more, I = 0.06 A·(U/1.5 V)^1.5 gives 28.9 Ω and then 12.0 Ω, so it flattens. Both descriptions now match their drawings, and the opt-less description matches the theory's lamp curve ("rises gently at first and then ever more steeply").
- Recomputed figure points: double 0.10 → 0.20 A (×2.00); less 0.11 → 0.17 A (×1.55 < 2); more 0.06 → 0.17 A (×2.83 > 2); same 0.12 A at both voltages. These agree with the descriptions.
- Pairing: double → opt-double, less (correct) → opt-less, more → opt-more, same → opt-same. Each figure shows only its own option's claim, and exactly one option is correct.
- The figures are generic shapes, not model values. The feedback quotes the model values, so they do not conflict.
- Content hash checked at the start and the end (en): da361e67c1ecf61d, unchanged.
