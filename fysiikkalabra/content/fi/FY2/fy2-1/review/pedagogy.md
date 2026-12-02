VERDICT: PASS
CONTENT-HASH: fd396222f0aa58af

## Blocking
(none)

## Polish
- lesson.md:193 — "Kysytään sitä mekaanista energiaa $E_\text{lämpö}$, jonka kitka muuttaa..." names the asked quantity as mechanical energy, which blurs the point of the example — "Kysytään lämpöenergiaa $E_\text{lämpö}$, joksi kitka muuttaa osan mekaanisesta energiasta laskun aikana."
- inquiry.json pred-1 — the prompt gives the 981 J start and the table sum hints at the answer, so the prediction is cheap for a student who has met "energia säilyy"; ask for the ordering instead ("Onko liike-energia pohjalla suurempi, yhtä suuri vai pienempi kuin alussa?"), or keep it as a warm-up and let pred-2 carry the argument.
- inquiry.json workload — two predictions, two experiments, a data task, reflect, Etsi virhe, transfer, exercises, four checks and an exit ticket is near the upper limit of one lesson; mark `data` optional, since the exp-1 and exp-2 tables already cover the same conclusion.
- inquiry.json example/siirto solution — "ihmisen lihakset ovat tunnetusti tehottomia" is asserted, not shown; FY2 teaches efficiency later, so write "noin viidesosa energiasta päätyy hyötyyn (85 : 420)" instead.
- check-3 criteria — criterion 4 ("energian kuluminen = muuttuminen") is not asked by the prompt; the prompt names the ball, the energy forms and the law only. Add the phrase to the prompt or drop the criterion.

## Checked
- Path: prerequisite is only the kilo prefix (retrieval via the ball's mass); the opening question is answered by the final check; the slot's goals are met (mechanical, radiant, chemical, nuclear, conservation) with no E_k or E_p formulas (FY4).
- Predictions can be refuted by exp-1 and exp-2; wrong options' feedback names the misconception (energy "consumed", only mechanical, energy only in moving things).
- Experiments: friction and h0 locked, only t varied, sum column E shows the conservation; the lead names the values as model values.
- Sim at 390 px: picture, bar and graph, controls and the live readout are legible; the usage, assumptions and calculation boxes are closed, the lead is short.
- Figures (sailyminen at 390 px): bars to scale, total line, colour plus hatching for heat; the aria-label gives the same data without extra answer.
- Worked example has seven stages, one step each, the unit conversion is explicit, the check is physical; it does not repeat the exercises.
- Misconception handling: lämpö vs lämpöenergia is clarified without FY3's internal energy; "kuluttaa" is addressed in the text and the exit ticket.
- Checks: concept (nuclear, with distractors from the text), representation (friction), calculation (kJ to J), explanation with a model answer; the exit ticket tests the core idea.
- Finnish: terms agree with the glossary, case after number+unit is right ("$50\,\text{kg}$:n", "$981\,\text{J}$:na").
- Not judged: exercises (own review), the simulation's code.
