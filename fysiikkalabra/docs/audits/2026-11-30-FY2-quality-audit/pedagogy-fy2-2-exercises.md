VERDICT: PASS
CONTENT-HASH: 4e7c5cec5ef77cce
MODE: audit (exercises), round 1. No Critical, no Major finding.

## Blocking
(none)

## Findings (Critical 0 · Major 0 · Minor 6)
- [Minor] exercises.json `fy2-2-L1-03` and `fy2-2-L1-08` — both are a bare one-step prefix conversion (TJ→GJ, GJ→MJ) beside L1-01, L1-09; four of eleven level-1 tasks drill the same step while energy conservation appears only in L1-04 — replace L1-08 with a conservation or energy-chain task (e.g. a table of an appliance's input/useful/wasted energy).
- [Minor] exercises.json `fy2-2-L2-05` — asks two quantities (aamupalan MJ and the walking distance) but the answer field holds only the distance; the caption does not mark the values as example data — "Kuinka pitkän … Anna vastaus kilometreinä" only; add "Esimerkkiaineisto:" to the caption (FY2 data rule).
- [Minor] solutions.md `fy2-2-L1-11` Järkevyys "Kodin vedenkeitin, jonka teho on $2\,\text{kW}$, muuntaa sähköä $2\,\text{kJ}$ sekunnissa" — teho is taught in the next chapter; sanity check uses a concept the student does not have — use the energy of a cup of tea compared with the ladder's neighbours, or drop.
- [Minor] solutions.md `fy2-2-L3-04` Järkevyys "…ja kaikkia energioita ei tarvitse vertailla lukuarvoista, vaan yksiköt on muunnettava." — garbled — "Lukuarvoja ei voi verrata ennen yksiköiden muuntamista."
- [Minor] exercises.json level 3 `L3-01`, `L3-02`, `L3-03` — three chained unit-conversion and division tasks; reasoning (L3-04 misleading units, L3-05 energy balance with rounding of a small difference) is carried by two tasks; L3-03 asks to "vertaa tulosta uraanin määrään" but the answer field checks only the litres — fold the comparison into the answer or the question's last sentence; add one conceptual level-3 (e.g. which chain step loses most) task.
- [Minor] exercises.json — the bank plan's experimental task ("miten mittaat vedenkeittimen veteen siirtämän energian") is not present; `L2-07` covers fitting but states no uncertainty or what would make the fit worse — add a closing question on scatter (which point deviates, what it means) or accept.

## What works
Counts 11/7/5 exceed FY2 minimums; none repeats the example's banana subtraction exactly; data tasks (L1-07, L2-05, L2-07, L3-04, L3-05), graph reading (L1-05, L1-11 on `tikapuut-kohteet`), conceptual choice (L1-06, L1-09) with misconception feedback, error analysis (L2-06) and a MAFY look-up (L1-10, ±4 %) give variety; real values check out (OL3 370 TJ thermal, fat 37 MJ/kg, 1 cal = 4,1868 J; my least-squares check of L2-07 gives $250\,\text{kJ/km}$). Every solution has the seven steps with symbols before numbers and a sanity check.

## Checked
exercises.json and solutions.md as packet text; figure description of `fy2-2/tikapuut-kohteet` (gives the decade positions a non-visual reader needs, not the final answers); captures not opened.

## Scores
exercise quality 4 · exam readiness 4 · experimental reasoning 4 · phone use of tasks 4 (not seen)
