VERDICT: PASS
CONTENT-HASH: 8866d4dc7e97f487

## Blocking

## Polish
- exercises.json:298 (L3-05) — The answer a = g(ρ_w/ρ − 1) = 6,54 m/s² ignores the water that the ball has to set moving (added mass). For a sphere at rest that inertia is not drag, and the real start is about 3,6 m/s². "Nesteen vastus jätetään huomiotta" does not cover it. Suggest "ympäröivän veden liike jätetään huomiotta" (B-type condition; the level justifies the model).
- solutions.md L2-03, L3-03 — The voimakuvio blocks give their values in kN while the stated unit is right. Fine. Consider writing the numbers so they read as kN in the caption (the arrows are still not to scale with the text).
- solutions.md L3-03, exercises.json L2-07 — The load's own volume (and its buoyancy) is ignored. That suits the level. One clause ("kuorman tilavuutta ei oteta huomioon") would state the model.

## Checked
- All 17 numeric answers recomputed independently, side by side with answers.py: every one agrees. 19,62; 4,4145; 0,06327; 3,40; 1,4985; 9,81; 1,80; 8,3; 4902; 4000; 1,00; 9,11; 10098; 1,20; 576; 78,48; 6,54.
- L1-06: 14,7 N has three significant figures (difference to one decimal), so 1,50 dm³ is justified. L2-02: 8,3 % with two figures from 1 − 0,917 is justified.
- L2-04 graph (figures.py `LANKA`): 8,0 N in air, constant 6,0 N from 8 cm on. This gives 4,0·10³ kg/m³ with two figures.
- L3-02: in the boat the stone displaces m/ρ_w; on the bottom it displaces m/ρ_stone; ΔV = 1,20 dm³ and the level falls. Physics right.
- L3-04: the pressure difference ρgL·L² equals ρgV. p₀ and h₁ cancel, as the solution says.
- Choice and true/false items (L1-03, L1-07, L2-06): exactly one correct answer; every distractor is wrong and its feedback says why.
- Every solution starts from the force diagram (body as a rectangle, G from the centre, F_noste from the lower face, T up the thread). The signs of a/accelerations match the motion; equations come from the diagram.
- Values: water 1000, sea water 1,02·10³, ice 917, air 1,29 kg/m³ as in MAFY. g = 9,81 m/s².
- Every solution has the seven steps, is symbolic first and has a real reasonableness check.
- Scope: buoyancy in liquids and in air, floating and partly submerged bodies (B 321). No later-course physics.
