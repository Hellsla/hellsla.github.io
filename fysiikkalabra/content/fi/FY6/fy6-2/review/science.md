VERDICT: PASS
CONTENT-HASH: bdd5b71771634c6b

## Blocking

## Polish
- lesson.md:192 (photo caption) — "mittari kytkeytyy rinnan … ja mittaa sen jännitettä" holds only with the selector on a voltage range; on a current range the same probe placement is the short circuit the chapter warns about — add "jännitealueella" (or "kun valitsin on jännitealueella").
- lesson.md:314 (Tulos) — 0,0095 V rounded "to one significant figure, or two if the first digit is 1" gives 0,01 V; writing 0,010 V applies the two-digit rule to the rounded value, not the raw one. Defensible (rounding an error limit up, matching the 1,500 V reading's decimals), but one clause saying so would stop students copying the step blindly.
- inquiry.json koe-3 — `kytkenta` is not locked or recorded, but the intro asks the student to move the meter to the resistor; the table row "alue 2 V → OL" then cannot be told apart from the lamp rows. Add `kytkenta` to the recorded columns, or make the resistor step a separate question.
- inquiry.json koe-1 intro — "mitä mittarille tapahtuu?" with the ammeter across the lamp: in the model nothing happens to the meter (136,4 mA < 199,9 mA, so no fuse blows, and the reading only rises from 97,8 mA). Students may expect the blown fuse that the theory mentions. Consider "mitä mittari näyttää verrattuna sarjakytkentään?"
- sim.js:972 — the fuse blows as soon as the current goes past the display's maximum (0,1999 A), so a current range never shows OL. A real meter shows OL first, and its fuse takes more current before it blows. The model box states this, so it is level C; noted only for the record.

## Checked
- Recomputed every lesson number in one script with my own formulas: sim currents and voltages (97,8 mA; 0,10 A; 1,500 V; 3,000 V; 4,50 V series; lamp short 136,4 mA, lamp at 1,24 mW so it is dark; resistor short 272,7 mA, so the fuse blows), worked example 0,0275 V / 0,0095 V, siirto 152 % (mistakes 2 % and 17 %), 200 mA alternative 2,1 %, tarkistus-2 6,23 mV (mistakes 4,23 and 24,23), virhe 0,050 V, exit ticket 0,035 V. All agree.
- sim.js solve(): series, parallel and battery-across cases are right, the ideal battery is stated, the fuse opens the meter, the 4 mW lamp threshold works with 1–3 cells, and the polarity (red probe on the + side) gives positive readings in every position. The battery symbol has its long plate on the + side.
- Experiments: initial conditions isolate the varied `kytkenta` (koe-1, koe-2). simState gives ImA, UV and lamppu at those values; the 1280 px screenshot shows 97,8 mA.
- Predictions: exactly one correct option each, and every distractor's feedback is right and quotes the model values.
- Kertaus, virhe and tarkistus-1 options and feedback are correct, with one correct option in each.
- The error-limit formula and its range table are consistent. The manufacturer's limit is kept apart from the total uncertainty (guardrails).
- error-bands figure is to scale (6000 px/V; 1,47–1,53 and 1,490–1,510).
- The connections and wrong-connection figures, and the multimeter figure's ranges and jacks, match the text.
- The model answers (johtopaatos, tarkistus-3: 2 % reduction) and the exit ticket agree with the theory.
- Scope is inside the FY6 contents. Resistance is introduced qualitatively, ahead of fy6-3.
