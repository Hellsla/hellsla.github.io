VERDICT: PASS
CONTENT-HASH: f531cf0cba2e0cc8

## Blocking

## Polish
- lesson.md:243 — "The work of friction is the frictional force times the distance travelled" gives the magnitude only; the theory says the work is negative — "The magnitude of the work of friction is …".
- lesson.md:243 — "the energy principle" is "the work–energy principle" everywhere else — use the full name.
- lessons/FY4/fy4-8/lesson-answers.py:865 — the straight track is still integrated with plain RK4 across the bends (14.0099 m/s, 8.3684 m), while sim.js now solves it exactly (14.0071 m/s, 8.3701 m); every published value rounds the same — use the exact pieces.

## Checked
- All numbers recomputed with my own energy-balance script: sled, cart, box, swing, second hill, all mistake values; all agree.
- Simulation run in the browser on 12 settings (both tracks, 5–20 m, 0–300 N): speed at the bottom, h2, s, W and ΔE_mech agree with the closed-form balance.
- The new exact straight-track step: 2 940 runs with varied frame times against the closed form, none off by more than 0.001.
- Model values in the predictions, experiment 2 and the conclusion (14.0 m/s, 7.66 m, 45.9 m, −4.74 kJ, −9.19 kJ, 30.1 kJ) match the simulation.
- Experiments 1–3 each isolate the varied parameter; simState has every measured key.
- Derivation of the work principle: signed velocities, displacement and distance kept apart, constant-force condition stated.
- Conditions stated: normal force of a surface at rest, moving surfaces, W without the weight, conservation when W = 0.
- Every choice has exactly one correct option; the distractors' feedback is right.
- Figures: energy bars to scale (160 − 64 = 96); valley bars and speed arrows (ratio 1/√2) right; force directions right.
- Exit ticket and model answers agree with the theory; energy goes into internal energy throughout.
