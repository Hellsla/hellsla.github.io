VERDICT: FAIL
CONTENT-HASH: df0ca738ca9090b7

## Blocking
- inquiry.json:312 (`tarkistus-3`, model answer) — **A**: "Perillä jännite lasketaan turvalliseksi 230 V:ksi" calls mains voltage safe. 230 V can kill: FY6 *Sähköturvallisuus kotona ja työssä* teaches that tens of milliamperes through the body can be fatal and that even a lower voltage is not always safe. The student self-assesses against this sentence. — Drop the word, e.g. "Perillä jännite lasketaan kotien pistorasioiden jännitteeksi 230 V.".

## Polish
- lang/fi-easy.json:2282, inquiry.json:108 and sim.js bar label `P_h > P` — the sim declares the transfer impossible at R I ≥ U, so also at exact equality, which the sliders reach (20 kV, 50 MW, 200 km: P_h = P = 50 MW), where "greater" is false — "häviö olisi suurempi kuin lähetetty teho" → "vähintään yhtä suuri kuin"; label `P_h ≥ P`.
- assets/sims/fy7/fy7-8/sim.js:134 — the town side always reads 20 kV, even when nothing arrives (impossible state) and although the line end has only U − R I (88 kV at 100 kV, 200 MW, 150 km) — hide the label in the impossible state, and say in the model box that the step-down ratio is assumed to be adjusted to give 20 kV.

## Checked
- One script recomputed all 37 numbers of lesson-answers.py with my own formulas: all agree; the stop-and-think value 20.0 V and √3 ≈ 1.73 too.
- Worked example: symbolic first, 1980 turns, 82 A, 9.0 MW on both sides; rounding reason right.
- Sim run in the browser on this language's page: 50/100/200/400 kV give I 4000/2000/1000/500 A, P_h 96/24/6.0/1.5 MW, 48/12/3.0/0.75 %; readouts, bars and simState agree.
- koe-1 isolates U (P, l locked); every measured key exists at the values asked.
- Impossible state checked at 20 kV: 190 km gives 95 % loss, 200 km and more is refused.
- Predictions, retrieval, error-spotting and check-1: exactly one correct option each; distractor feedback right.
- Numeric tasks 720 kW and 0.261 A, their mistake values, hints and solutions right.
- Loss graph to scale (24.5 % at 70 kV, 12, 3.0, 0.75 %); transformer and grid pictures show the right parts, flux path and voltages.
- Transformer law, DC case, P_h = R I² with U not across the line, two-wire model and three-phase formula: conditions stated, inside FY7.
- Simplified text read in full: shorter sentences lose no condition (ideal, resistive load, same power, two-wire model) and no causal step.
