VERDICT: PASS
CONTENT-HASH: 4c081d3d12c30a93

## Blocking
(none)

## Polish
- inquiry.json (ennuste-1, ennuste-2) — the feedback of the wrong options quotes numbers (155 km, 7,67 km/s, 3,65 MN) that the student has only if they ran the experiment. The reveal is gated by `min` 2, so this is fine, but ennuste-2's wrong-option feedback restates the answer rather than leading the student back to the table. Fix: open with "Katso koe 2:n taulukosta, muuttuiko kiertoaika" before the numbers.
- lesson.md:172 — "Astronauttiin ... vaikuttaa siis noin $605\,\text{N}$:n paino eli Maan gravitaatiovoima $F$" — "paino" and "gravitaatiovoima" are given as the same thing without saying so beforehand. Fix: "(paino) eli Maan gravitaatiovoima".
- lesson.md:213 — the Moon/Earth centre-of-mass remark (0,5 %) is beyond the slot; the sentence could be cut or marked as optional.
- inquiry.json (koe-1) — the numeric answer has a tolerance of 0,001, which also allows 7,671; the student cannot enter 7,67 by experiment more precisely than 0,01 km/s. Not a fault in practice, but the hint should say "kahdella desimaalilla" in the first hint.
- Workload is at the upper end (3 predictions, 2 experiments, data, 3 checks, exit ticket). The optional items (kertaus, virhe, pohdi) keep the core path at one lesson.

## Checked
- Learning path: the hook question (what keeps ISS up, why astronauts float) is answered in Ydinajatus and Painottomuus, and the exit ticket tests it again. It stays inside the slot: no Kepler, no potential energy, no ω.
- Predictions are separate from their evidence. Each experiment can refute its prediction: koe-1 refutes "straight down" and "smaller circle", koe-2 refutes the mass dependence, and ennuste-3 reveals after the theory section.
- Variable control is clean: koe-1 locks h and m and varies v; koe-2 locks h and v and varies m. The sim emerges from a numerical integration and is not drawn from a formula.
- Wrong-option feedback names the misconception (the "keskipakoisvoima" and "no gravity in space" options are repaired with evidence).
- Figures: the paino capture is legible (F, N and a in separate colours, labelled); the sim at 390 px has its readout and a collapsed model box, and nothing is clipped. The theory figures do not give away the predictions.
- Worked example has seven stages with one step each, including units and a sanity check. It differs from the koe-1 and siirto tasks.
- Transfer task (Hubble altitude) has three hints, the r versus h mistake feedback and a full solution.
- Tarkista: the concept check (v scaling) has misconception distractors; the drawing task has observable criteria and a model answer.
- Finnish: the case after number+unit is correct ($420\,\text{km}$:n, $2\,\text{h}$:ssa), and the glossary terms are used consistently.
- Exercises were not judged (reviewed apart).
