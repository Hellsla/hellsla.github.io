VERDICT: PASS
CONTENT-HASH: 5a2092c9c76e4da2

## Blocking
None.

## Polish
- kk-kmh: 94 of 300 rows exceed $1.3\,\text{m/s}^2$ (up to 1.7), high for a tram, while the solution says about $1\,\text{m/s}^2$. Suggest `vastaus <= 1.3` (kk-levosta: 26 rows, up to 1.5).
- kk-muutos auto: the top rows (4.49 m/s², 10.2 to 32.8 m/s in 5.03 s) suit only a very powerful car.
- kk-levosta, kk-kmh step 1: list $v_0=0$ among the given values.

## Checked
All 12 `testit` recomputed with own formulas (Decimal, half up, 3 s.f.): all match. Both error formulas of each variant recomputed for those inputs; answers and error values of the 21 sample rows match too. Units, conversions, seven steps and feedback read in fi, en and fi-easy. The difference v − v0 keeps three significant figures (constraint ≥ 10). Picture suitable.
