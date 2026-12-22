VERDICT: PASS
CONTENT-HASH: 8a4c3750100c2142

## Blocking
- None.

## Polish
- lesson.md "Elastic potential energy" — the formula label "potential energy of a harmonic oscillator" does not match the text and glossary (elastic potential energy) or LOPS (potential energy of a harmonic force) — use one of those.
- inquiry.json check-3 `fbd_equations` — x is both the axis and the extension (kx − F_μ = 0) — write Δl, or say "extension x".

## Checked
- Full review (sim code changed). Since round 1 (3b2f0c6e70723114) the only change is sim.js line 149: `p.stroke(...INKC)` was put back before the hand's finger lines, so the lines now show. It is drawing only and does not touch model(), state(), the adapter or the arrows. No en text changed. The hash was the same at the start and the end.
- Models: F = −kx with its origin at the rest length, which for a horizontal spring is said to be the equilibrium position. The linear limit is stated in the theory, the glossary and the sim box. F and F_v are a third-law pair everywhere (pari, misconception, summary, virhe, check-3, exit). E_p is the triangle area for slow stretching.
- Recomputed in one script with my own formulas, all agree with lesson-answers.py: spring B ±2.5, ±5.0, −10 N and 0.0625, 0.250, 1.00 J; k_C 80 N/m; gradient figure 40 N/m (40.09 from the pixels, so it is to scale); worked example 392.4 N/m and 0.1766 J; mittaus fit 29.95 N/m, so 30 ± 7 % holds; pinball 3.354 m/s, mistakes 4.743, 0.1061 and 335.4; check-2 +10 N; check-3 0.15 m; exit 1.0 J.
- Assessment: each choice item has exactly one correct option, and every distractor's feedback says why it is wrong. In the virhe figure F₂ is the only error.
- Simulation: model() gives F = −kx, F_k = kx, F_v = kx, E_p = ½kx². The arrows are right for pulling and pushing at 6 px/N. The graph range (±17 N) covers 16 N. simState gives F, Fk, Fv and Ep, and the adapter sets x and jousi, so each experiment isolates the parameter it varies. The 1280 px capture shows the hand with its finger lines and no other change. The model's limits are stated in the model box.
