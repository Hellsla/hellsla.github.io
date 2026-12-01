VERDICT: PASS
CONTENT-HASH: 8658315659e9a1d8

## Blocking
(none)

## Polish
- inquiry.json `simulaatio` / sim captures (#2, #32) — the simulation shows "Assumptions of the model and explanation" and, below it, the three separate boxes How to use / Assumptions / How the calculation works, so the content seems to appear twice; at 390 px the lead text also sits under the boxes. Check that the shared template does not duplicate the boxes.
- inquiry.json `koe-1` — the sim only evaluates $I = P:U$ and $P_\text{h} = RI^2$, so the experiment confirms the formula rather than letting a result emerge. It does refute the wrong predictions, and the model-values wording is right. Consider an optional second run that varies line length or power, to show how the loss share scales.
- inquiry.json `ennuste-dc` — the transformer is never manipulated: the student answers from the theory text only (reveal after `teoria-osa`). That is acceptable for one prediction, but the lesson has no activity that varies $N_1 : N_2$. The calculation tasks and the exit ticket carry that load.
- inquiry.json `kertaus-induktio` — the retrieval item (effective value) is optional and not tied to the opening phenomenon. Phrase it through the socket and generator of the hook. The siirto mistake feedback "voltage drop … divided by a thousand" is clumsy: write "$R I = 2.4\,\text{kV}$, a voltage, not a power".
- lesson.md:145 — "Today the transformer works with effective values" (inquiry feedback) and "if the power loss would be greater" (sim model) read oddly. Use "The transformer calculation uses effective values" and "if the power loss were greater".

## Checked
- Learning path: it builds on induction and the generator and answers the hook (high voltage, small current, loss $\propto I^2$, AC needed for flux change). Societal importance is covered by the grid, Fingrid data and the safety remarks.
- Predictions: both can be argued before the evidence, and each wrong option's feedback repairs its misconception ($U^2:R$, "halves"). The reveals are gated on commitment (after theory, and after 3 records).
- Experiment 1: initial state and locks are correct, and $R = 6.0\,\Omega$ matches. Records at 100, 200 and 400 kV can refute all four options. The conclusion's criteria are observable.
- Numbers checked: 12 %, 3.0 %, 0.75 %, 24 / 6.0 / 1.5 MW, 720 kW and the distractor values 1 512 500 kW and 95.83 A.
- Worked example has seven stages, one step each, with the symbolic form before substitution and a reasonableness check. It is unlike the exercises.
- Figures: the loss graph is legible at 390 px and gives the data only in the theory stage, after the experiment. The transformer and grid figures sit beside the paragraphs they explain.
- Misconception content (the $U^2:R$ error, a battery on a transformer) appears in the prediction, Find-the-error, siirto and check-1. Distractors are misconception-based.
- Exit ticket tests the turns ratio and the square law.
- Workload is about one lesson, with retrieval, reflect, error and explain optional.
- Not judged: exercises, deterministic checks.
