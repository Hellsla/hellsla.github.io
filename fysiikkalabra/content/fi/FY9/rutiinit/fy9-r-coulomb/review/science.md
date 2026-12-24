VERDICT: PASS
CONTENT-HASH: 7349aaca425313a3

Round: 1

## Blocking
None.

## Polish
None.

## Checked
- Diff read in the template JSON and in fi, en and fi-easy ("hollow metal spheres" in all three).
- All 15 hand-computed tests recomputed in SI units: all agree.
- All 900 table rows recomputed: answers and missing-square values agree; every prefix-error value is 10^6 times the answer, as its formula gives.
- Missing-square error in `co-metri` (r at most 0.950 m) differs from the answer by at least 4.9 %.
- Breakdown at 3 MV/m, smallest possible sphere radius per context: `pallot` 1.3 cm, `laatat` 2.4 cm, `muovi` and `hiukset` 0.8 cm, `vaunut` 5.5 cm, `ilmassa` 4.2 cm. In every row the two radii together are at most 60 % of the centre distance, so the spheres fit.
- Largest force in the table is 34.5 mN, so the check line "less than about 1 N" holds.
