VERDICT: PASS
CONTENT-HASH: e551d4b230f0c407

## Blocking

## Polish
- [Minor] Kirjaa while the measurement settles (templates/inquiry.js, lang/fi-easy.json `exp_no_value`; judged from source, no capture of the message) — the refusal says "Simulaatio ei anna mitattavaa arvoa.", which does not tell the student to wait. The readout ("mittaus tasaantuu…") and the experiment instruction do say it, so nothing is blocked. In a later shared change, something like "Mittaus vielä tasaantuu. Odota hetki ja paina Kirjaa uudelleen." would be clearer.

## Checked
- Delta: sim.js withholds pMeasured from simState and from table rows while settling; the test assertions changed.
- Opened fy3-10-sim-390 and sim-1280 (settling: readout "mittaus tasaantuu…", bar without a number), sim-t25-390, sim-t50-1280 and sim-t100-1280 (values shown).
- Opened fy3-10-exp-exp-1-390-1 and -2 (instruction, locked controls, record button, empty table), lab-1280 and contact-1.
- Canvas labels, gauge, bar, readout and controls are unclipped and readable at both widths; no layout change. No lesson text or figures changed.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
