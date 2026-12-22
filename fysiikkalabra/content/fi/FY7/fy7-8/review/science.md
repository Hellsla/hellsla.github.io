VERDICT: PASS
CONTENT-HASH: cdca5bf7585078fd

## Blocking

## Polish
- content/fi/FY7/fy7-8/lesson.md:218 — the summary's "Kaksinkertainen siirtojännite pienentää häviöt neljäsosaan" leaves the same power to be read from I = P : U; the theory states it — "Samalla teholla kaksinkertainen siirtojännite …".
- assets/sims/fy7/fy7-8/sim.js:66 (also :267) — at R I = U exactly (60 kV, 300 MW, 300 km) P_h = P, but the text says "suurempi kuin" and the bar "P_h > P" — "vähintään yhtä suuri kuin", "≥".
- content/fi/FY7/fy7-8/inquiry.json:108 — one drawn loop stands for 50 turns in the transformer view, which is not said — add it to the `model` text.

## Checked
- The three blocking items of the previous round are fixed: 230 V wording, small currents (I₁ = 0,00287 A shown), "samalla teholla" condition and the fixed-load note in `model`.
- All lesson, inquiry and exit-ticket numbers recomputed from the task data: agree.
- Worked example: symbolic first, 1980 turns, 81,8 → 82 A, 9,0 MW on both sides, rounding justified.
- Loss graph to scale: 24,5 % at 70 kV, 12, 3,0 and 0,75 %.
- Transmission view run at six settings: matches own model; impossible state at R I ≥ U.
- Transformer view run at five settings: U₂, I₂, P, I₁ match; the wires now meet the coils.
- koe-1 started from the transformer view: returns to the line view, view, P and l locked; 100, 200, 400 kV record 24, 6,0, 1,5 MW.
- Choices: exactly one correct option each; feedback physics and numbers right; numeric mistakes reproduce the named errors.
- DC case, two-wire model and √3 U I cos φ: correct, conditions stated, in scope.
- Transformer figure: current and flux directions consistent (secondary opposes primary); grid figure agrees with the text.
