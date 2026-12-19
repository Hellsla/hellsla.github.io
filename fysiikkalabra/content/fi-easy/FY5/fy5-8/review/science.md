VERDICT: FAIL
CONTENT-HASH: 06067f5cad338e38

## Blocking
- inquiry.json:356 (mittaus, solution, Järkevyys) — A (definition, guardrails "Keep the terms apart"): "sen mittausvirhe on suhteessa suurin" uses mittausvirhe (the unknown signed error) for the relative uncertainty. Nobody can know that this point's error is the largest. — Write "sen suhteellinen mittausepävarmuus on suurin".

## Polish
- lesson.md:110 — "Voimamittari näyttää ...": the cart-and-hand setup has no force meter in it. Say where it would sit.
- lesson.md (Kaava, k sentence) — "kun jousta venytetään yhden metrin": "venymän metriä kohti" (as the glossary has it) avoids suggesting a real 1 m stretch.

## Checked
- One script recomputed every number in lesson-answers.py with my own formulas: springs 20/50/80 N/m, the 40 N/m slope, the fish's 392,4 N/m and 0,1766 J, the fit 29,95 N/m, the pinball's 3,354 m/s and its mistakes, check-2's +10 N, check-3's 0,15 m and the exit's 1,0 J. All agree, and so do the sig-fig reasons.
- Kulmakerroin figure converted from px to data: slope 40,1 N/m and the triangle's corners right. Mittaus figure points match the table.
- F = −kx: sign, origin at rest length, the elastic limit and the horizontal-spring condition are all stated. E_p = ½kx² is derived as the triangle area under a slow stretch.
- The Newton III pair is consistent across the pari, virhe and esimerkki figures and the exit ticket. The virhe figure has only the intended error (F₂).
- sim.js implements F, F_k, F_v and E_p, draws the push/pull arrows correctly at one scale, and states its limits in the model box.
- Experiments isolate x (exp-1/2) and the spring (exp-3), and simState gives F, Fk, Fv and Ep.
- Every choice item has exactly one correct option, and each distractor's feedback is right.
- Transfer task: the energy-conservation assumptions are stated.
