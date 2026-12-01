VERDICT: PASS
CONTENT-HASH: 6e86a970e05d60f2

## Blocking

## Polish
- inquiry.json pred-1 prompt — the opening premise "speed after 1.0 s is about 10 m/s" hands the student the g value that experiment 1 then asks them to compute (Δv/Δt = 9.81); the prediction still refutes wrong models, but a premise of "about 10 m/s" makes the experiment's numeric question a near-confirmation. Consider saying only "after 1.0 s it has some speed v1" — fix optional.
- inquiry.json exp-1/exp-2 — in a vacuum the sim only evaluates v = g t, so these experiments show the model's arithmetic; the model answer already says so honestly, and exp-3 (emergent air drag) carries the real discovery. Keep that caveat visible.
- inquiry.json exit ticket — a plain one-formula substitution (Moon); adding "why is the ratio the same for any mass" would test the core idea beyond the formula. Optional.
- lesson.md "Mass does not affect falling" — "the reason is explained later in connection with forces" is fine for FY1, but the 1 kg / 5 kg figure shows the claim as fact before the student has met evidence if read ahead of Tutki; acceptable because theory is gated to the later stage.
- Exit/stage names in the interface (Teoriatiivistelmä in the packet's captures) differ from the house name "Teoria"; check with the visual reviewer.

## Checked
- Path: prerequisites (s = vt, slope) match fy1-5 and the graphing chapter; hook question is answered by the experiments, goals v = gt linear model and mass experiment both covered, nothing extra.
- Predictions (speed growth, mass) can be refuted by exp-1, exp-2; exp-3 adds the air effect, resolving the hammer/feather hook.
- Variable control: each experiment locks all but one parameter; min 3 rows; option feedback repairs the specific misconception.
- Simulation capture at 390 and 1280 px: picture, controls and readouts clear; text behind closed boxes; lead under 30 words.
- Figures (free-fall at 390) legible, labelled in LaTeX, to scale; description gives data without the answer.
- Worked example has seven staged steps, symbolic before numeric, unit conversion explained, reasonableness check.
- Common-mistake values in numeric tasks are real slips (19.6, 29.4, unit not converted, g from Earth).
- Check tasks: concept distractors misconception-based (constant speed, curve, descending line, g as speed); explain criteria observable.
- Model values consistent with the sim (0.1 kg: 10.5 m/s; 10 kg: 37.5 m/s at 4 s verified).
- Workload one lesson; optional data task and reflection are optional.
