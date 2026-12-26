VERDICT: PASS
CONTENT-HASH: 437419b49598389b

## Blocking

## Polish
- content/fi-easy/FY4/fy4-4/inquiry.json:131 — `howto` and `calc` call a_x "kulmakerroin", while the simulation's readout says "kuvaajan suoran jyrkkyys"; a steepness of −2,00 m/s² also reads oddly — use "kulmakerroin" in the readout, or explain the word once in `howto`.
- content/fi-easy/FY4/fy4-4/inquiry.json:3 — `contribution` (not shown on the page) says "kärryn mittauksista", but the numbers are model values — "simulaation mallin arvoista".

## Checked
- Delta review: the only change is one word in the simulation's `howto` box, "Normaali" → "Tavallinen"; everything else stands as approved at 0adfa18cabb36b11 and was not recomputed.
- The new word matches the speed menu: `lang/fi-easy.json` gives "tavallinen" for `normaali`, and the 390 px capture shows it. The earlier polish item is fixed.
- The numbers beside the word are right: `sim.js` runs that option at factor 0,4, so 1,0 s takes 1,0/0,4 = 2,5 s; "nopea" has factor 1, the true pace.
- "Nopeus muuttaa vain animaation vauhtia" holds: the factor only scales the simulated time step; samples are taken every 0,05 s of simulated time whatever the pace.
- No "Normaali" is left in the lesson's own texts for this menu.
- Hash the same at the start and the end.
