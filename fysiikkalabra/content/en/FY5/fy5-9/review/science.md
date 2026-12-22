VERDICT: PASS
CONTENT-HASH: bae446f409b96ef9

## Blocking

## Polish
- lesson.md:74 — T = 2π√(m/k) and the line saying it also holds for a vertical spring both assume the spring's own mass is negligible, but the text never says so (C-level, harmless) — add "(the mass of the spring is neglected)" after "the mass of the oscillating body".
- inquiry.json:419 (pohdi) — a person sitting on a swing is not a point mass, and the father's centre of mass sits at a different distance below the pivot than the child's, so "the same pace" holds only approximately — consider "almost the same pace" in the hoped-for answer, or say that the length is measured to the centre of mass.
- inquiry.json:471 (mittaus solution) — ΔT = 0.2 s / 10 treats the result as a single ten-cycle timing and ignores that five repeats were averaged. That is conservative and fine, but one clause ("we keep the single-timing estimate as a cautious value") would stop students thinking that repeating a measurement does not help.
- inquiry.json:525 (putoamiskiihtyvyys solution) — "error of the small-angle formula is below 0.1 %": at 5° the error in T is 0.05 % and the error in g is 0.10 % — say which quantity is meant.

## Checked
- Recomputed every number in one script with my own formulas (the pendulum by RK4 integration of α'' = −(g/l) sin α, not AGM): koe-1…koe-5 values (0.993 s, 0.316/0.632 m/s, 0.025/0.100 J, 1.987 s, 2.010 s, 14.9/149 mJ, 1.005 s, 2.007/2.021/2.069/2.153 s), the T : T0 table, the pysähdy answers 0.49 s and 2.06 s, the worked example 24.7 N/m (check 0.795 s), mittaus 2.004 s and g 9.830 (9.64–10.03), siirto 73.8 kg, tarkistus-2 61.7 N/m, √6, and every value in `mistakes`. All match lesson-answers.py and the text.
- The simulation: velocity Verlet with the exact pendulum equation. T is measured from a separate integrated run, half and full turning points are detected correctly, and vmax is converted to linear speed for the pendulum. Energies, arrow directions (pendulum tangential and inward normal acceleration) and slider ranges and steps reach every experiment's initial values. simState gives T, vmax and E.
- Each experiment locks the right parameters and varies only the one it tests.
- Pendulum force diagram: measured from the SVG, G_n = G cos 35° = S and G_t = G sin 35°, tangent towards equilibrium, with no extra forces.
- Energy figure is to scale (2000 px/J; E_p(5 cm) = 0.025 J). In kuvaaja-k the peaks are at 0, 0.40 and 0.80 s, with amplitude 3 cm. The x–t figure shows 2.5 cycles, as stated.
- Spring diagram: F and a point towards equilibrium, v is greatest at x = 0, and the figure says it is not to scale.
- Exactly one correct option in each choice item, and every distractor's feedback is right.
- The circular-motion derivation uses no ω, so it is within the FY5 scope. Damping says energy goes to internal energy, as the guardrails require.
- Small-angle condition, massless string and frictionless surface are stated wherever the formulas are used.
- The exit ticket, the summary and the glossary agree with the theory.
