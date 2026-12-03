VERDICT: PASS
CONTENT-HASH: aa0209f03149aae2

## Blocking

## Polish
- lesson.md:125 — "Kun kappale nostetaan ylemmäs, siihen siirtyy energiaa" and "kahden metrin nosto kaksi kertaa niin paljon": strictly the energy belongs to the body–Earth system, and the doubling assumes the lift is slow. This is a fair simplification for the level (C) and leaves no wrong picture. Optional: "hitaasti nostettaessa". Minor.
- lesson.md:186 — the derivation of ½mv² from the rise height uses energy conservation, which the next chapter develops. It is coherent at the level, but one clause such as "kitkattomassa nousussa kaikki liike-energia muuttuu potentiaalienergiaksi" would make the premise explicit. Minor.

## Checked
- I recomputed every number in lesson-answers.py with my own formulas in one script, and all of them agree: hook 0,459/1,83 m; retrieval 0,46 m and its three distractors (0,92 m, 0,31 s, 0,15 s); exp-1 heights 0,051/0,204/0,459 m with ratio 9,0; exp-2 0,459 m and 3,00 m/s on 25° and 50°; exp-3 (μ = 0,10) 0,378 m, 2,41 m/s, 2,91 J; zero-level values 8,8/3,9/4,9 J; worked example 21 573 J → 22 kJ, rough check 22,75 kJ; Etsi virhe 648 kJ/50 kJ/1 296 kJ/18 kJ; siirto 9,83 m with its mistakes 127 m and 19,7 m; check-2 0,50 kg; exit ticket ×½.
- The worked example is solved symbolically first, its 2 significant figures are justified by the data, and its reasonableness check is a real one.
- Figures: the hero's v/2 at ¾h follows from E_k ∝ v². In the ramppi figure h:4h and v:2v are at the stated scale. The E_k(v) graph (m = 1,0 kg) has 2,0 J and 8,0 J at the right pixel positions, and the nollataso heights are at 150 px/m. The pallo-ek figure's grid points (2;1), (4;4) and (6;9) give m = 0,50 kg.
- Simulation: it computes the phases exactly from g(sin α ± μ cos α). h_max and v_paluu emerge from the motion, and E_mek at the end is ½m·v_paluu². simState has hmax, vback, Ek0 and Emek. The slider steps reach 1,0/2,0/3,0 m/s and the mass values match each `initial`. The fixed 0–16 J scale covers the largest case (2 kg, 4 m/s). The model box states its assumptions: point cart, no air resistance, μ.
- Experiments: each locks everything except its varied parameter (v0, rinne, kitka, m).
- Predictions and checks: each has exactly one correct option, and every distractor's feedback names the actual error. For example, the "kuusi kertaa" option is answered with the 3·3 argument (three times the time and three times the mean speed).
- Conservative force: the lesson treats it consistently in the theory, summary, glossary, check-1 and the exp-3 feedback (spring yes, friction no). Friction energy is described as becoming internal energy, never "lämmöksi".
- The E_p = mgh condition ("Maan pinnan lähellä, g vakio") is stated, as are the summary's conditions for constant E_mek and the dependence of E_mek on the zero level.
- Exit ticket and explain model answers agree with the theory and use the sim values as model values.

## Scores
- Dimension 1 (scientific accuracy): 5. Every number recomputes, and the models and their conditions are stated where they are used.
- Dimension 6, physics consistency: 5. The theory, summary, glossary, sim boxes, feedback and exit ticket all say the same thing.
- Findings: two Polish items, both Minor and both class C (no A or B).
