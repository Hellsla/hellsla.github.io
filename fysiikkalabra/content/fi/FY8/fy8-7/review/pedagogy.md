VERDICT: PASS
CONTENT-HASH: d783013350327a0b

## Blocking

## Polish
- inquiry.json johtopaatos `model` — the model answer cites "valinnaisen kokeen 3", but the explain item is `after` koe-1 and koe-2 only, and its prompt and criteria never ask about mirrors. A student who skipped koe-3 meets an unexplained claim. Fix: drop the sentence from the model answer, or add koe-3 to `after` and a criterion on mirrors.
- inquiry.json hook/herata — the opening question asks why the beam is narrow and monochromatic, but the core investigation (koe-1, koe-2) covers only threshold and inversion. Narrowness is met only in the Teoria text on mirrors; the reflect item that returns to the question is optional. Fix: make `pohdi` core, or add a one-line mirror cue to the conclusion prompt.
- inquiry.json ennuste-1 — "kolme energiatasoa" and "kynnys" are not yet explained when the student predicts. The justification field makes this arguable, and the feedback repairs it, so this is only a note. Fix: one phrase in the prompt, for example "ylätaso pitkäikäinen".
- lesson.md Kvanttirakenteet — the qdots figure repeats the data table of the "Kvanttipisteiden värit" task, which comes earlier in Tutki. This weakens the later discovery a little, but the task asks for a derived conclusion, so it is acceptable.

## Checked
- Path: prior chapters are named and the slot's goals (stimulated emission, inversion, quantum structures, optional tunnelling) are covered, with no extra content. The workload is one hour: 2 core predictions, 2 core experiments, 1 interpret task, 2 optional.
- ennuste-1 and ennuste-2 can be refuted by the model values (mirrors are locked, only P varies, min 4 and 3 match the listed powers). Each distractor's feedback cites those values and repairs one misconception.
- Sim at 390 px: picture, level bars with the 50 % mark, graph with the model curve and current point, and the readout are clear. The text is behind the three closed boxes. The model numbers are called model values.
- Figures (processes, inversion, cavity, qdots, rate-graph): each sits after its paragraph, and its description carries the same data without giving away a prediction. The inversion figure is legible.
- Worked example: 7 stages, one step each, symbolic first, units checked. It is not repeated by the pysahdy checks or by the transfer task.
- Etsi virhe, siirto (hints and mistakes with feedback), tarkistus-1 to 3 (misconception-based distractors, observable criteria) and the exit ticket test the core ideas.
- The misconception box (laser danger is about power and focusing, not photon energy; absorbed-then-two-photons) is correct and useful.
- Finnish: terms match the glossary and the case after number+unit is right. No error found.
- The exercise set was not judged (reviewed apart).
