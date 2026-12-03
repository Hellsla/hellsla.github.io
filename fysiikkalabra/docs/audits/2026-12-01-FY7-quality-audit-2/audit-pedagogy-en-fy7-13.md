VERDICT: PASS
CONTENT-HASH: 6d253dcac3d8c893

## Blocking
(none)

## Polish
1. lesson.md "Grating" / hook — The opening question (why a plain-looking film draws a row of dots) is never answered in words. The lesson never says the film carries fine, evenly spaced lines, that is, that it is a grating. The reflect item asks the student to return to the question, but no text gives the link. Fix: add one sentence in "Grating" saying that such a film is a grating with a spacing of a few micrometres. (Minor)
2. lesson.md, slot goals — The slot clarification names "interference in thin films", and the lesson has nothing on it. If the thin-film chapter in the course plan owns it, this is correct, but the chapter should say so. Otherwise this is a gap. (Minor)
3. lesson.md "Diffraction at a slit" and "White light" — Both self-check boxes (`pysahdy`) come right after a paragraph that states the answer in almost the same words ("the central region widens", "red deviates most"). They test copying, not reasoning. Fix: move the question before the paragraph or change the situation (a slit of $0.5\,\text{mm}$ against $5\,\mu\text{m}$). (Minor)
4. inquiry.json `koe-1`/`koe-2` — The sim only computes $d\sin\theta = k\lambda$. The predictions can be refuted, so this is not Blocking, but the slit-width claim, which is half the opening misconception, is never investigated. It is only asserted in the text and check-1. Accepted for a one-lesson workload. (Minor)
5. inquiry.json `mittaus` — The task asks the student to estimate the uncertainty of the result, but the numeric field checks only 532.7 nm. The uncertainty step is seen only in the solution, so nothing repairs a wrong estimate. Fix: put the uncertainty into an `explain` criterion or a second field. (Minor)

## Checked
- Learning path: the prerequisites (waves, light as an EM wave, dispersion) are retrieved. The path runs from hook through two predictions, two experiments, theory, a staged example and a transfer task to the checks. It follows a one-hour lesson. The core path is lean, with the recap, error-spotting, `check-3` and the extra experiment optional.
- Predictions: the three options each hold a real misconception (sparser/denser, prism order, same angle). Each option's feedback repairs it and cites model values, and is revealed only after 3 records. Both experiments lock the other parameters and vary one.
- The conclusion `explain` comes after both experiments. Its criteria are observable and match the question, including the $d\sin\theta_1 = \lambda$ invariant.
- The worked example has six stages, each with one step and a reasonableness check. Its arithmetic is correct (647 nm). It does not repeat the exercises.
- Variation: `mittaus` (an interpret task with an uncertainty table) and `siirto` (a DVD) are authentic and have three hints and mistake values. The mistake values are plausible.
- Check 1 is a concept check with misconception distractors. Check 2 is a calculation. Check 3 is explain, with a model answer and criteria. The exit ticket tests the unit conversion and coherence.
- Safety text about the laser is present. Model values are called model values.
- No answer is disclosed before the student acts. The hook question does not leak.
- Figures: not inspected as captures (none supplied). The aria-labels give a reader who cannot see them the same data without giving away any answers.
- Exercises: not judged (a separate review).

## Scores
- 2 Conceptual clarity: 4. The terms are right and the grating/prism contrast is explicit. The film-as-grating link is missing (Polish 1).
- 3 Pedagogical effectiveness: 4. Predictions and experiments are well controlled; the two self-checks are trivial (Polish 3).
- 4 Exercise quality and variety: 4. Judged from the lesson's tasks only. The transfer and interpret tasks are varied, and the feedback repairs misconceptions.
- 5 YO readiness: 4. Uncertainty, a data table, a unit conversion and an unfamiliar reflection grating are all present.
- 6 Experimental reasoning: 3. Variable control is good, but the sim only evaluates the formula, and the slit claim and the uncertainty estimate are not tested (Polish 4, 5).
