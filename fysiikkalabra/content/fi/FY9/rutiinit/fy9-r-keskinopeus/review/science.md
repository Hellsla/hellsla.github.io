VERDICT: PASS
CONTENT-HASH: d6c9b545ce93a85c

## Blocking
None.

## Polish
- kv-ms, kv-kmh: average speeds up to 14 m/s (50 km/h) between two stops are too fast. With $1.3\,\text{m/s}^2$ acceleration and braking, about 15 % (kv-ms) and 12 % (kv-kmh) of the rows need a top speed over 50 km/h, and three kv-ms rows (e.g. keskusta 559 m in 40.9 s) cannot be done at all. The solution itself says "muutamia metrejä sekunnissa". Suggest `vastaus <= 9` and `vastaus <= 32`.
- Tram tasks do not say that the track is straight or one-directional; the solution assumes it.
- kv-km-min juoksija: 10 km in about 30 min (19.9 km/h) is elite pace; `dt` from 35.0 would suit.

## Checked
All 12 `testit` recomputed with own formulas (Decimal, half up, 3 s.f.): all match. Both error formulas of each variant recomputed for those inputs; answers and error values of the 21 sample rows match too. Units, conversions, seven steps and feedback read in fi, en and fi-easy. Picture agrees with the task and holds no numbers.
