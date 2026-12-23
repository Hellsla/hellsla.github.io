VERDICT: PASS
CONTENT-HASH: 154042f2afa84a9c

Round: 2

## Blocking
None.

## Polish
None.

## Checked
- Diff since round 1 read in the template JSON and in fi, en and fi-easy; the mathematics is identical in the three languages.
- All 12 hand-computed tests and all 900 rows of the regenerated table (answers and both error values) recomputed with my own formulas: 0 differences.
- `akku`: rs is now at most 0.0250 Ω; the lowest terminal voltage in the table is 8.44 V, possible for a cold start. New test 12.0 V − 0.0250 Ω · 150 A = 8.25 V, correct.
- nj-jannite formula step: I = E/(R + R_s), so U = RI = ER/(R + R_s), correct. English uses "source voltage" throughout. The figure is removed; the texts are complete without it.
