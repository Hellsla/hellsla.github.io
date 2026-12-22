VERDICT: PASS
CONTENT-HASH: 61689e1b2fac10f3

## Blocking
- None. The round 1 item is fixed: mp-kok step 6 names the mass and the piston area as the three-figure values in fi, en and fi-easy.

## Polish
- mp-kok step 2: pressure "carries" pressure and weight. More exact: the force of the gas on the piston balances the force of the air and the weight.
- fi-easy mp-m step 7: the back-calculation gives the extra pressure only approximately (fi and en say so).

## Checked
- All 12 tests and all 900 rows (answer and both error values) recomputed with my own formulas in Decimal: 0 mismatches.
- `rutiini-hash` the same at the start and the end.
- Ranges: mp-kok 108–247 kPa, mp-lisa 1.97–143 kPa, mp-m 0.102–51.0 kg.
- The new mp-kok-ei-muunnosta feedback (area to m² and pressure to kPa) covers both missing conversions; the other feedbacks fit their formulas.
- Step 7 sentences hold in every row (143 kPa is of the same order as 101 kPa).
- Figure: the $p_0$ arrows now press on the piston from above; $m$, $A$, $p_0$ and $p$ agree with the texts.
