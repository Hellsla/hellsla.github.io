VERDICT: PASS
CONTENT-HASH: 343e8f151a21ccb7

## Blocking

## Polish
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says the fitted slope is "≈ 359 lx", but the code computes 360,7 lx (= inquiry `sovitus`) — correct the comment.
- assets/sims/fy7/fy7-15/sim.js scene() — the beam after the last polariser keeps a minimum alpha of 60 (now also a faint glow), so a pink line still reaches the screen when I3 = 0. The readout says 0,0 % and the spot is dark, and this predates the change — draw no beam when I = 0.

## Checked
- One script recomputed every number from the task data: the graph points 0,75/0,50/0,25; Brewster 53,1°/56,3° with α2 = 36,9°; the example 281,8 → 282 W/m²; koe-1 50/46,7/37,5/12,5/0 %; the linear distractor 33,3 %; three polarisers 12,5 %; all mistakes (75; 43,3; 100; 1,203; 1,279; 3,214; 1,033; 2,934). All agree.
- `sovitus` least squares on the seven points: A = 360,72 lx, B = 14,64 lx, standard error of the slope 2,37 lx. The stated values and 361 ± 2 lx are right.
- The worked example is symbolic first, its rounding is justified by 840 W/m², and its reasonableness check is real (between 210 and 420 W/m²).
- Physics: an ideal polariser halves unpolarised light at any angle; Malus applies only to polarised light; the reflected light is s-polarised, parallel to the surface; at Brewster's angle the rays are perpendicular, the refracted light is only partly polarised, and the metal caveat is given; n2 is named correctly; d = h tan α_B.
- Predictions, `virhe`, check-1, `mittaus` and the exit ticket: exactly one correct option each; each distractor's feedback names the right reason with the model numbers.
- koe-1 locks n = 2 and θ1 = 0° and varies θ3. koe-2 locks n = 3, θ1 = 0° and θ3 = 90° and varies θ2. simState gives i1, i2 and i3.
- The diff to sim.js is graphics only: i1 = 50, Malus on angle differences and amplitude ∝ √I are unchanged. The axis, wave plane and view arrows share the direction (sin θ, −cos θ). The model box states the limits.
- The new glow, spill and highlight scale with I3 and vanish at 0. The after-change captures (crossed; 0-45-90 → 12,5 %; 30-60-120 → 9,4 %) match the model.
- Scope: qualitative on the core path; Malus and Brewster are syventävä, as FY7 sets.
