VERDICT: PASS
CONTENT-HASH: 921c6798cb389653

## Blocking
(none)

## Polish
- inquiry.json `simulaatio`/`koe-1` — the sim displays NuDat data, and the readout's "Previous decay" equation and "Decays next by" already state the rule. A student can fill the table without comparing rows. Fix: hide the previous-decay equation until the student has recorded two rows, or ask for the predicted next Z before pressing Decay.
- inquiry.json `ennuste-1`/`ennuste-2` — both are "refuted" by the same lookup, and the model feedback calls the sim "the data of the model". Fix: one sentence at the experiment saying these are database values, not a simulated decay, so "refute" is not read as a physical experiment.
- inquiry.json `gammaspektri` — the figure shows a step at about 1050 keV and a falling background that are never explained. They invite a question the lesson does not answer. Fix: add "the step and background come from the detector, not from the nucleus" to the text.
- inquiry.json `gammaspektri` — the text says the nucleus emits both photons "one after the other in almost every decay", which hands over the cascade the student is to deduce. Fix: say only that the two peaks come from the same decays, and let hint 2 give the cascade.
- inquiry.json `hook`/`pohdi` — the hook asks why americium also gives off gamma, but the lesson gives only a general reason (excited daughter) and the americium numbers are never shown. Fix: give one line in `pohdi`'s model: Np-237 is left in an excited state after alpha decay.

## Checked
- Path: prerequisites (photon energy, level differences) are reviewed in `kertaus` and reused; the opening question is answered in `johtopaatos` and `pohdi`; the slot's goals are met (alpha, beta and gamma equations, gamma levels), with nothing extra.
- Predictions come before the evidence, they are argued (`justify`), and every wrong option's feedback repairs its misconception (electron in the nucleus, "negative particle lowers Z", A falls in beta decay).
- Workload fits an hour: one sim experiment with 15 rows, one interpret task, a worked example in 6 stages and 3 checks, with the extras optional.
- Gamma spectrum (fig-2, 390 px): legible. The peaks are labelled with energies, so the task is reading and adding; the figure does not state the answer. The theory level diagram sits after the task.
- Sim (390 and 1280 px captures): chart, nucleus picture, Decay, slider, Speed and Reset are clear. The colour legend is given in text, so colour is never the only cue. Its text sits behind the named boxes. The 1280 px lab layout puts the sim beside the experiment.
- Staged example (Cs-137): given, principle, formula, conversion, substitution, result and reasonableness are separate, and the unit conversion is shown by substitution.
- Misconception box and the common-mistake feedback (the `virhe` and `siirto` tasks) are real and specific. The exit ticket tests the core ideas (decay equation, Z and N).
- The explain criteria in `johtopaatos` and `tarkistus-3` are observable and match the questions.
- Language: the English reads naturally. Glossary terms (nucleon, isotope, alpha, beta and gamma decay) are used correctly.
