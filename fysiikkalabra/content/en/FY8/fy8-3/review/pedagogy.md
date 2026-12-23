VERDICT: PASS
CONTENT-HASH: 85dd2ba51d0cfa7f

## Blocking

## Polish
- inquiry.json "simulaatio" (sim readout) — the 390 px capture shows two closed boxes with nearly the same name ("Assumptions of the model and explanation" and "Assumptions of the model") plus a loose line of intro text under them; the student cannot tell which to open — merge them or name the first one differently (e.g. "What the picture shows").
- inquiry.json "johtopaatos" — the model answer relies on optional experiment 2 (transitions to the ground state) while the `after` list is only koe-1 and koe-3; a student who skips koe-2 cannot reach that sentence from their own tables — mark it "if you did experiment 2" or drop the sentence.
- inquiry.json "koe-1" — prediction 1 can be settled by the formula alone; the sim only computes it. Ask the student to predict the next wavelength (n_u = 7) before pressing, so the table is used rather than confirmed.
- inquiry.json "ennuste-3" — the prompt itself lists the 10.2 and 12.1 eV thresholds, so option 1 (absorb and keep the excess) is the only tempting wrong choice. This is fair, but the distractor "raises the electron between levels 2 and 3" is near-duplicate of it; consider replacing it with "the photon is partly absorbed (10.2 eV) and 0.8 eV continues on".
- lesson.md "Common misconception" — the "negative energy means missing energy" point is also in check 1; fine, but the lesson text could say once that the Balmer 397 nm line is the 7 → 2 transition, because the student may count it as a fifth visible line.

## Checked
- Learning path: hook (four lines, can they be calculated) → recall → three predictions → sim → theory → example → transfer; each goal (levels, transitions, spectral lines, Bohr as historical stage) is taught and tested; wave-mechanical model only pointed to.
- Predictions commit before evidence; every option's feedback names the value that refutes or supports it and repairs the misconception (photon energy as a single level, evenly spaced levels, excess energy kept).
- Experiments lock mode and lower level, vary one quantity; koe-3 can refute prediction 3 (11.00 eV passes through, emerges from the rule) — the figures in prediction 1 are needed and legible at 390 px and do not give the answer away.
- Simulation at 390 and 1280 px: the Bohr picture, the level diagram and the three-part spectrum strip are readable; the orange triangle and the readout agree (3 → 2, 1.889 eV, 656.5 nm); wide layout puts the sim beside the experiments.
- Worked example has six single-step stages (given, principle, formula, conversion, substitution, answer, reasonableness); it is not repeated in the exercises (fy8-3 level 1 uses 5 → 3 only in the check, not the example 3 → 2).
- Transfer task has three progressive hints and two real mistake values (1.89, 2.74); the solution explains why the excess stays as kinetic energy.
- Checks: concept check has misconception distractors; explain criteria are observable and match the prompt; exit ticket tests the core idea (level difference, why Balmer is visible).
- Workload: 3 predictions (2 optional-ish), 3 experiments, one explain: about one lesson; optional items marked.
- Language: English reads clearly; glossary terms (ground state, excited state, ionisation energy, Bohr model) used consistently; Finnish not in this packet.
- Exercise set was not judged here (reviewed separately).
