VERDICT: PASS
CONTENT-HASH: cb3a2ad039856369

## Blocking
- None.

## Polish
- assets/sims/fy5/fy5-8/sim.js:162–163 — the new wrist fill calls `p.noStroke()` just before the loop that draws the finger lines, so those lines are no longer drawn. It is cosmetic and does not touch the physics. — Restore `p.stroke(...INKC)` before the loop.

## Checked
- The sim.js diff since the last PASS (f1c6dbd → ec0e63d) only adds gradients, shadows, rims and a two-tone spring wire. The model is unchanged: F = −kx, F_k = kx, F_v = kx, E_p = ½kx², k = 20/50/80 N/m, 6 px/N as the calc box says, and the simState keys F, Fk, Fv, Ep match exp-1/2/3.
- The arrow directions in the sim are right at x > 0 and x < 0: the spring's force points towards x = 0 and the hand's force is opposite. The exp-3 capture at x = 0,10 m with spring A shows F = −2,0 N, F_k = 2,0 N and E_p = 0,100 J, which matches the model. The varied parameter is isolated in every experiment, because the spring or x is locked.
- I recomputed every number in one script and found no mismatch: the predictions (±5,0 N; 2,5 → 5,0 N; 0,063 → 0,250 → 1,00 J), exp-3 k_C = 80 N/m with the 0,8 mistake, the slope 40 N/m, the pysähdy (0,90 J), the worked example (392,4 N/m; 0,1766 J; triangle check; about 4 N per cm), mittaus (least-squares fit through the origin 29,95 N/m; 300 g check 30; mistakes 0,30 and 3,06), siirto (3,354 m/s and the mistakes 4,743, 0,1061 and 335,4; 0,45 J; 12 km/h), check-2 +10 N, check-3 0,15 m and N ≈ 59 N, and the exit ticket (1,0 J).
- Figure numbers: in "kulmakerroin" the pixel slope of the line is 40,1 N/m and the five points lie near it. In "pinta-ala" the 2x triangle splits into four congruent triangles, which is right. The fish free-body diagram is right: F and G have the same length and y points up.
- Definitions and conditions: the harmonic force is defined with its direction. The proportional limit is stated. E_p is derived from slow stretching, as the area of the triangle. The text says that for a horizontal spring the rest length is the equilibrium position. A fitted line goes through the origin for a stated physical reason, and the slope is read from points on the line, as the guardrails require.
- Newton's third law: F_v acts on the spring and F on the body. The "pari" figure, the theory, the misconception section, the exit ticket and the "virhe" item all say the same.
- Etsi virhe: exactly one option is correct (F₂ acts on the spring), and each distractor's feedback is right. In the figure, F₁ and G have equal length.
- Each prediction has exactly one correct option, and every distractor's feedback repairs the misconception it reveals with model values.
- Check-3 rubric: four forces and kx − F_μ = 0. It asks only for what the task gives.
- Scope: within FY5 "harmoninen voima ja sen potentiaalienergia". The period is left to the next chapter, and no ω is used. Hash identical at start and end.
