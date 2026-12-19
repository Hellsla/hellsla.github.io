VERDICT: PASS
CONTENT-HASH: 6718c73b1066f3b9

## Blocking

## Polish
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says the fitted slope is "≈ 359 lx", but the code computes 360,7 lx (= inquiry `sovitus`) — correct the comment (shared file).
- assets/sims/fy7/fy7-15/sim.js scene() — the beam after the last polariser keeps a minimum alpha of 60 (now also a faint glow), so a pink line still reaches the screen when I3 = 0. The readout says 0,0 % and the spot is dark, and this predates the change — draw no beam when I = 0.

## Checked
- One script recomputed every number from this text's task data: the graph 0,75/0,50/0,25; Brewster 53,1°/56,3°, α2 = 36,9°; the example 281,8 → 282 W/m²; koe-1 50,0/46,7/37,5/12,5/0 %; the linear distractor 33,3 %; three polarisers 12,5 %; `sovitus` A = 360,7 lx, B = 14,6 lx, ΔA = 2,4 lx; `virhe` 25 (option 100); `siirto` 2,128 m (mistakes 1,203, 1,279); laser 2,066 mW (mistakes 3,214, 1,033, 2,934). All agree.
- The simplified wording keeps the physics: eriste = an insulator; intensiteetti = power per unit area; the halving is independent of angle; Malus is limited to polarised light after the first polariser; reflected light is polarised parallel to the surface and perpendicular to the plane of incidence; at Brewster's angle the rays are perpendicular, the refracted light is only partly polarised, and the metal caveat is given; n1 and n2 are defined correctly.
- The worked example goes symbolic first, with justified rounding and a real check.
- Predictions 1–3, the recap, `virhe`, check-1 and `mittaus`: exactly one correct option each, and every distractor's feedback gives the right reason with the model values. The exit ticket and model answers agree with the theory.
- koe-1 locks n = 2 and θ1 = 0° and varies θ3. koe-2 locks n = 3, θ1 = 0° and θ3 = 90° and varies θ2. simState gives i1, i2 and i3.
- The fi-easy sim capture at 390 px: θ3 = 30° → I3 = 37,5 %, cos² = 0,750, and the labels are correct.
- The sim.js diff is graphics only and the physics is unchanged. The glow, spill and highlight scale with I3. The after-change captures match the model (9,4 % = 50·cos²30°·cos²60°).
- The figure labels match fi, and the graph is to scale.
- Scope: qualitative on the core path; Malus and Brewster are marked syventävä.
