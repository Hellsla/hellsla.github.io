VERDICT: PASS
CONTENT-HASH: 27f988bb151dc26c

## Blocking
(none)

## Polish
- inquiry.json pred-1/pred-2 (wrong-option feedback) — the feedback quotes the model's results ("6.00 mm → 12.0 mm", "the ratio is 2") before the student has run the experiment, so the experiment only confirms what was already told. It is gated on commitment, so not blocking; say only that the ratio of ΔT decides (50 K vs 100 K) and leave the numbers for the experiment.
- inquiry.json exp-1/exp-2 — the sim computes Δl straight from the formula being predicted, and nothing lets the student vary the substance, although the hook asks what the amount depends on. Add one varied-substance row to exp-1 (or a "More to investigate" task: same l0 and ΔT, three substances, find the ordering) so the dependence on α is found, not only read from the graph.
- inquiry.json check-3 model and lesson.md "Thermal expansion of different substances" — gas expansion is explained by "almost free particles"; at constant pressure that is hand-waving (the real cause is the balance with pressure, V ∝ T). Keep it as qualitative, but soften "so the volume grows much more" or point to the gas-law chapter in check-3's criteria.
- inquiry.json pred-2 feedback and kertaus — "70 °C" and the -30/+30 values are plain or the same as the worked example; use another pair in kertaus so the retrieval does not preview the example.
- inquiry.json check-c2 — the option figures are good, but the feedback of "the hole stays the same" says "otherwise the pattern of the plate would not stay the same shape", which is vague; say the dashed outline of the hole's original circle grows by the same factor as the plate.

## Checked
- Learning path: prerequisite (temperature, ΔT in K = in °C) is retrieved, the hook is answered by theory plus worked example (bridge joint, 86 mm); only the slot's goals (micro model, solids/liquids/gases) are covered.
- Predictions: pred-1 and pred-3 have real misconception options (1.7 times; growing particles; heat as substance) and each wrong feedback repairs it; pred-3 reveals after theory, which fits that the sim does not show the asymmetry (honestly stated in "model").
- Experiment 1 locks substance and l0, varies T, records ΔT and Δl, min 2, includes a frost trial; can contradict a wrong prediction.
- Simulation capture 390 and 1280 px: micro model, rod and graph legible, text behind named boxes, speed control present.
- Worked example is staged in seven single-step stages; exit ticket tests the core formula; "Find the error" and thermometer transfer have hints and mistake feedback.
- Water exception and hole-gets-larger are tested by concept checks with misconception distractors; check-3 criteria are observable.
- Workload is one lesson: two core predictions, one core experiment, extras optional.
- Hole figures (opt-hole-*) are legible at 274 px and differ only in the answer; no figure gives the answer away.
- Exercises not judged (separate review). Hash unchanged at start and end.
