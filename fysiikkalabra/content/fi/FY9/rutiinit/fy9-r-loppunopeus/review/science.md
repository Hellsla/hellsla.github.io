VERDICT: FAIL
CONTENT-HASH: edfdafe9618b7ef6

## Blocking
- **A. The answer overwrites the given acceleration in every variant and language.** The template has a variable `a`, but `{{a}}` is reserved for the answer: `templates/rutiini.js` `fill` does `Object.assign({}, nums, { a: fmt(ans) })`. For v0 = 15.0, a = 2.00, t = 5.00 the student reads "kiihtyvyydellä 25,0 m/s²": the answer is shown, the acceleration is never given, and the solution reads 15,0 + 25,0·5,00 = 25,0. Fix: rename the variable (e.g. `kiiht`) in the template, `testit` and formulas, and use the new placeholder wherever the acceleration is meant (situations, steps 1, 5 and 7).
- **A. fi-easy ln-jarrutus, all three situations: wrong unit.** "Vauhti hidastuu joka sekunti … m/s² verran": the change per second is in m/s. Write e.g. "Hidastuvuus on … m/s²".

## Polish
- ln-ms: 3 car and 5 motorbike rows end above 120 km/h (up to 40.0 m/s); suggest a limit of 33 m/s for them.
- ln-levosta step 1: list $v_0=0$.

## Checked
All 12 `testit` recomputed with own formulas (Decimal, half up, 3 s.f.): all match. Both error formulas of each variant recomputed for those inputs; answers and error values of the 21 sample rows match too. Units, conversions, seven steps and feedback read in fi, en and fi-easy. The generator's numbers are right; the fault is in the page text. No other template in `rutiinit/` has a variable `a`.
