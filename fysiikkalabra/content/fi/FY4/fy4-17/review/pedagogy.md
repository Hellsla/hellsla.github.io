VERDICT: FAIL
CONTENT-HASH: 69cbb8a12e0bbc1b

## Blocking
- assets/sims/fy4/fy4-17/sim.js:217 — The force scale is `D.len / max(G, ρ_neste·V·g)`, so it changes with the cube's material. In Koe 1 the same 9,81 N noste arrow is long for mänty and about one seventh as long for teräs. The student sees noste shrink when switching to steel, which reinforces the misconception the experiment should refute. — Make the scale independent of the material, for example `D.len / (max(7800, P.neste)·V·g)` with a longer `D.len` if needed, so that equal forces have equal arrows across all materials in a comparison. Check at 390 px that the pine arrows stay readable.

## Polish
- content/fi/FY4/fy4-17/inquiry.json:113 — "veden alla ... kunnes se on kokonaan veden alla" is hard to follow. Suggest: "Alumiinikuutiota pidetään tangolla kokonaan veden alla. Miten noste muuttuu, kun kuutiota työnnetään syvemmälle?"
- content/fi/FY4/fy4-17/inquiry.json:465 — "koko kuution upottaessa" is ungrammatical. Suggest: "kun koko kuutio on upoksissa, noste olisi $133\,\text{N}$".
- content/fi/FY4/fy4-17/inquiry.json:589 — Laskutehtävä repeats the worked example (floating wooden cube, mass given, find the submerged volume). A new direction, such as finding the mass from the submerged volume, would test transfer.
- assets/sims/fy4/fy4-17/sim.js — The simulation computes noste from ρVg, and the syrjäytetty water's weight is never shown. The claim "noste = syrjäytetyn veden paino" therefore rests on theory. A sentence in Johtopäätös or Mallin oletukset could say so.

## Checked
- Learning path from pressure difference to Arkhimedes to floating; opening question answered (ship, steel ball); slot goals covered, air included.
- Predictions come before evidence and the experiments can refute them; variables locked; per-option feedback repairs the misconceptions.
- Theory figures sit beside their text and are legible at 390 and 1280 px.
- Worked example is staged, symbolic first, FBD before equations.
- fbd plan: identify (check-1), equations, draw (check-3); each distractor has one error that its feedback names.
- Exit ticket tests the core idea.
- Simulation controls and readout usable at 390 px; steel held and mercury float tried in preview.
- Exercise set not judged (reviewed separately).
