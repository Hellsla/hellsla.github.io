VERDICT: PASS
CONTENT-HASH: b895649f34a1e6fe

## Blocking

## Polish
- assets/sims/fy7/fy7-3/sim.js:980 — the new tube gradient (alpha 0.52–0.86, with a white band at 0.72) makes the straight field lines inside the coil and their two arrowheads fainter than before (compare extra-…-ennen-alku-1280 with …-jalkeen-alku-1280); the direction inside is still in the readout, so it does not mislead — lower the band's alpha a little if the inner arrows should stay as visible as the outer ones.

## Checked
- Diff to origin/main: drawing only (shadow, tube gradient, wire shading, rod, pole and probe gradients, curve glow, highlight dots). `field()`, `params`, adapter, simState keys and the readout are unchanged, so koe-1/koe-2 still get B and n at their initial values.
- Before/after captures (alku, I0, I3-N400-l10, vasemmalle-l40, 390 and 1280 px): N is still at the end the field leaves, outer lines still run N→S, current marks and arrows agree with dir, and the graph point and dashed line still show the readout value (e.g. 1,18 mT at x = 8 cm, l = 10 cm, N = 400, I = 3 A, which I recomputed).
- My own script recomputed every number: sim on load 1,232 / 1,257 mT; koe 1 4,67 / 2,46 / 1,66 / 1,25 mT; koe 2 2,46 / 2,41 / 1,25 / 0,36 mT; fit A = 2,465, ΔA = 0,012 mT/A, B₀ = 0,035 mT; μ₀ = 1,233·10⁻⁶; 1,74 % → 1,7 %; finite-coil factor 0,983 → 1,254·10⁻⁶.
- Figure wire-graph: 200/100/50 µT at 1/2/4 cm for 10 A. The polyline is to scale.
- Worked example 12,57 mT → 12,6 mT, ratio 251 → about 250 with two significant figures (limited by Earth's field). Pysähdy 2,51 mT.
- Etsi virhe 5,0·10⁻⁵ T against 5,03 mT; siirto 0,265 A with the mistakes 26,5 A and 3,33 A; check 2 1,5 mT with 0,015 and 9,42 mT. All are right.
- Predictions 1 and 2: exactly one option is correct in each, every distractor's feedback is right, and the model values match the sim formula.
- Right-hand rule: the pysähdy items, check 1 and exit ticket 2 are correct and match the coil-field figure (N on the right, dots on top).
- Conditions are stated where each formula is used: a long straight wire with other conductors far away, and a long air-filled coil away from its ends (about half at an end). No self-induction or later-course content.
- The sim's limits are stated in its model box: R = 2,0 cm, axis only, no iron or Earth's field, one drawn turn = 20 turns, model values.
