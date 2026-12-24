VERDICT: PASS
CONTENT-HASH: 0b7a33c3dc93f2b3

Delta review 2026-12-24 (changes origin/main 291637f6db → efa7904ce5); other content not re-judged.

## Blocking
- None.

## Polish
- s9 (earlier, still open), `sovella/solutions.md`: the solution uses 70 % = 0.70, 40 m³ and 20 °C while the task gives 70.0 %, 40.0 m³ and 20.0 °C. Write 0.700 and 40.0 m³, so that the reason for three figures shows.
- `kalvot.json` line 7: the formula still has no unit K.

## Checked
- T = θ + 273.15 K: the unit agrees with the variable list (T in kelvins, θ in degrees Celsius), with fy9-kaasut and with `docs/fy9/kaavanimet.tsv`. The sentence on temperature differences and ratios still holds.
