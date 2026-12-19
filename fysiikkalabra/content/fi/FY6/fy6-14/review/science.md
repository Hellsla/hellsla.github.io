VERDICT: PASS
CONTENT-HASH: 0573260dcf9819c2

## Blocking

## Polish
- lesson.md:107 — The new text is correct, but it never says where the excess 2,5 V goes. The tarkistus-3 model answer (inquiry.json:601) says it: across the internal resistance and the wires. Fix: add "joten ylimääräinen jännite jäisi pariston sisäisen resistanssin ja johtojen yli".
- lesson.md:17, :107 — From round 1: the filament limits the current because it has a resistance at all; the resistance growing with heat only adds to this.
- lesson.md:173 — From round 1: the pysähdy answer restates I_k ∝ G and gives no cause.
- lessons/FY6/fy6-14/lesson-answers.py — From round 1: the comments "koe 3" and "koe 4" are swapped compared with inquiry.json.

## Checked
- Delta 88e300b0a8..HEAD: lesson.md:107, the tarkistus-3 model answer, and the sim's head() drawing. The text now agrees with (4,5 − 2,0) V : 1 Ω ≈ 2,5 A. The criteria still match.
- sim.js: only the arrowhead shape and fill changed. The models, the solvers, IMAX_LED and the simState keys are unchanged. The 1280 px capture: arrows run from + through R and the LED to −. Readouts 9,40 mA, 1,90 V, 3,10 V and 17,8 mW.
- My own solver, koe 1: U_D is 1,77…1,94 V and I is 0,70…21,4 mA. From 3 to 6 V, I and U_R grow 3,55×, so ennuste-1 holds.
- Koe 4: Si 0,71 V and 13,0 mA, red 1,90 V and 9,40 mA, blue 2,87 V and 6,44 mA.
- Panel: maximum power point at 26,8 Ω (27 Ω in whole ohms), 4,96–4,98 V, 184 mA, 0,918 W. The powers at 10…300 Ω are 0,40…0,12 W. U_t is 6,00, 5,72 and 5,36 V, and η is 15 %.
- Figures: the diode curves reach 30 mA at 0,744, 1,955 and 2,966 V, as the model gives. I_k, U_t, the maximum power point and the 6,0 = 4,0 + 2,0 V bar match the model.
- Example: 200 Ω, 0,080 W, power balance, 18 mA. Etsi virhe: 350 Ω and 15,6 mA. Kertaus and pysähdy: 200 Ω and 150 Ω. Siirto 24,76 W, and its mistake values are right.
- Each experiment varies one parameter; its measured keys are in simState.
- Exactly one option is correct in each item, and the distractors' feedback is right. The exit ticket and summary agree with the theory, and the model's limits are stated.
- The hash was the same at the start and at the end.
