VERDICT: PASS
CONTENT-HASH: 1dc695a53e359c69

## Blocking

None.

## Polish

- Still open: gcm3-kgm3, context `kappale` (metal object) 2.000–9.999 g/cm³: no common metal has a density between 2.0 and 2.6 g/cm³ (Al is 2.70). A lower bound of 2.700 would fit better, as in fy1-r-ratkaise. Not an error.
- Still open: cm2-m2 `kortti` 10.0–99.9 cm²: values under about 20 cm² fit "card" only loosely. This can stay.

## Checked

Delta since the version that passed with hash 89175d5ba770d851. The template and the unit table are unchanged; one feedback line changed in each language.

- **`gcm3-kgm3-lineaarinen` feedback.** It now reads "Tilavuuden muunnoskerroin pitää kuutioida" (fi, fi-easy) and "The volume factor has to be cubed" (en). This is right, and clearer than the old "on kuutioitu" / "is cubed", which could be read as describing what the student had done. The error value r·100 comes from using 10⁻² for the volume and leaving the mass unconverted, and the feedback names both halves. The numbers hold: 1 cm³ = (10⁻² m)³ = 10⁻⁶ m³ and 1 g = 10⁻³ kg, which gives the factor 1000.
- **Agreement of the languages.** I compared all fields of the three files side by side: the changed line says the same in each, and factors, units and placeholders agree.
- **Numbers.** The 27 tests and all 1800 generated rows were recomputed with my own factors in exact Decimal arithmetic (round half up): every answer agrees. So do all 600 values of the errors `lineaarinen` and `vain-tilavuus`. The other error values were not recomputed this time, since their formulas have not changed since the earlier PASS. `rutiini.py check` is ok (1800 instances).
- **Hash.** 1dc695a53e359c69 at both start and end.
