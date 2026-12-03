VERDICT: PASS
CONTENT-HASH: 7fd2046853f3baf4

## Blocking

## Polish
- inquiry.json:3 (`contribution`), also :231 (exp-2 correct feedback): Minor, kind 6 (consistency). The text says "kokeet osoittavat, ettei massa vaikuta putoamiseen tyhjiössä", but the sim's vacuum branch is `g * t` by construction (sim.js `speed`), and the lesson's own model answer (:359) rightly says experiments 1–2 "toistavat kaavan v = g t eivätkä todista sitä". Fix: "mallissa massa ei vaikuta tyhjiössä; ilmassa…", and in the exp-2 feedback write "Mallissa massa ei vaikuta…".
- inquiry.json:339 (`data` solution, Vastaus): Minor. It says "Mittauspisteet poikkeavat suorasta noin 0,1 m/s" and gives an uncertainty of about 0,2 m/s². The residuals from the drawn line (slope 9,81) are +0,02, +0,04, −0,04, −0,02 and −0,01 m/s, at most about 0,04 m/s, so the uncertainty is nearer 0,1 m/s². Fix: "noin 0,04 m/s … noin 0,1 m/s²", or call the figure an upper bound.

## Checked
- I recomputed everything in one script: the pysähdy values (39,2 and 25 m/s), the worked example (14,715 m/s → 15 m/s, 52,97 km/h → 53 km/h, 2 sig. figs from 1,5 s), the retrieval task (1,4/1,3 = 1,1; the distractors 1,82, 0,93 and 2,7), exp-1 (9,81; the one-decimal readout gives 9,8, inside 2 %), `data` (9,8; LSQ through the origin gives 9,78; the mistake 0,10), siirto (11,1; the mistakes 29,4, 22,2 and 3,7), check-2 (3,058; the mistakes 11,0, 30 and 0,327) and the exit ticket (4,86, 29,43, 6,06). All agree.
- The Apollo 15 data is consistent: a 1,4 m drop at 1,62 m/s² takes 1,31 s.
- Sim air model: K = 8,86·10⁻³ kg/m. At 4 s, 0,1 kg gives 10,5 m/s and 10 kg gives 37,5 m/s, matching the model answer. The exp-3 screenshot shows 27,5 m/s for 1 kg, below g t. The fall stays within the 0–80 m scale.
- Figures: free-fall is to scale (8,6 px/m; 4,9 / 19,6 / 44,1 m) and so is vt-graph (points 9,8 / 19,7 / 29,5 / 39,3; line slope 9,81). In same-fall the drops are in the ratio 1 : 4. Its steel-ball sizes are plausible.
- Experiments: each one locks every parameter except the one it varies, and simState gives vA and vB.
- Every prediction and check has exactly one correct option, and each distractor's feedback states the right physics.
- Conditions are stated: no air, start from rest, downward positive. Δv = g Δt is stated for a body not starting from rest.
- Scope: v = g t as a linear model, with the cause deferred to forces. The distances in the figure are shown only, so this is a C simplification.
- No `physics [...]` lint warnings. The "answer positions" FAIL is not physics.

## Scores
- 1 Physics and mathematical correctness: 5. Every number recomputes; the models and their conditions are stated where they are used.
- 6 Experimental reasoning (models and uncertainty): 4. The sim's limits and model values are said honestly; there is one overclaim in `contribution` and one overstated scatter estimate (both Minor).
