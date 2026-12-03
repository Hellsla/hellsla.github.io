VERDICT: PASS
CONTENT-HASH: 344e66f351c4c873

## Blocking

## Polish
- lesson.md:10 — "In a gas, they move freely and only rarely collide" leaves a picture of rare collisions (a molecule at room pressure collides about 10⁹ times a second) — "move freely and far apart, colliding only now and then with each other and the walls" or "spend most of their time far from each other". Minor, C/B border.
- lesson.md:88 — "At constant pressure the temperature does not change during a change of state" leaves out "pure substance" here; line 23 and the summary state it — add "of a pure substance". Minor (the condition is stated in the lesson).
- lessons/FY3/fy3-7/lesson-answers.py — only computes the recap task; the numbers of pred-1/pred-2 (1130, 565, 83.5, 167 s), siirto (188 W and mistakes 27.8, 11 300), check-2 (0.597 kg and mistakes 0.677, 4.04), the worked example (2.34 MJ/kg, 133 g) and check-3 (264 J) are hard-coded without a generator — add them. Minor (all numbers are correct, see Checked).
- lessons/FY3/fy3-7/sim.js:8 — the code comment says "the energy breaks the bonds between particles", against the guardrail wording the student-facing text follows — "changes the interactions and raises the interaction energy between particles". Minor, not shown to students.
- lessons/FY3/fy3-7/sim.js:764–833 — the canvas and readout strings are Finnish literals, so the English page shows Finnish text in the simulation (for the visual/i18n reviewer; not a physics error).

## Checked
- One script recomputed every inquiry and lesson number from the task data: recap 20.95 s / 0.048 s; 1130 / 565 / 83.5 / 167 s and r/s = 6.77; 167 kJ; r/(c·100 K) = 5.39; s/c = 79.7 K (the "0 → 80 °C" claim); worked example 2 343 750 J/kg, +3.7 %, 133 g; virhe 66.8 kJ; siirto 188.3 W (27.8 and 11 300 W mistakes); check-2 0.597 kg (0.677, 4.04, 0.54 kg); check-3 264 J, ratio 9.6. All agree.
- Guardrails: the constant-temperature claim carries "pure substance at constant pressure"; mechanism is interaction energy, molecules intact; part of r is pΔV work (about 7 %, "a small part" is right); condensation releases r m.
- Worked example: symbolic first (Q_h = Q_v → r = Pt/Δm); loss direction (too large r) is right; the invented data is labelled.
- Heating-curve figure: the ice and steam slopes are 1.97 and 1.96 px/px, water 0.98 px/px, a ratio of 2.0, which matches c 4190/2100 and 4190/2000. The aria-label says the plateau lengths are not to scale.
- Phase diagram: the melting curve slopes to the left (correct for water); the mountain point has a lower p and a lower T on the vaporisation curve.
- Sim: the piecewise model matches the lesson; the piston keeps p = 101 kPa, and the model box explains why (c_p of steam, what an open or rigid vessel would do); simState gives tMelt and tBoil.
- exp-1 locks m and varies P; exp-2 locks P and varies m. The slider steps reach 0.25 kg, 0.50 kg and 2000 W.
- Every prediction has one correct option, and its distractor feedback is right (Aino: losses; Cem: thermometer delay).
- check-1 and check-c2 have one correct option each. The conclusion and check-3 model answers and the exit ticket agree with the theory.
- Scope: within FY3 ("aineen lämpeneminen … olomuodon muutokset", latent heat of vaporisation experiment).

## Scores
- 1 Physics and mathematical correctness: 4. Every number, figure and model is right; one gas-model phrase is imprecise (Minor) and one restated condition is incomplete although the lesson states it elsewhere.
- 6 (physics) Experimental reasoning: 4. The balance method is modelled correctly, and the loss direction and controlled variables are sound. The worked example's data are invented and labelled, with no uncertainty estimate.
- Severities: every finding is Minor; none is Critical or Major.
