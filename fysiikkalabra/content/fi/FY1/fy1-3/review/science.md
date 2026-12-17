VERDICT: PASS
CONTENT-HASH: 7a3ea44cfb0dfaf5

## Blocking
None.

## Polish
- check-2 key is 2,08 % (tolerance 0,1) while the solution's rounded answer is 2 %; both are accepted, consistent, no change needed.
- Conclusion model answer says a systematic error is noticed "vain" by comparison with a reference or a second method; fine at this level (C).

## Checked
- Recomputed all numbers in one script from the sim's model (T = 2,40 s, fixed series G, 0,01 s rounding): exp-1 n=1 ero -0,22 s (2,18 s), n=40 ero -0,0005 s, half-range 0,25–0,26 s at n=5/10/40 and 0 at n=1; exp-2 n=40 mean 2,6995 s, ero 0,2995 s (answer 0,30, tol 0,05 ok); exp-3 half-ranges 0,085 s and 0,525 s, ratio 6,18 (answer 6,2; the distractor 6 lies outside the tolerance). Hook readings 2,18/2,45/2,68/2,67/2,40 match the sim.
- Worked example: sum 19,09 s, mean 3,1817 s, half-range 0,12 s, epsilon 3,8 %; interval 3,06–3,30 s covers five of six (3,31 s outside), as stated. Example plot and error-types figure positions recomputed: means 2,41 s and 2,59 s, offset 0,19 s, to scale. Zero-scale figure 48,7 − 1,2 = 47,5 g.
- siirto 5,44 g (mistakes 5,6 / 27,2 / 4,8 / 28 each correctly derived); check-2 2,08 % (mistake 4,2 correct); karkea: mean shift about 0,19 s, half-range 0,09 s to 0,62 s (about seven times), 3,07 s is 0,05 s below the next; exit ticket 19,9 g and 2 %; thermometer data mean 1,5, half-range 0,1, factor 15.
- Definitions (mittausvirhe signed, epävarmuus an estimate and not a limit, resoluutio vs uncertainty, half-range not called the uncertainty of the mean, d/2 with its condition and the hand-timing counterexample) agree across theory, summary, options, feedback and sim boxes; they follow the guardrails. Exactly one correct option in each choice. The experiments isolate the varied parameter (n, n, sat) with sat/sys locked, and the sim's simState carries mean, puoli and vir. The model's limits are stated (model values, true T known only in the model, Δt_sat as typical deviation). Scope fits FY1 (no statistics beyond range, no later-course physics).
