VERDICT: PASS
CONTENT-HASH: faeffbb420f09ff3

## Blocking

## Polish
- lesson.md "A changing force" — "greatest magnitude … always larger than the average force" holds for any non-constant force (C); "larger than or equal to" would be exact.
- assets/sims/fy4/fy4-9/sim.js scene() — velocity (34 px per m/s) and momentum (22 px per kg·m/s) arrows use different scales; correct, but their lengths are not comparable, and the howto could say so.

## Checked
- Full packet read: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, model.js, sim.js; the sim.js diff against origin/main changes only the drawing; the model calls and simState keys are unchanged.
- One script runs model.js in node beside my own formulas: exp-1 Δt 0.0393/0.0785/0.157 s, F_max 80.0/40.0/20.0 N, I −2.00 N·s; exp-2 I −2.00/−4.00, v −2.00, Δp = I; exp-3 I −1/−2/−4, F_max 28.3/40.0/56.6 N. These match every feedback and the model answer.
- Half-sine pulse: impulse (2/π)F_max·T = m v1; v(τ) and c(τ) are its integrals; mean force 0.64 F_max as stated.
- Limits: longest contact 0.444 s < 0.5 s axis; F_max ≤ 113 N fits the scale; compression 0.283 m and crush 0.222 m < 0.32 m bumper.
- New drawing: the arrows use the signed v_x, p_x and F_x (they turn left after a rebound, and the force arrow appears only when F_x < 0); wheels roll without slipping; the bumper plate sits at XB + compression; the mass options show 0.50/1.0/2.0 kg with a decimal point and map to 0.5/1/2.
- Figures recomputed: liikemaara drawn to scale (9.0, 9.0, −4.5); pysaytys −80/−20 N, 0.0394/0.157 s; keskivoima rectangle height 0.636 of the peak.
- Worked example 3.48 kg·m/s, 870 N, weight 0.569 N (1/1500), sign-error value 145 N.
- Retrieval 6.0 m/s (20, 360); find-the-error −4.0; transfer 80 N (4.0, 0.2, 800; 400 N, 8 kg); check-2 12 m/s (24, 5.4, 12 000; 43 km/h, 450 N); check-1 ±120.
- Each choice item has exactly one correct option and right distractor feedback; each experiment varies only its own parameter, and simState gives every key it measures.
- Opening answer, check-3 and the exit ticket agree: the net-force impulse is the same in both landings, and the surface force equals the net force plus the weight.
