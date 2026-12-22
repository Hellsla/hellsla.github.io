VERDICT: PASS
CONTENT-HASH: 6cc1b915bcdf59e0

Round: 2

## Blocking
None.

## Polish
- Principle: add the condition of Ohm's law, constant temperature ("kun lämpötila ei muutu").

## Checked
- Diff since round 1 read in the template JSON and in fi, en and fi-easy; the mathematics is identical in the three languages.
- All 12 hand-computed tests and all 900 rows of the regenerated table (answers and both error values) recomputed with my own formulas: 0 differences.
- Contexts: block heater 55.0–99.0 Ω gives 0.53–0.96 kW and garage heater 27.0–53.0 Ω gives 1.0–2.0 kW at 230 V: realistic. The picture (warm garage, frosty car) agrees with both.
- New tests 8.52, 4.89, 4.18 and 2.32 A are correct and inside the ranges.
- LED series resistor now at most 20.0 mA. English formula steps have "so".
