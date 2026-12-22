VERDICT: PASS
CONTENT-HASH: 19fa38fc507a853f

## Blocking

None.

## Polish

- hy-eta, context `moottori`: efficiencies go down to 20 % (row 0004: 114/570 kJ). Possible, but unusual for an electric motor; hy-hyoty and hy-otto use 60–95 % for the same context.

## Checked

- All 12 tests recomputed with my own formulas (η = W_a/W_o): all match. All 900 rows recomputed with Decimal, round-half-up: every answer and every error value matches. No error value comes closer than 9.8 % to its answer.
- Every error feedback names the error that produces its value (inverted ratio, per cent not converted, multiplied instead of divided). fi, en and fi-easy agree.
- Reasonableness sentences hold over the whole range: η is 20–95 %, so W_a < W_o in every row.
- Symbols W_a, W_o, η and the formula follow MAFY (docs/fy9/kaavanimet.tsv).
- Figure: W_o in, W_a and W_o − W_a out; the arrow widths agree with energy conservation and with the alt text.
