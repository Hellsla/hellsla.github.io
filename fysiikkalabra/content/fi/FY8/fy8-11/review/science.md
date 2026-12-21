VERDICT: PASS
CONTENT-HASH: 38a186d8dd39d504

## Blocking

## Polish
- content/fi/FY8/fy8-11/lesson.md:256 — tunnelling is named only for the Sun. That suggests D–T fusion at 1,5·10⁸ K (about 13 keV, against a barrier of hundreds of keV) happens classically — add that tunnelling helps in a reactor too.
- lessons/FY8/fy8-11/lesson-answers.py:945 — the comment says "seitsemäskymmenesosa", but the text says "noin 1,5 %" — update the comment.
- content/fi/FY8/fy8-11/inquiry.json tarkistus-2 solution — Järkevyys cites 185 MeV (Xe-140 + Sr-94), never computed for the student — name the reaction or drop it.
- content/fi/FY8/fy8-11/inquiry.json hook — the 12 000 t/day of coal assumes 40 % efficiency (my figure is 11 917 t), but the text does not say so — state it.
- content/fi/FY8/fy8-11/lesson.md:330 — the Onkalo licence dates in 2026 have no source — add a source.

## Checked
- I recomputed with my own formulas: fission Q = 173,28 MeV (0,079 % of the mass). The Ba/Kr decay chains add about 26 MeV, so "about 200 MeV" is right. D–T gives 17,59 MeV, 3,52 vs 0,85 MeV per nucleon. 1 g of U-235 is 8,21·10¹⁰ J, equal to 2,83 t of coal. The pysähdys answers 640 and 47 MeV are right.
- Figure "sidosenergia": the pixels are to scale (He-4 7,07, Fe 8,78, U 7,58 MeV; on the curve A = 118 gives 8,56 and A = 236 gives 7,63). Tarkistus 2: the reading of 212 MeV is within the tolerance, and the mistakes 0,9 and 106 are right.
- The sim.js chain, run in Node, matches lesson-answers.py: 39 387 / 934 / 7 and 1000 / 1437 / 1987 / 3264. k = 1,2 − 0,008 s. P_f plus rod absorption is a constant 0,48. The model box states its limits.
- Experiments: each varies only s or only g, the series is locked, and the values sit on the 5 % slider step. simState gives k, N and model.
- Predictions: one correct option each, and the feedback numbers are right (3243; 176 generations; about 80 per generation).
- Etsi virhe: −766 MeV is right, and exactly one option is correct.
- Siirto: 1,773·10²⁰ 1/s, the mistakes 1 773 351 and 0,156, and 1,48 mg/s are right. The solution is symbolic first.
- Facts: β 0,65 %, enrichment, PRIS powers and years, decay heat, Cs/Sr 1/1000 in about 300 a, Pu-239, IPCC, ITER.
- Consistency: the summary, glossary, exit ticket, keskustelu and tarkistus-3 agree with the theory.
