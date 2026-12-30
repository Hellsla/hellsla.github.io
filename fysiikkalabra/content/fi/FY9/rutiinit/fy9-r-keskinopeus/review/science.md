VERDICT: PASS
CONTENT-HASH: 2da8cf8776ea2d17

## Blocking
None.

## Polish
- kv-km-min juoksija: 10 km in about 30 min (19.9 km/h) is elite pace.
- Tram tasks do not say that the motion is in one direction; the solution assumes it.

## Checked
Round 2 (delta). All 12 `testit` and all 900 generated rows (answers and both error values) recomputed with own formulas (Decimal, half up, 3 s.f.): no differences. Changed texts read in fi, en and fi-easy. Tram averages are now at most 9.00 m/s and 32.0 km/h: every row is possible with a top speed under 50 km/h, and step 7 agrees.
