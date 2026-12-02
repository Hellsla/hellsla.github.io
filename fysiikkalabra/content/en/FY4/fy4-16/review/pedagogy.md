VERDICT: PASS
CONTENT-HASH: 53c0b19efc77a393

## Blocking
(none)

## Polish
- lesson.md "First the free-body diagram, then the tool" — the paragraph is about 190 words (limit about 120), and it brings in the momentum tool, which the lesson does not use. Split it in two and move the momentum sentence out.
- inquiry.json `kelkka-taulukko` — the prompt tells the student to compute x1+x2, so the invariance is handed over. The hook also states that the stopping points are equal. Predict 2 asks only about speed, so the student never commits on the stopping distance, the lesson's central result. Ask "what do you expect for the stopping distance?" in the prediction and let the table question say "compare the rows".
- Repetition: the lift at a steady $2.0\,\text{m/s}$ appears in pred-1, in the theory pysahdy and again as check-1, almost word for word. Change check-1 to an accelerating-down or slowing-while-rising case. Scale readings are the lesson's strongest misconception, so check-1 should test transfer.
- Order: the Key idea says "first the diagram, then the tool". The worked example and several solutions (hissi-data, siirto) have the Principle (tool choice) stage before the Free-body diagram. That matches the exact order the slot asks for only loosely. Put the diagram first, or say that the tool is chosen from the question.
- Hook and workload: "through the window you can see a skydiver" from a shopping-centre lift is implausible and reads as a patchwork of three scenes. The page carries 2 predictions, 2 data tasks, an explain, the example, the draw task, siirto, about 30 exercises, 3 checks and the exit ticket. That is probably over an hour, so make some exercises optional. "Sledge" in kertaus should be "sled".

## Checked
- Opening question is not answered before the student commits. Both predictions are revealed after theory and each wrong option repairs a real misconception.
- Table values recomputed (v and x2 for 30°, 20°, 10° at h=6 m, μ=0.10): consistent. The sums are 60 m. The lift graph values 650 N and 550 N give a = 1.02 and −0.64 m/s², as in the mistakes.
- The experiments (graph, table) can refute pred-1 and pred-2. The data are labelled as invented or model values, and the conclusion says so.
- The fbd plan (draw, equations) is met: `piirra` with `draw: true` and `model_figure`, and equations tasks hissi-data, siirto, check-2. The solutions' diagrams precede the equations.
- Figures (hero, kolme, hissi graph at 390 px) are recognisable, uncluttered and use red/blue/orange together with symbols and line style. Their descriptions give the data without the answer. The hissi graph is readable, but 650 N sits between grid lines, so the tolerance (3 %) is needed.
- The worked example has the seven stages, one step each, with a reasonableness check and a cross-check by the equation of motion.
- The siirto numbers (60.5 kJ, 1.0 kN average force, a ≈ 3.1 m/s²) are consistent. The mistake values are plausible slips.
- Exit ticket tests the core ideas (the normal force does no work, tool choice, mass cancels). Explain criteria are observable.
- Phone: no clipping seen in the 390 px captures. The exercises and solutions at 1280 px were not opened (the exercise set is reviewed separately).
