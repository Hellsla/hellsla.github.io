VERDICT: PASS
CONTENT-HASH: 39be1bc636be6324

## Blocking

## Polish
- lesson.md:333 — the summary still says "the surface of an insulator" while the theory (line 156) says "a surface other than metal" — use the theory's wording in the summary too. Not changed since the last round.
- assets/sims/fy7/fy7-15/sim.js:19 — with two polarisers the readout "angle between the transmission axes" is |θ3 − θ1|, so 180° is shown although the axes coincide (cos² = 1.000 is right) — show min(d, 180° − d). Not changed since the last round.

## Checked
- Delta review: the packet's diff and the approved text change in lesson.md, read from git; the rest stands as passed earlier.
- "Contribution" for "share" (hint, two feedbacks, lesson.md): right, because the constant term and the gradient are illuminances in lux, not fractions. "The share cos²θ" stays where a fraction is meant.
- Line fit recomputed from the seven readings in lesson-answers.py: gradient 360.7 lx, constant term 14.6 lx, standard uncertainty of the gradient 2.4 lx.
- "2.4 lx is a few lux" supports rounding to (361 ± 2) lx; the old wording "of the order of units" is gone.
- The feedback for 374 lx and 14.6 lx names the right mistake: the reading at 0° with the background, and the background alone.
- Lens check: "When both lenses are polarised" adds the needed condition. Two ideal polarisers at 60° pass 0.5 · cos² 60° = 12.5 %, as the model answer says.
