VERDICT: FAIL
CONTENT-HASH: 79ac950819660a4c

## Blocking

1. **A (feedback false for its trigger), kmh-ms, error `kmh-ms-jaettu-1000` (kaava `v / 1000`), all three languages.** fi: "Kilometrit on muutettu metreiksi, mutta tunnit ovat vielä mukana." en: "The kilometres were changed to metres, but the hours are still there." Changing km to m gives $v\cdot 1000\,\text{m/h}$, not $v/1000$. The value $v/1000$ (e.g. 72.0 → 0.0720) comes from dividing the wrong way, so the text misstates what the student did in all 300 instances. Fix one or the other: make the formula `v * 1000` (the real "km→m only" result, in m/h), or keep `v / 1000` and say that the factor 1000 went the wrong way and that the hours must also become seconds.
2. **Assessment (7), min-s, `"tarkistus": "tarkka"`.** In 212 of the 300 instances, $60t$ is not exact at 3 s.f.: 2.03 min → 121.8 s, rounded to 122, and 3.17 min → 190.2 s, rounded to 190. Under value equality, a student who gives the exact, more precise value (121.8 or 190.2) is marked wrong. km/h↔m/s has the same rounding and uses "tavallinen". Use "tavallinen" here too. No error value comes within ±2 % of an answer (I checked all rows), so the change is safe.

## Polish

- gcm3-kgm3 `gcm3-kgm3-lineaarinen` (`r * 100`): this value means the volume factor was taken as $10^{-2}$ **and** the mass was not converted. Taking $10^{-2}$ and converting the mass gives $r\cdot 0{,}1$. The text is true but names only half of the error. Add "and convert the mass too".
- gcm3-kgm3, context `kappale` 2.000–9.999 g/cm³: no common metal lies between 2.0 and 2.6 g/cm³ (Al 2.70). 12 of the 150 rows fall there (e.g. 2.1). Suggest 2.500 or 2.700 as the lower bound.
- cm2-m2 `kortti` 10.0–99.9 cm²: a bank card is about 46 cm². Values under 20 cm² (8 rows) fit "small plastic card" only loosely. This can stay.
- samples.json had an empty `sol` for every sample, so I judged the solutions from the template texts with the placeholders filled in.

## Checked

- All 27 hand-computed tests, recomputed with my own factors (1/3.6, 3.6, 10⁻⁴, 10⁻³/10⁻⁶, 60, 10⁻⁶/10⁻³). All match.
- All 1800 table rows, recomputed with Decimal and round-half-up: answer, sn (= the given value's sn, trailing zeros kept), every value inside its context range, every error value recomputed from its formula, no error value within 2 % of its answer. All pass.
- Unit table rows used: min = 60 s, L = 10⁻³ m³, g = 10⁻³ kg, prefixes c and k. Correct.
- Context ranges: runner ≤ 30 km/h, train ≤ 250 km/h / 80 m/s, walker 1–2 m/s, liquid 1.000–1.999 g/cm³, syringe, measuring glass, bottle, timed laps. All plausible apart from the Polish items.
- Every feedback text other than Blocking 1 is true for its trigger value in every instance (cm2-m2 ×4, vain-tilavuus ×10⁶, min-s ÷60 and ×100, all cm3-l errors).
- Seven steps in fi, en and fi-easy: symbols first, units shown, conversion chains correct. Every direction sentence is true (m/s > km/h; kg/m³ < g/cm³; s < min; L > cm³; m² > cm²). The three languages agree.
- Notation is SI with upright units, and decimal commas in fi.
