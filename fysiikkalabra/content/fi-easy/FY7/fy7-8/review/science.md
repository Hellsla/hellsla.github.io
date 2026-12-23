VERDICT: PASS
CONTENT-HASH: 820fd8a081f08c91

## Blocking

## Polish
- lang/fi-easy.json:2289, inquiry.json:108 and sim.js:267 (`P_h > P`) — the transfer is declared impossible at R I ≥ U, so also at equality, which the sliders reach (60 kV, 300 MW, 300 km: P_h = P = 300 MW), where "greater" is false — "vähintään yhtä suuri kuin"; label `P_h ≥ P`.
- assets/sims/fy7/fy7-8/sim.js:212 — the town side reads 20 kV even when nothing arrives, and although the line end has only U − R I (88 kV at 100 kV, 200 MW, 150 km) — hide the label in the impossible state; say in `model` that the step-down ratio is taken to give 20 kV.
- lesson.md:238 — "Kaksinkertainen siirtojännite pienentää häviöt neljäsosaan" holds at the same power, as the theory says — "Samalla teholla kaksinkertainen …".
- inquiry.json:108 — in the transformer view one drawn loop stands for 50 turns, which is not said — add it to `model`.

## Checked
- All 37 numbers of lesson-answers.py recomputed from the task texts with my own formulas: agree; also 20.0 V and √3 ≈ 1.73.
- Worked example: symbolic first, 1980 turns, 81.8 → 82 A, 9.0 MW on both sides, rounding justified.
- Line view run on this language's page at eight settings: I, P_h, share, delivered power and ratio match my model.
- The changed code: at R I ≥ U `Ph` and `osuus` are null, delivered power 0 and the text says the transfer fails; correct.
- Transformer view run at four settings: U₂, I₂, P, I₁ match, small currents shown (0.00287 A).
- koe-1 isolates U (view, P, l locked); the measured keys exist at 50, 100, 200 and 400 kV: 96, 24, 6.0, 1.5 MW.
- Choices: exactly one correct option each, feedback right; numeric mistakes reproduce the errors they name.
- DC case, resistive load, two-wire model and √3 U I cos φ: conditions stated, inside FY7.
- Simplified text and exit ticket read in full against the Finnish: no condition or causal step lost.
- tarkistus-3 model answer: 230 V is the voltage of the sockets; not called safe.
