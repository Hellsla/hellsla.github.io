VERDICT: PASS
CONTENT-HASH: 50351e834e1caa41

## Blocking

## Polish
- assets/sims/fy4/fy4-1/sim.js:994 — at the end of the run (t = 10 s) `vel()` still gives −v for cart E (and +v for A), so a velocity arrow is drawn on a cart whose motion has ended; harmless because the model says nothing about t > 10 s, but `t >= T ? 0` (or hiding arrows when `tau >= T`) would avoid suggesting motion after the run — optional.
- assets/sims/fy4/fy4-1/sim.js:1088 — the arrow length is |v| · 14 px, a different scale from the track (10,8 px/m); the howto says only "pituus näyttää nopeuden", which is right as a relative measure; no change needed unless students are asked to read a number off the arrow.

## Checked
- sim.js drawing change: the physics functions `pos`, `vel`, `path` and `simState` keys (xA, x2, sA, s2, vA, v2) are unchanged; every drawn position goes through X(x)/GX/GY. Captures after the change (case 3 at t = 6 s, case 4 at t = 10 s, run) show carts, strobe marks and graph at the model positions: meeting at (6 s; 12 m), E back at 0 m with path 16 m.
- New drawing elements are physically right: wheel rotation from position / radius (rolling without slipping, sign follows direction), speed streaks behind the cart and longer for larger |v|, arrows point in the sign of v, no arrow while E stands still (4–6 s).
- Sim implements x = x₀ + vt; model box states its limits (constant velocity, instant full speed, no friction, case 4 exception); values are called model values.
- One recompute script (own formulas vs lesson-answers.py): exp-1 4,0 m/s, exp-3 −3,0 m/s, data slope 1,494 m/s (intercept 4,10 m, x(10 s) 19,04 m, slope s.e. 0,029 m/s matches "±0,03"), mistakes 1,91 / 1,3 / 0,67, siirto 39 m (x₀ = −11 m, mistakes 50, 74, 5,0), check-2 13 m, example 2,5 m/s and 170 m, retrieval 15 / 7,5 / 0,25: all agree.
- Predictions 1–3: exactly one correct option each; distractor feedback numbers match the sim's cases (A 20 m, B 40 m at 10 s; C−A gap 20 m at every t; meeting at 6 s, 12 m).
- Experiments lock `tapaus`, vary `t`; the sim's simState gives xA and x2 at the set times (slider step 0,5 s).
- edestakainen, virhe, check-1: one correct option, feedback physics right (keskinopeus from Δx, keskivauhti from s).
- Definitions (paikka, siirtymä, matka, nopeus, vauhti, keskinopeus) consistent across theory, glossary, summary, exit ticket; "C on edellä positiiviseen suuntaan" respects the motion-graph guardrail.
- Figures: displacement figure to scale (+6 m, −5 m), jogger graph and data figure points match their numbers.
- Worked example symbolic first, seven stages, rounding and reasonableness check sound.
