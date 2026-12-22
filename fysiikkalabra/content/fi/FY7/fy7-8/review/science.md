VERDICT: FAIL
CONTENT-HASH: 4f5b5a72a6969d95

## Blocking
- content/fi/FY7/fy7-8/inquiry.json:312 — A: the model answer of tarkistus-3 says the voltage is lowered "turvalliseksi 230 V:ksi". Mains 230 V can kill (FY6 *Sähköturvallisuus*) — write "laskea perillä kodin laitteille sopivaksi 230 V:ksi".
- assets/sims/fy7/fy7-8/sim.js:829 — A: fixed two decimals hide small currents. N₁ = 1000, N₂ = 50, R = 200 Ω shows I₁ = 0,00 A although P = 0,7 W (true 0,0029 A), against U₁I₁ = P — show I₁, I₂ and P with three significant figures.
- content/fi/FY7/fy7-8/lesson.md:72 (also :217; inquiry.json:108) — B: "Kun jännite kasvaa, virta pienenee samassa suhteessa" holds between the two sides of one transformer, or at the same power. The new transformer view shows the opposite, unexplained: N₂ 100 → 200 at a fixed load gives U₂ 46 → 92 V, I₂ 0,92 → 1,84 A, I₁ 0,18 → 0,74 A — in :72 write "Samalla teholla suuremman jännitteen puolella virta on samassa suhteessa pienempi", and say in the sim's `model` that raising U₂ at an unchanged load resistance raises current and power.

## Polish
- assets/sims/fy7/fy7-8/sim.js:848–854 — the wires end beside the core and do not meet the first and last turns — join them.
- assets/sims/fy7/fy7-8/sim.js:866 — one drawn loop stands for 50 turns, which is not said — add it to the `model` text.
- assets/sims/fy7/fy7-8/sim.js:810 — at R I = U exactly (60 kV, 300 MW, 300 km) P_h = P, but the text says "suurempi kuin" and the bar "P_h > P" — "vähintään yhtä suuri kuin", "≥".
- glossary.json, siirtohäviö — "muuttuu … lämmöksi" breaks the heat wording rule — "muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön".

## Checked
- All lesson, inquiry and exit-ticket numbers recomputed from the task data: agree.
- Worked example: symbolic first, 1980 turns, 82 A, rounding justified.
- Loss graph to scale: 24,5 % at 70 kV, 12, 3,0 and 0,75 %.
- Transmission view run at six settings: matches the model, impossible state right.
- Transformer view run at five settings: simState matches the ideal model.
- koe-1: P and l locked, only U varies; I, Ph and osuus correct at 50, 100, 200 and 400 kV.
- Predictions and choices: exactly one correct option each; feedback physics and numbers right.
- DC case, two-wire model and √3 U I cos φ: correct, conditions stated, in scope.
- Transformer and grid figures agree with the text.
