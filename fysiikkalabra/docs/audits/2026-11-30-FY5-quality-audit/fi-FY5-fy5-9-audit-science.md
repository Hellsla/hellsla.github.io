VERDICT: PASS
CONTENT-HASH: af77cb8fd91bfc39

## Blocking

## Polish
- lesson.md:66 — "Harmonisen värähtelijän jaksonaika … riippuu vain siitä, kuinka suuri massa on liikkeessä ja kuinka jäykkä jousi sitä palauttaa": the claim opens as a general one about any harmonic oscillator, but its last sentence fits only the spring (the Foucault caption just above it is about a pendulum) — begin it "Jousen ja kappaleen jaksonaika riippuu …". Minor, C/B-borderline.
- inquiry.json:471 (mittaus) — the Periaate says averaging reduces random error, but ΔT = 0,2 s/10 is the uncertainty of a single ten-period timing, so the five repeats do not count. That is consistent and on the safe side. Optionally add that this estimate does not count the gain from the mean. Minor.

## Checked
- One independent script (my own RK4 integration of α'' = −(g/l) sin α, not AGM) gives the same results as lesson-answers.py for every number: 0,993/1,987 s; v_max 0,316/0,632 m/s; pendulum 2,007/2,010/2,021/2,069/2,153 s; the table ratios 1,002/1,008/1,031/1,073; 1,005 s at 0,25 m; k = 24,67 N/m; T = 2,004 s; g = 9,830 (9,64–10,03) m/s²; 1,794 s / 22,0; 73,76 kg and the mistakes 83,8/8366/40,5; 61,69 N/m and 246,7/24,7; the pysähdy answers 0,49 s and 2,06 s; E 0,0149/0,149 J.
- A Python port of sim.js `measure()` gives the same T and v_max at every experiment's initial values. The zero-crossing interpolation, the pendulum's a_t = −g sin α, a_n = lω² and the arrow directions are right.
- The experiments isolate their varied parameter (locks are right; the slider steps reach 0,20/0,80 kg, 0,25 m and 5–60°). The measured keys T, vmax and E are in simState.
- Heiluri force diagram: α ≈ 35°; G_t and G_n are within 3 % of G sin α and G cos α; S = G_n at the extreme position (v = 0); G_t is tangent towards equilibrium. No velocity is drawn as a force.
- The energy figure is to scale: 0,10 J at A, E_p = 0,025 J at 5 cm. The x–t figure shows 2,5 periods. In the damping figure the period is constant and the envelope ratio is constant (≈ 0,70).
- kuvaaja-k (figures.py): 3 cos(2πt/0,40), peaks at 0, 0,40 and 0,80 s, matching the solution.
- Every prediction and check has exactly one right option. The distractor feedback is correct (mass and weight cancel; Moon √6 ≈ 2,4; one-period timing uncertainty 0,2 s).
- The uncertainty terms follow the guardrails (hajonta vs epävarmuus, resolution 0,01 s vs hand timing 0,2 s). Significant figures are justified.
- Conditions are stated: frictionless, small swings (<10°, <0,2 %), vertical spring, mathematical pendulum. Damping is energy → sisäenergia.
- Scope: T = 2π√(m/k), T = 2π√(l/g), E = ½kA² and damping (optional) match the slot. No ω.

## Scores
- 1 Physics and mathematical correctness: 5. Every number recomputes independently, models and conditions are stated, and the sim integrates the exact equation and measures T from the motion.
- 6 Experimental reasoning and data analysis (models, uncertainty): 5. The ten-period timing, the uncertainty propagation to g (×2) and the model-value labelling are sound. One optional Minor note above.
- Findings: 2 Minor (Polish). No Critical, no Major.
