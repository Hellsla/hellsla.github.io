VERDICT: FAIL
CONTENT-HASH: d2f1285de9df4a8f

## Blocking
- inquiry.json:312 (`tarkistus-3`, model answer) — **A**: "lowered at the destination to a safe 230 V" calls mains voltage safe. 230 V can kill: FY6 *Sähköturvallisuus kotona ja työssä* teaches that tens of milliamperes through the body can be fatal and that even a lower voltage is not always safe. The student self-assesses against this sentence. — Drop the word, e.g. "and lowered at the destination to the 230 V of the sockets in homes".

## Polish
- lang/en.json:2282, inquiry.json:108 and sim.js bar label `P_h > P` — the sim declares the transfer impossible at R I ≥ U, so also at exact equality, which the sliders reach (20 kV, 50 MW, 200 km: P_h = P = 50 MW), where "greater" is false — "the loss would be greater than the power sent" → "at least as great as"; label `P_h ≥ P`.
- assets/sims/fy7/fy7-8/sim.js:134 — the town side always reads 20 kV, even when nothing arrives (impossible state) and although the line end has only U − R I (88 kV at 100 kV, 200 MW, 150 km) — hide the label in the impossible state, and say in the model box that the step-down ratio is assumed to be adjusted to give 20 kV.
- inquiry.json:31, 35, 39 — the chapter is called *Generator and alternating current*, but its title (and lesson.md) is *The generator and alternating current* — use the title.

## Checked
- One script recomputed all 37 numbers of lesson-answers.py with my own formulas: all agree; the stop-and-think value 20.0 V and √3 ≈ 1.73 too.
- Worked example: symbolic first, 1980 turns, 82 A, 9.0 MW on both sides; rounding reason right.
- Sim run in the browser on this language's page: 50/100/200/400 kV give I 4000/2000/1000/500 A, P_h 96/24/6.0/1.5 MW, 48/12/3.0/0.75 %; readouts, bars and simState agree.
- koe-1 isolates U (P, l locked); every measured key exists at the values asked.
- Predictions, retrieval, error-spotting and check-1: exactly one correct option each; distractor feedback right.
- Numeric tasks 720 kW and 0.261 A, their mistake values, hints and solutions right.
- Transformer law, DC case, P_h = R I² with U not across the line, two-wire model and three-phase formula: conditions stated, inside FY7.
- English text read in full against the physics: terms (turns ratio, rms, line voltage, active power, power factor) and decimal points right; same physics as the Finnish.
