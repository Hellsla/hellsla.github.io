VERDICT: PASS
CONTENT-HASH: 8233d9dd54a253f8

## Blocking
- none

## Polish
- lesson.md:13 — "how much of the electrical energy of each charge is transformed" reads as a per-charge amount, not a per-coulomb one — consider "per unit charge" (C as it stands, no wrong picture).
- assets/sims/fy6/fy6-4/sim.js:1019 — in the parallel mode the canvas shows "U1 = U2 = 6.00 V" from `sig(S.U)`, but the battery label shows 6.0 V from `tx(U,1)`. The precision differs, the physics does not — use the same format for both.

## Checked
- Recomputed every number of lesson.md, inquiry.json and exit-ticket.json in one script with my own formulas (Ohm, series sum, parallel reciprocal). All agree with the text and lesson-answers.py: 60 mA; 40.0 mA / 4.00 V / 2.00 V; 120 mA and 50.0 Ω; 12 ∥ 4 = 3.0 Ω; graph 300 Ω, 66.7 Ω, 50 Ω; worked example 30 Ω, 90 Ω, 0.10 A, 3.0 V, 0.033 A, 0.067 A, 6.0 V; error-spotting item 0.083 1/Ω → 12 Ω; transfer task 0.30 A, with mistakes 0.109, 0.60 (0.598 when the reciprocal is not inverted); check 2: 5.4 V, mistakes 3.6, 4.5 and 9.0 V; misconception section 0.20 A; exit ticket 115 Ω and 40 Ω.
- Definitions and models: total resistance, series and parallel agree with the glossary. Ideal battery and zero wire resistance are stated in the theory, the predictions, the worked example, the transfer task, check 1 and the sim's model box. The energy goes to internal energy and is transferred as heat (guardrail followed).
- The derivations of the series and parallel formulas from the current and voltage rules are correct. The formula section names the law.
- The graph is to scale: I checked the pixel coordinates of the series line and the parallel curve against R = 100 + R2 and R = 100R2/(100 + R2).
- Circuit figures (series, parallel, mixed, transfer task) show the right topology, the conventional current direction and the right battery polarity, and the labels match the text.
- Worked example and transfer-task solution: symbolic first, all seven steps, two significant figures justified, real reasonableness checks (current law and voltage sum).
- Predictions: each has exactly one correct option, and every distractor's feedback names the misconception and gives the right model values.
- Experiments: koe-1 and koe-2 lock mode, U and R1 and vary only R2. The `simState` keys I1mA, I2mA, U1, U2, ImA and R exist, and the shot of koe-2 at its initial state shows 60.0 / 60.0 / 120 mA and 50.0 Ω.
- sim.js `solve()` implements the lesson's model. The dots' speed is proportional to the branch current, so the branches add up to the main wire. The glow follows P = UI. The model box says the readings are model values, the drift speed is illustrative and the electrons move the opposite way.
- The checks (kettle in parallel, sharing of voltage, explain) and the model answers agree with the theory. The scope is inside the FY6 contents "vastusten kytkennät".
