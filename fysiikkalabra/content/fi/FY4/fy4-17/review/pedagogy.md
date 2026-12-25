VERDICT: FAIL
CONTENT-HASH: 18fc366f5099614c

## Blocking
- assets/sims/fy4/fy4-17/sim.js:217 — The material-independent scale (7800·V·g across 130/160 units) makes most force arrows unreadable. At 390 px, held pine (Koe 1) shows G and F_p as dots and noste as a stub of a few pixels; birch and pine in Koe 2 are the same. At 1280 px, pine G is about 7 px. The force diagram the lesson asks students to read shows nothing for the light materials. — Keep one scale per volume for all materials, but make small forces legible (pine G at least about 25 CSS px at 390 px). For example, use `S = D.len / (2700·V·g)`, and draw arrows that do not fit with a visible break mark so a cut arrow is not read as a true length.
- assets/sims/fy4/fy4-17/sim.js:217 — `Math.max(7800, P.neste)` changes the scale when the liquid is mercury. In Koe 4 the steel cube's G arrow shrinks by over 40 % on switching from water to mercury although G stays 76,5 N. That supports the distractor "paino on elohopeassa pienempi". — Remove `P.neste` from the scale, and mark any arrow that does not fit as above.

## Polish
- content/fi/FY4/fy4-17/inquiry.json:113 — The prompt is hard to follow. Suggest: "Alumiinikuutiota pidetään tangolla kokonaan veden alla. Miten noste muuttuu, kun kuutio työnnetään syvemmälle?"
- content/fi/FY4/fy4-17/inquiry.json:465 (exp-4 mercury feedback) — "koko kuution upottaessa" is ungrammatical. Suggest: "kun koko kuutio on upoksissa, noste olisi $133\,\text{N}$".
- content/fi/FY4/fy4-17/inquiry.json:594 — Laskutehtävä is close to the worked example (floating wooden cube, mass given, submerged volume). Asking for the mass from the submerged volume would test more.

## Checked
- Path from pressure difference to Arkhimedes to floating; opening question answered; slot goals covered, air included.
- Predictions precede evidence; experiments can refute them; variables locked; option feedback repairs misconceptions.
- Steel and pine noste arrows are now equal in Koe 1 (previous finding fixed in that respect).
- Theory figures sit beside their text and are legible.
- Worked example staged, symbolic first, force diagram before equations.
- fbd plan: identify (check-1), equations, draw (check-3); each distractor has one error that its feedback names.
- Exit ticket tests the core idea.
- Simulation tried in preview at 390 and 1280 px (held pine, steel, steel in mercury).
- Exercise set not judged (reviewed separately).
