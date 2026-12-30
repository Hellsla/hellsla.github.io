VERDICT: PASS
CONTENT-HASH: ec1240c9ba9c2709

## Blocking
None.

## Polish
- kk-levosta still reaches 1.50 m/s², high for a tram; kk-kmh is now capped at 1.3.
- kk-levosta, kk-kmh step 1: list $v_0=0$.

## Checked
Round 2 (delta). All 12 `testit` and all 900 generated rows (answers and both error values) recomputed with own formulas (Decimal, half up, 3 s.f.): no differences. Changed texts read in fi, en and fi-easy. New limit and the changed test (45.0 km/h, 10.0 s: 1.25 m/s²) are right.
