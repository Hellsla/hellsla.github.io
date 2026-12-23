VERDICT: PASS
CONTENT-HASH: d9849dde2d8d266b

## Blocking

## Polish
- lesson.md "A uniform field between plates", paragraph "Why does the force not grow..." — one dense 9-sentence paragraph on a hard idea (sideways components cancelling) with no figure of its own — split it in two, or add a small figure of the forces from plate strips near and far from the ball.
- lesson.md "The field from the voltage of the plates" — the profile graph's text ("7 cm", "50 kV/m") is placed after the formula and sits in the paragraph with the air-purifier and thundercloud values; move the real-world values into their own short paragraph so that the limit of $E = U : d$ stands out.
- inquiry.json `ennuste-1` — the prompt says "far from the ends of the plates", which already tells the student the edge effect is excluded. Fine for fairness, but a short note "(the model holds only here)" in the reflection would link it to experiment 4, which is optional.
- inquiry.json `tarkistus-3` (explain, optional) — criterion 4 accepts "the short distance to the plate" as an alternative to $E = U : d$; those are two different arguments, so a student could earn the point for either. Name which one is expected.
- inquiry.json `koe-2` question — the table answer 50000 N/C is fixed to the initial state; state in the prompt that the ball stays at the same place, to avoid doubt if the student moves it.

## Checked
- Path: hook, then Coulomb retrieval (optional), two predictions, sim, four experiments (the fourth optional), conclusion, theory, example, error spotting, transfer, checks and exit ticket. It matches the two LOPS goals (field, uniform field, E = F : q, E = U : d), and the opening question is answered only after the commitment.
- Prediction 1 can be refuted: the model gives a constant 100 µN at every height, and the three wrong options each get their own number-based repair (point-charge Coulomb thinking, "greatest halfway", sign asymmetry). Prediction 2 is likewise testable (200 to 100 µN), and the 1/d² distractor is repaired by naming Coulomb's law as the point-charge case.
- Variable control: each experiment locks all but one variable, and h ≤ d − 0.5 holds in the koe-3 start. The tables carry exactly the quantities needed, and E = F : q and Ed = U emerge from the student's own rows, not from a displayed E.
- Sim: the field comes from 40 strips per plate, not from an equation. The capture shows a legible readout, a force arrow, and "How to use", "Assumptions" and "How the calculation works" behind named boxes. The 1280 px layout has the sim beside the experiments.
- Prediction figures: graph options in the 390 px capture are legible, and they show the shape only, with no values that give the answer away.
- Worked example: seven single-idea stages (given, principle, formula, conversions, substitution, answer, reasonableness). The numbers check out (n = 3.0), and it is not repeated by the transfer task (inkjet, a = qU : md).
- The find-the-error item has a real misconception (a unit slip), and each distractor's feedback names its own error. Tarkista 1 and 2 have misconception-based distractors, including the field-line density versus curvature mix-up.
- Exit ticket: U : d calculation, and why field lines do not cross. Both test the core ideas.
- Workload: about one lesson, since the core path has two predictions, three experiments and one conclusion, and the rest is optional.
- Language: the English is clear and the units are consistent. The Finnish version and the exercise set were not judged here.
