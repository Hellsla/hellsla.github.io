VERDICT: PASS
CONTENT-HASH: 51c365e8d71616cb

## Blocking

None.

## Polish

- `kapasitanssi-kerto` now catches the product with conversions; the product of the bare numbers (mC times V) gets only general feedback.

## Checked

- Delta review: one error formula changed (`kapasitanssi-kerto`: Q·U → Q·U·1000); texts unchanged.
- Q in mC times 10⁻³, multiplied by U and expressed in µF (10⁶) is Q·U·1000: right. The feedback "Varaus on kerrottu jännitteellä" describes this slip.
- In no row does the bare product Q·U come within 2 % of the answer, so that slip is never accepted.
- All 863 rows of the regenerated table and all 14 tests recomputed with my own formulas: 0 mismatches.
- Two error values of one row differ by at least 2.3 % (`suurin-jannite`), so each gets its own feedback.
