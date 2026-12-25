VERDICT: FAIL
CONTENT-HASH: d547235d91688218

## Blocking
- content/fi/FY7/fy7-16/inquiry.json:273 — The core task `johtopaatos` asks how transmitter size affects the voltage, and its model answer is locked until `koe-1` and `koe-2` are done. `koe-2` is not core, so the page folds it into the closed "Lisää tutkittavaa" box below the conclusion (`tutki_split`; captures #13 and lab-1280). A student on the core path is asked about evidence they have not collected, cannot open the model answer, and is not told that the missing experiment is further down. Fix: set `after` to `["koe-1"]` and limit the prompt, model and criteria to distance. Move the coil-size conclusion (with its field-line reason) to a question or explain task after `koe-2` in the folded box. Marking `koe-2` core alone does not work: only two tasks stay visible, so the conclusion itself would fold.

## Polish
- assets/sims/fy7/fy7-16/sim.js — The graph shows the whole e₀(z) curve before anything is recorded, so prediction 1 and Koe 1 can be read off it. Draw only the current point and the visited values, or reveal the curve after Koe 1.
- content/fi/FY7/fy7-16/lesson.md:41 — The first sentence is awkward. Use: "Riittävä jännite saadaan, vaikka vain osa vuosta kulkee vastaanottimen läpi, mutta silloin lähetinkäämissä on kuljettava suurempi virta."
- content/fi/FY7/fy7-16/lesson.md:18,22 — The text names a green triangle showing the field direction, but in the 3 mm panel it is not visible (only in the 20 mm panel). Show it in both panels, or say "oikeanpuoleisessa kuvassa".
- content/fi/FY7/fy7-16/inquiry.json (koe-1 intro) — At 390 px the six nested lines at 3 mm are very hard to count. Ask the student to compare 10 mm and 20 mm, or to watch how the dark lines thin out.
- lang/fi.json (shared experiment status text) — "anna simulaation pyöriä" does not fit this still simulation. Drop that phrase for simulations without motion (shared change, not this lesson).

## Checked
- Learning path: the three devices build on the prerequisites and the opening question is answered; slot goals covered.
- Predictions 1–4: feedback repairs each misconception; experiments 1 and 2 can refute predictions 1 and 2.
- Simulation at 390 px (five settings): field lines, voltage and distance behave consistently.
- Measured data and the transfer task: the student acts on them; hints and mistake feedback fit.
- Worked example: seven stages, symbolic before numbers.
- Theory figures: beside or after their paragraphs, legible at 360 px.
- Checks and exit ticket test the core ideas.
- Workload fits one lesson. Exercise set not judged.
