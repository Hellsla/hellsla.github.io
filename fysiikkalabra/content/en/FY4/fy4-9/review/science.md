VERDICT: PASS
CONTENT-HASH: 594b44c5fafcd719

## Blocking

## Polish
- lesson.md, Worked example, "Formula solved" — $F_\text{avg}$ is defined in "A changing force" as a magnitude, $|\Delta p|/\Delta t$, but here it is the signed component $m(v - v_0)/\Delta t$ ("The force is positive"). The number is right in both readings — write $F_{\text{avg},x}$ here, as the formula section does for the signed component.

## Checked
- The packet was older than the lesson (packet hash 6393e2ffaf305f36). The physics-relevant difference is one sentence in the simulation's `model` text (kinetic energy into permanent deformation and internal energy); the current sentence was judged and is correct.
- Every number in lesson.md and inquiry.json recomputed with own formulas: 870 N, 145 N, 1500 times, 6.0 m/s, −4.0 kg·m/s, 80 N, 400 N, 12 m/s, 450 N, 120 kg·m/s all agree.
- model.js run in node for the settings of experiments 1–3 against $\tfrac{\pi}{2}\sqrt{m/k}$, $v_0\sqrt{km}$ and $\Delta p$: $\Delta t$, $F_\text{max}$, $I$ and $v$ agree; tests/models/fy4-9.test.js passes (652 checks).
- Experiments: one varied parameter each, the others locked; the measured keys exist in simState; predictions are revealed after the right experiment.
- Predictions, retrieval, error-spotting and checks: exactly one correct option each; distractor feedback is right.
- Impulse principle: net force named, constant force stated for $F\,\Delta t$, signed area for a changing force.
- Opening answer and check-3: net force and surface force kept apart (weight); equal impact velocity stated as the assumption in check-3.
- Figures to scale: velocity and momentum arrows, bumper curves (0.039 s, 0.157 s, −80 N, −20 N), average-force rectangle 0.636 of the peak ($2/\pi$), rebound arrows, kick triangle.
- Simulation limits said: no friction, bumper force is the net force, sine pulse, average $0.64\,F_\text{max}$.
- Scope: one-dimensional momentum and impulse only; exit ticket agrees with the theory.
