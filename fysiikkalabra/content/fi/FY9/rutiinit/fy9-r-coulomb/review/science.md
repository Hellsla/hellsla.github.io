VERDICT: FAIL
CONTENT-HASH: 57e27bc150306c78

## Blocking
- **A. co-nano, context `hiukset` (fi, en, fi-easy):** two balloons rubbed on hair are 3.00–10.0 cm apart. In Coulomb's law r is the distance between the centres, and balloons are 20–30 cm wide, so all 150 rows are impossible; if the gap is meant, the law does not apply with that r. Change the text to small light balls, for example "kaksi pientä styroksipalloa" / "two small polystyrene balls"; the ranges can stay.
- **A. co-mikro `pallot` and co-nano `muovi`, rutiinit/FY9/fy9-r-coulomb.json:** a sphere in air holds at most Q = E_max·R²/k with E_max about 3 MV/m. For 0.5 µC, R is at least 3.9 cm, so two such "small balls" cannot be 5 cm apart. 26 of 150 `pallot` rows and 5 of 150 `muovi` rows would need overlapping balls. Set r to 10.0–20.0 cm in `pallot` and 2.50–6.00 cm in `muovi`; move the tests with r = 5.00 (co-mikro) and r = 2.00 (co-nano) into the new ranges and recompute them.

## Polish
- State that the distance is between the centres ("keskipisteiden etäisyys"), all variants and languages.
- Check line "voima on pieni, {{a}} mN": at the top of the range (818–860 mN) it is close to 1 N, the weight of 80–90 g. A comparison would be a real check.
- fi `muovi`: "muovipallon palaa" should be "muovinpalaa", as in fi-easy and en.

## Checked
- All 12 hand-computed tests and all 900 table rows (answers and both error values per row) recomputed from the task data in SI units with my own formulas: 0 differences.
- Each error formula compared with its feedback in fi, en and fi-easy: the described mistake produces the value.
- Principle, formula, conversions, substitution and check line read in fi, en and fi-easy; all mathematics is identical in the three languages.
- Prefix error: factor 10^6 (one conversion of µC missed, or nC read as µC) agrees with the feedback; missing square computed with r in metres.
- co-mikro `laatat` and co-metri ranges are possible.
