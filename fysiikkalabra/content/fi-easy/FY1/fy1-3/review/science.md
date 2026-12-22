VERDICT: PASS
CONTENT-HASH: 2c086dd0b6d113ad

## Blocking

## Polish
- lesson.md:121 — "Hajonta on sama asia kuin satunnaisvirheen suuruus" mixes up two terms that the guardrails keep apart: hajonta is how widely the results spread, and satunnaisvirhe is the kind of error that causes it. This is a C-level simplification and leaves no wrong picture — fix: "Hajonta kuvaa satunnaisvirheen suuruutta."
- inquiry.json:287 — in exp-3 the mistake value 6 is the ratio of the model's set random errors (0,30/0,05). The feedback correctly says that the asked ratio is the one read from the table (6,2). Look at it only if you want the plain answer 6 not to be marked as a mistake. Its value lies 3,2 % from 6,2, just outside a 3 % tolerance.
- inquiry.json:37 — the wrong option "2,40 sekuntia" has a number written with its unit in plain text, not LaTeX. This is about form only.
- lessons/FY1/fy1-3/lesson-answers.py:38 — `inq-ice-corrected` (62,3 °C) is a number that the fi-easy text never uses. It is harmless, but it is dead data for this language.

## Checked
- Recomputed everything in one script with my own formulas and the sim's G series. Results: worked example 19,09 s / 6 = 3,1817 s, Δt = 0,12 s, ε = 3,77 % → 3,8 %. Of the six results, 3,31 s is the only one outside 3,06–3,30 s. Mental-check task: 0,2 s, 4,4 s. check-2: 2,08 % (shown as 2 %), and the mistake values 4,17 / 0,05 / 0,021 are right. siirto: 5,44 g, and the mistake values 5,6 / 27,2 / 4,8 / 28 are right. Exit ticket: 19,9 g, Δm 0,1 g, 1,99 % → 2 %.
- Sim model values. exp-1: n = 1 gives −0,22 s, n = 5 gives half 0,25 s, n = 40 gives mean − T = −0,0005 s and half 0,26 s. All of these match the feedback ("noin 0,25 s", "alle 0,01 s"). exp-2: n = 40 gives mean 2,6995 s, ero 0,2995 s (answer 0,30 s). exp-3: halves 0,085 / 0,525 s, ratio 6,18. The hook's readings are the first five model readings.
- Experiment setups: n is varied with sat and sys locked (exp-1, exp-2), and sat is varied with n and sys locked (exp-3). The slider steps reach every value that is set. simState gives mean, puoli and vir.
- sim.js uses the model stated in the model box (T + Δt_sys + Δt_sat·g_i, rounded to 0,01 s). The fixed series has SD 0,96 and mean ≈ 0, so the "tyypillinen poikkeama" wording and "half-range larger" are right. The 1280 px capture matches the code. The sim's limits are stated, and its values are called model values.
- Figures. error-types: the dots are to scale, upper mean 2,406 s and lower mean 2,592 s, so Δ ≈ 0,19 s as the aria label says. The worked-example plot's dots, mean 3,182 s and bar 3,06–3,30 s are to scale. The zero-scale figure gives 48,7 − 1,2 = 47,5 g.
- Definitions match the glossary and guardrails: mittausvirhe (signed, unknown), mittausepävarmuus (estimate, not a limit), resoluutio vs the 0,2 s hand-timing uncertainty, and the guardrail wording for reading a scale. Half the range is never called the uncertainty of the mean; it is described as a cautious estimate for it.
- Outlier handling in the theory, in karkea and its feedback (shift 0,19 s; half 0,09 → 0,62 s) and in the summary follows the guardrail wording.
- Systematic-error correction x = x_lukema − Δx_sys matches its stated condition (an error nearly the same every time). The ice-water example and its options are right (15× ratio).
- Every choice item has exactly one correct option, and every distractor's feedback is right. The checks, model answers and exit ticket agree with the theory and summary.
- Scope: inside FY1 measurement and reliability, with no later-course physics.
