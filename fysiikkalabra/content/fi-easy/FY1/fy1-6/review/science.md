VERDICT: PASS
CONTENT-HASH: 37a137e663d9fe57

## Blocking

## Polish
- inquiry.json exp-1 solution, Vastaus — "kaksi merkitsevää numeroa, koska aikaväli 2,0 s on annettu kahdella numerolla": the slider times are set exactly; what limits the result is the readout's one decimal (9,8 / 29,4 m/s) — name the readout as the reason.
- inquiry.json data solution, Periaate — "Kuula on vapaassa pudotuksessa" for a steel ball filmed in air: add "ilmanvastus on näillä nopeuksilla (alle 5 m/s) merkityksettömän pieni" (C at most; the condition is otherwise implied only by "teräs").
- lesson.md:213 — "nopeus kasvaa sekunnissa 9,81 m/s myös silloin, kun kappale ei lähtenyt levosta": the pysähdy below states "kun ilmanvastusta ei ole"; the sentence itself could carry it too.

## Checked
- One script recomputed every number: kertaus 1,077→1,1 (distractors 1,82 / 0,93 / 2,7), exp-1 9,81, data slope 9,8 (origin fit 9,78; residuals ≤ 0,043 m/s as the solution says), siirto 11,1 (mistakes 29,4 / 22,2 / 3,7), check-2 3,058 s (11,0 / 0,327), example 14,7 m/s = 52,97 km/h, exit 4,86 m/s, 29,4 m/s, ratio 6,06; all match lesson-answers.py. Kertaus data agrees with the Moon: ½·1,62·t² = 1,4 m gives t = 1,31 s.
- sim.js: vacuum v = gt; air v = v_T tanh(gt/v_T), v_T = √(mg/K), K = ½ρC_dA with d = 0,20 m — exact solution of dv/dt = g − (K/m)v²; distance (v_T²/g) ln cosh. Limits (no wind, spin, buoyancy) stated in the model box.
- exp-3 model answer: 0,1 kg → 10,5 m/s, 10 kg → 37,5 m/s at 4,0 s (recomputed), both < 39,2 m/s; correct option and every distractor's feedback right.
- Experiments: each locks ilma and the other parameters and varies t or m_B; slider steps (0,5 s, 0,1 kg) reach all initial and suggested values; simState gives vA, vB.
- Predictions: exactly one correct option each; wrong options' feedback repairs the misconception; johtopäätös calls the numbers model values and says exp-1/2 do not prove v = gt.
- Figures: free-fall to scale (0; 4,9; 19,6; 44,1 m; intervals 4,9/14,7/24,5 m; ½gt² checked); vt-graph points 9,8/19,7/29,5/39,3 m/s from pixels, line slope 9,81; data plot points and fitted line reproduce the table.
- Air resistance mechanism: same size and speed → lighter body slowed more; feather's large area and small mass; mass matters only through air drag (lesson, misconception, check-3, exp-3 consistent).
- Scope: v = gt as a linear model, slope reading, mass experiment — FY1 central contents; no forces used (reason deferred to later course).
- Worked example: symbolic first, conversion 1 m/s = 3,6 km/h from unrounded value, two figures from 1,5 s, real reasonableness check from the graph.
