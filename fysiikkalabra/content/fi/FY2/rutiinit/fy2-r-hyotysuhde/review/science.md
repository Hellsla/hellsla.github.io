VERDICT: PASS
CONTENT-HASH: dc655d2009ec5bf7

## Blocking
- None.

## Polish
- fi-easy principle of `eta-energia`, `hyoty` and `otettu` still ends "otetusta energiasta on hyötyä", while `eta-teho` now names the quantity. For the same form: "on hyötyä" -> "on hyötyenergiaa".
- `eta-energia` hand test ea = 460 kJ is above the largest context value 450 kJ; the arithmetic is right (carried over).

## Checked
Delta re-review. The previous PASS hash (b74a67ef4721de80) equals the hash of the committed version, and the diff from it is fi-easy text only: template, unit table, fi and en are unchanged. Changed text: the `eta-teho` principle now says which part of the input power is useful power and explains useful power; this matches fi and P_a/P_o. The feedback `eta-haviot` and `teho-haviot` now names the whole ("otetusta energiasta", "otetusta tehosta"), which is right and makes the definition complete. Recomputed with own formulas: all 1200 rows, 3300 error values, no difference.
