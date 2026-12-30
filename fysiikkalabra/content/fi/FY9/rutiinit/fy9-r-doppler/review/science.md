VERDICT: PASS
CONTENT-HASH: f3ba3745f530d38d
Round: 2

## Blocking
None.

## Polish
None.

## Checked
- Moving microphone on the roof of the train or car, fixed siren or loudspeaker: the moving-observer formula f0(v + vH)/v is the right one, and the principle, reasonableness line and error feedback agree with it in fi, en and fi-easy.
- All 900 rows, their three named-error values and 12 tests recomputed with my own formulas: 0 deviations (row dp-lahestyy#0204 has an exact tie, 533.5, in the error value `dp-vaihto-l`; 534 is correct half-up rounding).
- The swapped source/observer formula differs from the answer by at least 5.1 % in every row, so the ±2 % acceptance never passes it.
- 78.0–90.0 m/s (281–324 km/h) is realistic for both vehicles.
- Finnish reasonableness line of dp-havaitsija now says "Lähestyvä mikrofoni havaitsee korkeamman äänen": correct, and it matches the situation; the diff changes only this line.
