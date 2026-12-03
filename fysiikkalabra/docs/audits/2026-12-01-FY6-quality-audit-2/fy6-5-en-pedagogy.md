VERDICT: PASS
CONTENT-HASH: 717581791b04f4d7

## Blocking
(none)

## Findings (Critical / Major / Minor)
- **Major** — lesson.md "A bird on a wire": the lesson's opening question is answered by a model (bird = branch parallel to a wire piece of negligible resistance) that has no figure. Only a photo is given, and its caption admits the cable is insulated. Fix: add a small schematic (wire, two foot points, bird resistor in parallel with the wire segment, current arrows) after the first sentence pair.
- **Minor** — inquiry.json `ennuste-2`: the correct option is the only one that is fully formed ("changes only at the resistors, same on a wire"). It states the lesson's conclusion, so the prediction is guessable. Fix: put the claim in more concrete terms, e.g. "the reading at C is ... than at A", or add a plausible rival such as "it drops a little along every wire".
- **Minor** — inquiry.json `hook`, `pohdi`: the opening question has no committed answer. It is closed only by the theory paragraph and the optional reflect. Fix: make the retrieval/reflect item carry the bird question, or ask for a one-line guess in the hook.
- **Minor** — inquiry.json `koe-3` (optional) is the only experiment on the zero point. The graded check `tarkistus-2` and the slot clarification (potential at different points) rely on it. Fix: make it core, or add a zero-point step to `koe-2`, e.g. one zero-point change.
- **Minor** — inquiry.json `koe-1`: the sim only computes the formula it is predicting, so it confirms arithmetic, not an emergent result. The student's own sum $I_2 + I_3$ per row partly compensates. Fix: have the student also predict a number (e.g. $R_3 = 120\,\Omega$) before the row.
- **Minor** — inquiry.json `virhe`: the correct option is much the longest and contains the repair. Fix: shorten it to the idea, and move the numbers into the feedback.
- **Minor** — inquiry.json `siirto`: the task ends with a "negligible current", not a number. Fix: add a final step, "How large a current flows through the bird, if its resistance is $2.0\,\text{k}\Omega$?" (it reuses the retrieval item).
- **Minor** — exit-ticket.json: both questions are one subtraction, so neither touches potential or "current not used up". Fix: replace one with a potential or zero-point question.
- **Minor** — lesson.md "Worked example": the numbers give $V_B = 6.0\,\text{V}$ and $I_3 = 0.20\,\text{A}$, the same as the figures in the theory. It looks like a repeat. Fix: change $U$ or $R_1$.

## Checked
- Path: prerequisites suffice; slot goals (current law, potential, graph, voltage law) all covered. Branching is kept qualitative.
- Predictions can be refuted by `koe-1` and `koe-2`; the locked and varied parameters are right. Wrong-option feedback repairs the misconception.
- The worked example has seven stages with one step each. The summary and misconception box are sound.
- Workload is about one lesson: the core path (2 predictions, 2 experiments, conclusion) plus the optional items.
- Language: the English is clear; "values of the model" is used consistently. The `siirto` mistake values 192 and 1920 check out.
- Not judged: captures are not in the packet, so figure legibility and 360 px are unseen. The exercises are out of scope.

## Scores
- 2 Conceptual clarity: 4. Current is not used up, voltage is a difference and the zero point is arbitrary; the bird model lacks a figure.
- 3 Pedagogical effectiveness: 4. Strong predict-test-explain path; guessable `ennuste-2`, and the opening question is not committed.
- 4 Exercise quality and variety: 4. Judged only via the checks, the transfer task and the exit ticket: good misconception feedback; the exit ticket is weak.
- 5 YO readiness: 4. Potential graph, zero point and multi-branch reasoning are practised.
- 6 Experimental reasoning and data: 3. Sim-confirmed formulas; the zero-point experiment is optional; there is no uncertainty or noisy data.
