VERDICT: PASS
CONTENT-HASH: 1dc695a53e359c69

## Blocking
- None.

## Polish
- `kmh-ms`, context `juoksija`: the range starts at 5.00 km/h (1.39 m/s), a walking speed; the walker in `ms-kmh` goes up to 7.20 km/h. Rows #0000–#0019 are at or below 7.16 km/h. A lower limit of about 8.00 km/h would be more realistic. The conversion is right either way.
- `gcm3-kgm3`, context `kappale`: "metal object" starts at 2.000 g/cm³, where common metals are rare; 2.70 (as in `fy1-r-ratkaise`) would be more realistic.

## Checked
- Read in full: the template, the fi, en and fi-easy texts, and all 1876 lines of the `rutiini.py review` output (6 variants, 1800 rows).
- Recomputed with my own factors (exact fractions, half up): all 1800 answers, all wrong values and the 27 hand tests. No differences. Significant figures (3; density 4) and context ranges hold in every row.
- Factors 1/3.6, 3.6, 10⁻⁴, 1000, 60 and 10⁻³ and their derivations are right, including 1 dm³ = 1 L.
- "Bigger unit, smaller number" is applied in the right direction in all six variants, the solutions and the feedback.
- Wrong values: each formula matches the error its feedback names (one factor left out, wrong direction, factor not squared or cubed, cm³ to m³). r·100 has both the linear volume factor and the unconverted mass, and its feedback names both. The nearest wrong value is 67 % from the answer.
- The three languages say the same physics; the fi-easy definition of the conversion factor is right.
