VERDICT: FAIL
CONTENT-HASH: c5b08c7a2d0cc066

## Blocking
- lesson.md:194 (Tiivistelmä) and lesson.md:188 (Yleinen virhekäsitys): B. "Ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on" and "ilmanvastus hidastaa kevyttä kappaletta enemmän kuin raskasta" have no condition. Without one they say that mass alone decides the fall in air: a light pebble falls faster than a large heavy balloon. The theory (line 55), the pysähdy at line 60 and the check-3 criterion state the condition "kun koko ja nopeus ovat samat". Fix: add the same words ("kun koko ja nopeus ovat samat", or "samankokoisista kappaleista") to both lines, so every place makes the claim the same way.

## Polish
- lesson.md:55 and inquiry.json check-3 `model` ("koska höyhenen massa on pieni"): the hammer and the feather are not the same size or shape. Word it as "höyhenen massa on pieni verrattuna sen kokoon", so the mechanism (drag compared with weight) stays right.
- inquiry.json `simulaatio.model`: the air model leaves out buoyancy. For the 0,1 kg ball (diameter 0,20 m) buoyancy is about 5 % of the weight. Add "nostevoima jätetään huomiotta" next to "Tuuli ja pallon pyöriminen".
- inquiry.json `data` text: the drawn line has slope 9,81 m/s² (end point 480; 66,5), but the least-squares slope through the origin is 9,78. Both round to 9,8, so this is fine; mention it only if "sovitettu" must mean least squares.

## Checked
- Recomputed every number in one script with my own formulas: exp-1 9,81; data slope 9,8 (LSQ 9,78; residuals ≤ 0,043 m/s, so "≈ 0,04" and "≈ 0,1 m/s²" hold); siirto 11,1 with mistakes 29,4 / 22,2 / 3,7; check-2 3,058 s with mistakes 11,0 / 30 / 0,327; example 14,715 m/s and 52,97 km/h; exit ticket 4,86 and 29,43 m/s, ratio 6,06; retrieval 1,08 with mistakes 1,82 / 0,93 / 2,7. All agree with lesson-answers.py.
- Hammer on the Moon: ½·1,62·1,3² = 1,37 m, consistent with 1,4 m.
- exp-3 model answer: v(4 s) = 10,51 m/s for 0,1 kg and 37,52 m/s for 10 kg, from sim.js's v_T·tanh(gt/v_T) with K = 8,86·10⁻³ kg/m. Exact solution of dv/dt = g − (K/m)v².
- sim.js: in vacuum v = gt for every mass. The fall at 4 s (78,5 m) fits the 80 m scale. The slider steps (t 0,5 s, m 0,1 kg) reach every initial value and suggested value. simState gives vA, vB, ilma, t, mA and mB.
- Experiments isolate the variable: exp-1 varies t (vacuum and masses locked); exp-2 and exp-3 vary mB (t and mA locked).
- Every choice item has exactly one correct option, and each distractor's feedback is right (pr-matka, pred-1, pred-2, exp-2, exp-3, virhe, check-1, check-c2).
- Figures: free-fall is to scale (4,9 / 19,6 / 44,1 m, arrows proportional); in vt-graph the points and the line end lie on 9,81 t; same-fall is consistent.
- Worked example: symbolic first, km/h converted from the unrounded value, 2 s.f. justified by 1,5 s.
- Scope: v = gt as a linear model only, with forces deferred, inside FY1. The formula section is named after its law.
