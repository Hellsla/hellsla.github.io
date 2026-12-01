VERDICT: PASS
CONTENT-HASH: f09364ba8de0d1d2

## Blocking
(none)

## Polish
- lesson.md:137 — "Kun kuorma on resistiivinen" and "ideaalinen" (lines 123, 137) are not explained for S2 readers — add a short gloss at first use: "kuorma eli laite, joka käyttää sähköä", "ideaalinen muuntaja eli muuntaja, jossa ei häviä energiaa".
- inquiry.json ennuste-dc — the prediction is settled only by the theory text (no experiment can show it; the sim covers transmission loss only) — acceptable for the topic, but a one-line note in the reveal "pending" text that the evidence is the theory and the Pysähdy box, not the sim, would keep the student from looking for it in the sim.
- inquiry.json koe-1 — the sim only computes I = P : U and P_h = R I², so the experiment confirms the formula's arithmetic more than it lets the result emerge. Fine for this slot; the sim-spec's other findings (loss share grows with power and length, a low voltage cannot carry high power) are not used by any task. One optional second experiment (vary l or P) would use them.
- inquiry.json kertaus-induktio — the id says "induktio" but the item asks about effective value; the prior it checks is not what the lesson's first idea needs (induction). Consider an item on changing flux inducing a voltage, which prediction 1 depends on.
- inquiry.json check-1 — the correct option is the longest and the only one naming both P = UI and the squared dependence; shorten it or lengthen the distractors.

## Checked
- Path: hook → retrieval → two predictions → sim and experiment (min 3 records) → explain → theory → reflect → staged example → error-spotting → transfer with 3 hints → checks → exit; one lesson's workload.
- The opening question is not answered before commitment; the hook and the top Miksi give 400 kV and 230 V but no reason.
- Ennuste 2 can be refuted by koe-1 (U = 100, 200, 400 kV, P and l locked); each wrong option's feedback names the misconception (the half, U²/R, same power).
- Slot goals met: transformer, power conservation, transmission loss, grid; the societal side is served by the Fingrid figure and the grid figure.
- Figures: the grid and loss-graph captures at 390 px are legible and uncluttered; the graph carries its values and the colour is not alone; the loss graph sits in Teoria, after the experiment, so it gives nothing away early.
- The sim at 390 px: picture, bars and three sliders show; howto, model and calc are behind the named boxes; the lead is under 30 words.
- Worked example has seven stages, one step each, and does not repeat any exercise. The transfer task's mistakes (U²/R, R·I, unit) are real.
- Exit ticket tests the transformer ratio and P_h ∝ I²; the misconception box is closed and names the three real errors.
- Finnish: the case after number and unit is correct ("$400\,\text{kV}$:n", "$230\,\text{V}$:ksi"); sentences are short; glossary terms match.
- Not judged: the exercise set (reviewed apart) and the mechanics tested before the review.
