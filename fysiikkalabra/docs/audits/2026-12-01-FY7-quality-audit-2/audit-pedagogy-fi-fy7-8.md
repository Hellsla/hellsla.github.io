VERDICT: PASS
CONTENT-HASH: 3534ea7a7a6528b4

## Blocking

(none)

## Polish

1. inquiry.json `ennuste-dc`, `koe-1` — the lesson's first prediction (transformer on a battery) is never tested by anything the student does: the only simulation is the transmission line, and the answer arrives from the theory text. The turns ratio and the DC/AC point are therefore taught, not investigated. Fix: keep as is for the core path (it is committed before the theory), but say in the reflect prompt that this prediction is checked against the theory, or add a small secondary experiment. (Minor)
2. inquiry.json `kertaus-induktio` — the retrieval asks for the effective value of 325 V, which the lesson hardly uses, while the idea the whole transformer rests on (changing flux induces a voltage) is not retrieved. Fix: ask the induction question through the transformer or phenomenon situation. (Minor)
3. lesson.md "Muuntaja tarvitsee muuttuvan magneettivuon" — the pysahdy repeats prediction 1 directly after the paragraph that states its answer, so it checks reading, not thinking. Fix: ask something new (for example, what the meter shows at the instant the switch closes). (Minor)
4. lesson.md "Todellinen kantaverkko on kolmivaiheinen" — brings in line voltage, power factor and P = √3·U·I·cosφ with no derivation or prior lesson, beyond the slot's goals; the following sentence says the lesson's calculations use P = UI. Fix: mark it as an extension or shorten it to the main-voltage remark. (Major, not blocking: it sits after the core path)
5. lesson.md "Jännite lasketaan vaiheittain" — about 130 words and four ideas (stations, the low-voltage net, safety, the charger). Split it, with the charger in its own paragraph. (Minor)

## Checked

- Learning path: induction, then the turns ratio, power conservation, loss and high voltage; the opening question is answered by the experiment and the theory; the goals are met.
- Predictions: prediction 2 can be refuted by koe-1 (3 or more records, only U varied, P and l locked); each wrong option repairs its misconception (U²/R, "same power so same loss").
- Experiment: the sim only computes the formula, but the heating wire, the bars and the 12 % → 0,75 % values make the I² dependence visible at 390 px; model values are named as such.
- Figures (390 px captures): hero, transformer, grid, charger and loss graph are legible, uncluttered, colour never alone; each sits by its paragraph.
- Worked example: seven stages, one step each, the check includes power conservation; it is not repeated in the tasks.
- Tarkista: check-1 distractors (speed, transformer adds power) are real misconceptions; the numeric check has useful mistake values; the explain criteria are observable.
- Exit ticket: the two questions test the turns ratio and the I² idea, with short model answers.
- Finnish and glossary terms are correct (muuntosuhde, suurjännite, siirtohäviö).
- Workload: one lesson; the optional items are marked optional.
- The exercise set was not judged (reviewed separately).

## Scores

- 2 Learning path / activities: 4 — a sound progression and a refutable prediction; the transformer's own mechanism is not investigated.
- 3 Lesson form: 4 — staged example and legible figures; one over-long paragraph and the three-phase extension.
- 4 Exercises and solutions: 4 — the lesson's own tasks and checks are well scaffolded with common-mistake feedback (the exercise set itself is not scored here).
- 5 Finnish: 5 — correct terms and cases, no corrections needed.
- 6 Phone usability: 4 — the 390 px captures show nothing clipped; the sim is clear with its text behind the boxes.
