VERDICT: FAIL
CONTENT-HASH: 2d2914b85c3954e6

## Blocking
- **A** (assessment) inquiry.json, `johtopaatos-koko`, criterion 3 — "Totesin, että käämien välin on oltava pieni verrattuna käämien kokoon" is not asked: after the split the prompt asks only how the transmitter coil's size affects the voltage at 20 mm and why, so a complete answer cannot meet the criterion. Fix: add the question to the prompt, for example "Mitä tulos kertoo käämien välistä verrattuna käämien kokoon, kun latauksen pitää toimia hyvin?", or drop the criterion.

## Polish
None.

## Checked
- batch delta review: voltages recomputed with my own Neumann integral, scaled to 0,869 V: z = 3/10/20/30 mm gives 4,40/1,96/0,869/0,445 V; R₁ = 10/20/30/35/40 mm gives 0,285/0,869/1,21/1,25/1,23 V. Both explanations by field lines are right. `johtopaatos` asks exactly what its two criteria require, and each block follows its own experiment.
