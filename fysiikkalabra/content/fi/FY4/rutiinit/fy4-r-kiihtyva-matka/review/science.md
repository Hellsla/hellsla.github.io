VERDICT: PASS
CONTENT-HASH: 7c228aac7c37402a

## Blocking

None.

## Polish

- Context `kelkka` is fast in the extreme rows: 86 km/h in `levosta` and 79 km/h in the new `aika`. Smaller upper limits for the acceleration and the distance would be more typical.
- Context `raitiovaunu`: the top final speed, 84 km/h, is high for a city tram.

## Checked

- Delta: new variant `aika`, t = √(2s/a) from rest. The formula, its condition (from rest, uniform acceleration) and the triangle reading are right in fi, en and fi-easy.
- Every hand-computed test (12, four of them new) recomputed from my own formulas: all match.
- All 900 rows recomputed the same way: answer, sn and every error value agree. No error value lies within the 2 % answer tolerance (closest 7.1 %; in `aika` 29 %), and with the page's 2 % rule each error value gets its own feedback in every row.
- Final speeds in `aika`: car at most 125 km/h, cyclist 39 km/h; times 2.6–15 s. All possible.
- `ka-juuri` and `ka-kaksi` name the errors that give their values.
- Picture of `alkunopeus`: rectangle and triangle under a straight line from v₀ to v, consistent with the solution. The variants from rest have no picture, which is right.
