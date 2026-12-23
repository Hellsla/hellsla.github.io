VERDICT: PASS
CONTENT-HASH: bea533113ccb1954

## Blocking

None.

## Polish

- `mp-m-ei-muunnosta` now means kPa converted, cm² not. "Muunna myös neliösenttimetrit neliömetreiksi" would name only that slip.

## Checked

- Delta review, round 2: the earlier Blocking item is fixed. The `mp-m-ei-g` feedback now names both the units and the division by g. It is true for a student who left g out (Δp·A/10) and for one who converted nothing (Δp·A/g), whose values are only 1.9 % apart. fi, en and fi-easy agree.
- Δp in pascals and A in square metres give m = Δp·A/g in kilograms: right.
- Changed error formula `mp-m-ei-muunnosta` (Δp·1000·A/g): right for kPa converted and cm² not converted.
- Round 1, formulas unchanged since: all 900 rows and 12 tests recomputed with my own formulas, 0 mismatches.
