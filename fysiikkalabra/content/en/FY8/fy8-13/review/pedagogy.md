VERDICT: PASS
CONTENT-HASH: 5d7c13396d5778dd
SCOPE: delta numbers,teacher-figure from a428fc6abaefe6a4 base 9a71a93

## Blocking

## Polish
- inquiry.json `ennuste-3` — the prediction is a recall of a statistic and cannot be tested in the sim. Its reveal waits for the theory section, which is honest, but the justify box has nothing to argue from. Fix: add a one-line hint, for example the table of doses of earlier chapters, or mark it as an estimate, "Guess before you read".
- inquiry.json `simulaatio` — the photon dots fill the whole picture at r = 1 m and at 4 m, so their density does not show the inverse-square drop. Only the readout does. Fix: say in `howto` that the dots are decoration and the reading is calculated, or let the dot rate follow the reading.
- inquiry.json `virhe` — optional, though it is the only task on w_R and w_T before the exercises. Keep it, or move it to the core path.
- lesson.md "Worked example", Reasonableness — compares 4.0 mSv with the average radon dose without saying that the agreement is coincidence, since the energy 2.0 mJ was chosen. Fix: "the energy was chosen to give a result of this size".
- Workload — five stages, three predictions, two experiments, an example, siirto, three checks and 20 or more exercises. The optional items keep the core to about an hour. The reflection could be cut if the lesson overruns.

## Checked
- Path: the hook asks two things, where a Finn's dose comes from and how a worker keeps their dose small. Prediction 3, the theory and the table answer the first; experiments 1–2 and `siirto` answer the second. Both are answered only after the student commits.
- Prerequisites (ionising radiation, half-life) are named and used. The slot's goals are met: dose and effective dose, background and radon, and time, distance and shielding.
- Prediction 1 can be refuted: the model gives 10.0, not 20 or 40 µSv/h. Prediction 2 can be refuted too: 12 mm gives 10.0, not 0 or 20. Each wrong option's feedback names the misconception and cites the model values.
- Experiments lock the other variables, vary one, and need at least 3 rows. The sim states its simplifications (no air attenuation, no scatter) and calls its numbers model values.
- The sim at 390 and 1280 px: the controls are readable and the readout is clear. The text sits behind the named boxes. The lab layout is wide, with the experiments beside the sim.
- Figures: each sits beside its paragraph and has a full description. The `painotus` description gives the values but does not explain them. `tarkistus-2` needs its graph, and the description gives the data without the answer.
- The example has one step per stage, from given to reasonableness. It states the rough-model assumption, and `siirto` combines all three protections without repeating it.
- Misconception-based distractors: `tarkistus-1` and `siirto` (37.5, 25, 50, 750). The explain criteria are observable and match the prompts.
- The exit ticket tests the core ideas: gray against sievert, and the three protections.
- The Finnish wording and the exercise set were not judged (the lesson is the English edition; the exercises are reviewed apart).
- Delta (B 536) from a428fc6abaefe6a4; earlier checks stand. Dose-limit source now Government Decree 1034/2018, sections 13 and 14: one inline citation, no layout effect.
