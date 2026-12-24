VERDICT: PASS
CONTENT-HASH: fd4b47ce11484948

## Blocking
None.

## Polish
- The feedback for the inverted ratio could add that relative humidity cannot exceed 100 % here; the wrong value is always above 100 %.
- fi-easy "Suurin mahdollinen höyryn paine" is a fair simplification (C) of saturated vapour pressure.

## Checked
All 300 rows recomputed (answer and vaarinpain): no difference. The 4 hand tests agree: 64.1, 24.4, 94.2 and 47.0. Saturated pressures 1.227, 2.339 and 4.246 kPa equal the table in fy3-7 and agree with standard steam tables within 0.002 kPa. p < pk in every row, so "below 100 %" is always true (23.6–97.0 %). Contexts are plausible: cool store 10 °C, classroom 20 °C, greenhouse 30 °C. The nearest wrong value is 6 % from the answer (#0099, 103 against 97.0), outside the ±2 % tolerance. Formula, units and significant figures are right in fi, en and fi-easy.
