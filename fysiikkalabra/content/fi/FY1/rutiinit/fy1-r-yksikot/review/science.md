VERDICT: PASS
CONTENT-HASH: 89175d5ba770d851

## Blocking

None.

## Polish

- gcm3-kgm3, context `kappale` (metal object) 2.000–9.999 g/cm³: no common metal has a density between 2.0 and 2.6 g/cm³ (Al is 2.70). A lower bound of 2.500 or 2.700 would fit better. Not an error.
- cm2-m2 `kortti` 10.0–99.9 cm²: values under about 20 cm² fit "card" only loosely. This can stay.

## Checked

- Earlier Blocking 1 is fixed. `kmh-ms-jaettu-1000` is now `v * 1000`, which is the real "km changed to m, hours left as they are" value (m/h). The feedback "kilometres changed to metres, hours still there" is now true in every instance, in fi, en and fi-easy.
- Earlier Blocking 2 is fixed. min-s now uses "tavallinen". `jaettu-60` and its feedback are gone from the template and all three languages (no leftover id). The remaining errors (t, 100t) are far from 60t: no error value comes within 2 % of an answer.
- The gcm3 `lineaarinen` feedback now names both halves of the error that gives r·100: the cubed volume factor and the unconverted mass. Correct in all three languages.
- 'Sijoitus' ('Laskeminen' in fi-easy) is now written number first (`{{v}}·k unit`). The factors are correct: 1/3.6, 3.6, 1000, 60, 10⁻⁴, 10⁻³.
- min-s context "Ajanotto näyttää ajaksi … min" / "The timer shows … min" is plausible for 1–16 min.
- All 27 tests recomputed with my own factors: all match. All 1800 rows recomputed with Decimal and round-half-up: answer, sn, value within the context range, and every error value recomputed from its current formula. All pass. Rows that are not exact at 3 s.f.: kmh-ms 279, ms-kmh 263, min-s 212, all checked with "tavallinen".
- `rutiini.py check` ok (1800 instances); `scripts/test_rutiini.py`: all tests passed.
- Direction sentences, units and decimal commas are unchanged and correct.
