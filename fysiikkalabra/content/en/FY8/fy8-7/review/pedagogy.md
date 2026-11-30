VERDICT: PASS
CONTENT-HASH: 88ddf48a88710cdc

## Blocking

## Polish
- inquiry.json ennuste-2 (prediction 2) — the answer ("at most a half") needs stimulated emission, which a student meets only in Theory after the experiments; the prompt gives no hint of it, so the prediction is close to a guess and the argument is thin. Add one clause to the prompt, for example "a photon of the pump light can also make an excited atom emit", or let the feedback carry it as now but name the idea in the prompt.
- inquiry.json koe-3 (optional) — the mirrors, which explain the beam, the directionality and the threshold, are tested only in an optional experiment without its own prediction, yet the conclusion's model answer relies on it. Make it a core step, or drop that sentence from the model answer so a student who skipped it is not left short.
- sim at 390 px (capture #2) — three separate closed boxes plus "Assumptions of the model and explanation" repeat each other, and the lead text sits below them. Merge the duplicate box so it is Käyttöohje, Mallin oletukset and Laskennan selitys only.
- inquiry.json siirto — the task asks for "heat produced in the fibre" but the text says the energy stays as internal energy. Ask for "the power that goes into the internal energy of the fibre and is transferred as heat to the surroundings", or say that in the solution's principle.
- inquiry.json johtopaatos criteria — criterion 1 ("beam only after a certain pump power, then grows steadily") duplicates what the table shows. Ask the student to give the threshold value from their own table so the criterion is observable.

## Checked
- Learning path: prerequisites (levels, standing waves, LED energy gap) match the opening; the question is not answered before the student commits.
- Slot goals: stimulated emission, inversion, mirrors, quantum structures, solar cells and qubits are covered; tunnelling is optional as the slot says.
- Prediction 1 can be refuted by the model (threshold about 1.22 W); I checked the values quoted in the feedback against the model formulas.
- Experiments lock the medium and mirrors and vary only P; min counts are fitting.
- Option feedback repairs the misconception; the distractors are real.
- The quantum-dot interpret task has good distractors (inverse proportionality, "more atoms"), and the theory figure repeats the data only after the task.
- Worked example is staged in seven steps; its solution is symbolic first, with a reasonableness check.
- Find-the-error and the fibre-laser transfer task have three hints and real mistake values; the solutions follow the seven steps.
- The simulation is legible at 390 and 1280 px; the layout is one column with the sim beside the experiments.
- Workload is about one lesson, since the extras are optional.
