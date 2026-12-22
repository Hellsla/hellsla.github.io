VERDICT: PASS
CONTENT-HASH: 38ce1c2d68e1967c

## Blocking
None.

## Polish
- dp-havaitsija, `pyora`: 10.0–15.0 m/s is 36–54 km/h, fast for a cyclist. Lower speeds would be dropped by the error-separation rule, so change the vehicle (for example a moped, at most 12.5 m/s) in the three language files.
- `juna`: 40.0 m/s (144 km/h) is slightly above usual level-crossing speeds; 38.0 would do.

## Checked
- All 12 hand-computed tests and all 900 table rows (answers and both error values per row) recomputed from the task data in SI units with my own formulas: 0 differences.
- Each error formula compared with its feedback in fi, en and fi-easy: the described mistake produces the value.
- Principle, formula, conversions, substitution and check line read in fi, en and fi-easy; all mathematics is identical in the three languages.
- Sign of each formula, and the mechanism: a moving source changes the wavelength, a moving observer meets more wavefronts per second. Both are stated correctly and kept apart.
- Check lines (observed above or below the source frequency) hold on every row.
