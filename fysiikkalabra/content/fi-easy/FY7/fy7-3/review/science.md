VERDICT: PASS
CONTENT-HASH: e424d13818e4de71

## Blocking

## Polish
- assets/sims/fy7/fy7-3/sim.js:977-978 — the two arrowheads on the field lines inside the coil are pale and partly hidden behind the tube and the front strands, at both 1280 and 390 px. Arrows drawn after the tube would show which way the field points inside more clearly. This was already so before the change, and the readout states the direction, so it is not blocking.

## Checked
- The work-queue-91 diff of sim.js: only drawing changed (edge strokes on the field lines, a shadow, tube and probe gradients, the wire's highlight, the glow on the curve and the point). `field()`, `params`, the adapter, `simState`, the controls and the texts are unchanged.
- Directions after the change (captures `jalkeen-*`): with dir = 1 the front strands carry current downward, the field inside points right and N is on the right. Outside, the field runs from N back to S. With dir = −1 the poles and the arrows swap. A right-hand-rule cross-product check confirms this.
- The sim's readings recomputed with my own axis formula: 1,23 mT on load (the long-coil value 1,26), 1,18 mT at I = 3 A, N = 400, l = 10 cm, x = 8 cm (centre 14,0 mT, which fits the 16 mT axis), and 0,63 mT at the end of the 40 cm coil. All agree with the captures.
- koe-1: B = 4,67 / 2,46 / 1,66 / 1,25 mT at l = 10 / 20 / 30 / 40 cm, n from 1000 to 500 1/m, ratio 0,507. Each experiment sets I, N, x and dir as controls and changes only l (koe-1) or x (koe-2). simState gives B and n.
- koe-2: 2,46 / 2,41 / 1,25 / 0,36 mT at x = 0 / 5 / 10 / 12 cm. In both predictions exactly one option is correct, and each distractor's feedback is right.
- LOPS fit: A = 2,465 mT/A, B₀ = 0,035 mT, ΔA = 0,012 mT/A. μ₀ = 1,233·10⁻⁶ Vs/(Am) (the mistake answers 123 and 1233 match the errors they name), relative uncertainty 1,74 % → 1,7 %, finite-coil factor 0,983 → 1,254·10⁻⁶.
- Theory figure: 200 / 100 / 50 µT at 1 / 2 / 4 cm. Stop question: 2,51 mT. Worked example: 12,57 mT and ratio 251, worked symbolically first, with significant figures justified.
- Etsi virhe: 5,0·10⁻⁵ T against 5,03 mT. Transfer task: 0,265 A, with mistake answers 26,5 A and 3,33 A. Check 2: 1,5 mT, with mistake answers 0,015 mT and 9,42 mT.
- Exit ticket: NI is unchanged, so B is unchanged. Facing the end where the current runs anticlockwise, that end is N. Both agree with the right-hand rule in the theory and the glossary.
- Models and their conditions: the long-wire formula (wire much longer than r, other wires far away) and the long-coil formula (much longer than thick, air core, at the centre). The sim's limits are stated: on the axis only, no iron, no Earth's field, one drawn turn equals 20, model values. The electromagnet is explained through domains, and soft iron is named. All within FY7's central contents.
