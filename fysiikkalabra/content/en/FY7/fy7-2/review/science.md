VERDICT: PASS
CONTENT-HASH: 6642750a3adec364

## Blocking
None.

## Polish
None.

## Checked
- As the orchestrator limited it, this round judged the change (simulation readout text, cyclotron figure colours). The packet was a full one; the unchanged parts were not re-read and rest on the previous PASS.
- Simulation readout: sim.js computes F_m = |q|vB and F_s = |q|E from the launch speed, while the speed shown is the present one. "At launch speed" is therefore right, and it removes a real mismatch when E changes the speed. It agrees with the inquiry's calc box. The readout was checked in the built page: proton, 1.00 Mm/s, 0.20 T gives 3.20e-14 N (recomputed 3.204e-14 N).
- Hit text: d is measured from the slit (Finnish "raon"), as in the howto box.
- Cyclotron figure: B out of the page (green), positive particle, path (blue, the velocity colour) clockwise. F = qv x B points to the centre on both sides, so the direction is right. Radii grow as the square root of the number of half turns. Only colours changed.
- lesson-answers.py runs and its values match r = 5.22 cm and d = 10.44 cm.
- Follow-up delta: the label q > 0 of the cyclotron figure moved to just below the particle, inside the innermost turn. Path, field and arrows are unchanged.
