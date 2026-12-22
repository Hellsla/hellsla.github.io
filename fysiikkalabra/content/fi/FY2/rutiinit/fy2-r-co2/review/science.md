VERDICT: FAIL
CONTENT-HASH: 903a921294f04f85

## Blocking
- **A, `energia`, all contexts, fi, en and fi-easy.** "Tuotannosta saa syntyä m kg … Kuinka paljon sähköenergiaa voidaan tuottaa?" sets an upper limit, so the largest energy must be rounded down (house rule: an "at most" value goes to the safe side). The key rounds to nearest, and 128 of the 300 rows round up past the limit: #0002, 1.19 kg : 0.82 kg/kWh = 1.451 kWh → key 1.5 kWh, which emits 1.23 kg, more than allowed. Hand test 0.100 kg : 0.024 kg/kWh = 4.17 → 4.2 kWh has the same fault. Fix the wording, not the numbers: "Tuotannosta syntyi m kg hiilidioksidiekvivalenttia. Kuinka paljon sähköenergiaa tuotettiin?" (en "The production emitted … How much electrical energy was produced?", fi-easy likewise).

## Polish
- fi-easy explains hiilidioksidiekvivalentti only in `energia`; `paasto` asks for it unexplained.
- fi-easy "kaikki kasvihuonekaasut muunnettuna hiilidioksidiksi" can sound like a chemical change; "ilmoitettuna hiilidioksidin määränä, jolla on sama ilmastovaikutus" is safer.

## Checked
Recomputed with own formulas: all 600 rows (answers to nearest and all error values) and 12 hand tests, no arithmetical difference. Factors 820, 490, 24 and 12 g/kWh agree between picture, template and texts; the g to kg conversion is right; two significant figures are justified. `paasto`: realistic household energies, and the reasonableness sentence is true in every row (every factor is below 1 kg/kWh). Each feedback matches its formula. No scope break.
